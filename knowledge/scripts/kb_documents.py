"""Read company documents, split them into chunks and look for personal data."""
import re
import unicodedata
import zipfile
from pathlib import Path
from xml.etree import ElementTree

SUFFIXES = (".txt", ".md", ".docx", ".pdf")
MAX_FILE_BYTES = 20 * 1024 * 1024
MAX_XML_BYTES = 50 * 1024 * 1024
CHUNK_CHARS = 1200
OVERLAP_CHARS = 150
# PDF files often return "fi" and similar as one character, which breaks searches.
# Only these are normalised: full NFKC would also change legal text such as "nº".
LIGATURES = {code: unicodedata.normalize("NFKC", chr(code)) for code in range(0xFB00, 0xFB07)}

WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
HEADING = re.compile(
    r"^(#{1,6} .+|(?:CL[ÁA]USULA|CAP[ÍI]TULO|SE[ÇC][ÃA]O|ARTIGO|Art\.|SECTION|ARTICLE)(?=\s).*)", re.I)


class KBError(Exception):
    """A problem the user can fix."""


def _docx_blocks(path):
    try:
        with zipfile.ZipFile(path) as archive:
            info = archive.getinfo("word/document.xml")
            if info.file_size > MAX_XML_BYTES:
                raise KBError(f"{path.name}: document is too large when unpacked")
            raw = archive.read(info)
    except (zipfile.BadZipFile, KeyError) as error:
        raise KBError(f"{path.name}: not a valid .docx file") from error
    if b"<!DOCTYPE" in raw or b"<!ENTITY" in raw:
        raise KBError(f"{path.name}: unexpected XML declarations, file rejected")
    try:
        root = ElementTree.fromstring(raw)
    except ElementTree.ParseError as error:
        raise KBError(f"{path.name}: unreadable document XML") from error
    blocks = []
    for paragraph in root.iter(f"{WORD}p"):
        parts = []
        for node in paragraph.iter():
            if node.tag == f"{WORD}t":
                parts.append(node.text or "")
            elif node.tag in (f"{WORD}tab", f"{WORD}br"):
                parts.append(" ")
        blocks.append("".join(parts))
    return blocks


def _pdf_blocks(path):
    try:
        from pypdf import PdfReader
    except ImportError as error:
        raise KBError("reading PDF needs the pypdf package: pip install pypdf") from error
    try:
        text = "\n\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    except Exception as error:  # pypdf raises many types for damaged or encrypted files
        raise KBError(f"{path.name}: could not read the PDF ({type(error).__name__})") from error
    return re.split(r"\n\s*\n", text)


def read_blocks(path):
    """Return the text blocks (paragraphs) of a supported file."""
    path = Path(path)
    if not path.is_file():
        raise KBError(f"file not found: {path}")
    suffix = path.suffix.lower()
    if suffix not in SUFFIXES:
        raise KBError(f"{path.name}: unsupported format, use {', '.join(SUFFIXES)}")
    if path.stat().st_size > MAX_FILE_BYTES:
        raise KBError(f"{path.name}: larger than {MAX_FILE_BYTES // 1024 // 1024} MB")
    if suffix == ".docx":
        blocks = _docx_blocks(path)
    elif suffix == ".pdf":
        blocks = _pdf_blocks(path)
    else:
        try:
            text = path.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError as error:
            raise KBError(f"{path.name}: save the file as UTF-8") from error
        blocks = re.split(r"\n\s*\n", text)
    blocks = [b.translate(LIGATURES).strip() for b in blocks if b.strip()]
    if not blocks:
        raise KBError(f"{path.name}: no text found (a scanned file needs OCR first)")
    return blocks


def _split_long(block):
    start = 0
    while start < len(block):
        end = min(start + CHUNK_CHARS, len(block))
        if end < len(block):
            cut = max(block.rfind(". ", start, end) + 1, block.rfind("\n", start, end))
            if cut <= start + CHUNK_CHARS // 2:
                cut = block.rfind(" ", start, end)
            if cut > start + CHUNK_CHARS // 2:
                end = cut
        yield block[start:end].strip()
        if end == len(block):
            return
        start = end - OVERLAP_CHARS


def chunk(blocks):
    """Group blocks into chunks of about CHUNK_CHARS, keeping the current heading."""
    chunks, buffer, section = [], [], ""
    buffer_section = ""

    def flush():
        if buffer:
            chunks.append({"section": buffer_section, "text": "\n\n".join(buffer)})
            buffer.clear()

    for block in blocks:
        first = block.split("\n", 1)[0]
        if HEADING.match(first):
            flush()
            section = first.lstrip("# ").strip()[:120]
        if len(block) > CHUNK_CHARS:
            flush()
            chunks.extend({"section": section, "text": part} for part in _split_long(block) if part)
            continue
        if buffer and sum(len(b) + 2 for b in buffer) + len(block) > CHUNK_CHARS:
            flush()
        if not buffer:
            buffer_section = section
        buffer.append(block)
    flush()
    return chunks


def _cpf_is_valid(digits):
    if len(set(digits)) == 1:
        return False
    for size in (9, 10):
        total = sum(int(d) * (size + 1 - i) for i, d in enumerate(digits[:size]))
        if (total * 10) % 11 % 10 != int(digits[size]):
            return False
    return True


PERSONAL_DATA = {
    "cpf": r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",
    "cnpj": r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b",
    "email": r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b",
    "phone": r"(?:\(\d{2}\)\s?|\+55\s?\d{2}\s?)9?\d{4}[-\s]?\d{4}\b",
    "us_ssn": r"\b\d{3}-\d{2}-\d{4}\b",
    "iban": r"\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]{4}){3,7}(?:\s?[A-Z0-9]{1,3})?\b",
}


def find_personal_data(text):
    """Count likely personal data by type. Values are never returned.

    A pattern search: it misses names, addresses and unusual formats.
    """
    found = {kind: len(re.findall(pattern, text)) for kind, pattern in PERSONAL_DATA.items()}
    found["cpf"] += sum(_cpf_is_valid(d) for d in re.findall(r"(?<![\d.])\d{11}(?![\d.])", text))
    return {kind: count for kind, count in found.items() if count}
