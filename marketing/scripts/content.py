#!/usr/bin/env python3
"""Content library: versions, checks, approval, publication records and maintenance.

Everything is kept in <project>/marketing-content/. The tool never publishes or
sends anything: it records what people did. Output is JSON. Exit code 2 means a
problem the user can fix.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

if sys.version_info < (3, 12):
    sys.stderr.write(json.dumps({"error": "Python 3.12 or newer is required, found %d.%d. "
                                          "Install a newer version and run again." % sys.version_info[:2]}) + "\n")
    sys.exit(2)

TYPES = ("listing", "ad", "social-post", "landing-page", "campaign", "blog", "email", "message", "material")
ADVERTISING = ("listing", "ad", "social-post", "landing-page")
JURISDICTIONS = ("brazil", "united-states", "europe")
EVENTS = ("sold", "rented", "withdrawn", "price-changed", "updated")
REVIEW_DAYS = {"listing": 30, "ad": 30, "campaign": 30, "social-post": 90, "landing-page": 90,
               "email": 90, "message": 90, "blog": 180, "material": 180}
ROOT = "marketing-content"
MAX_BYTES = 1_000_000

# Starter patterns matched without accents. Not a legal list: the company adds its own in rules.json.
EXCLUDING = (r"sem criancas", r"nao aceit\w+ criancas", r"proibido criancas", r"somente para (homens|mulheres)",
             r"no children", r"no kids", r"adults only", r"no section 8")
STEERING = (r"ideal para (casais|casal|solteiros?|familias?|aposentados)",
            r"perfeito para (casais|casal|solteiros?|familias?|aposentados)", r"estritamente familiar",
            r"(perfect|ideal) for (singles|couples|families|retirees|young professionals)", r"safe neighborhood")
CLAIMS = (r"rentabilidade garantida", r"retorno garantido", r"valorizacao garantida", r"o melhor (imovel|preco)",
          r"aprovacao garantida", r"guaranteed (return|appreciation|approval)", r"best price")

BRAND_TEMPLATE = """# Brand profile

Replace each PENDENTE. Do not include personal data of clients.

## Company and positioning

PENDENTE

## Audience

PENDENTE (describe needs and interests, never protected characteristics)

## Tone of voice

PENDENTE

## Words and expressions to use and to avoid

PENDENTE

## Visual identity

PENDENTE

## Channels

PENDENTE

## Mandatory identification and disclosures

PENDENTE

## Who approves content

PENDENTE
"""


class ContentError(Exception):
    """A problem the user can fix."""


def plain(text):
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def date(value):
    try:
        return datetime.date.fromisoformat(value)
    except ValueError as error:
        raise ContentError(f"invalid date '{value}', use YYYY-MM-DD") from error


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    os.replace(temporary, path)


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise ContentError(f"could not read {path}: {error}") from error


class Library:
    def __init__(self, project, today):
        self.project = Path(project).resolve()
        if not self.project.is_dir():
            raise ContentError(f"project folder not found: {project}")
        self.home = self.project / ROOT
        self.today = today
        self.registry_path = self.home / "registry.json"
        self.rules_path = self.home / "rules.json"

    def load(self):
        if not self.registry_path.is_file():
            raise ContentError("no content library here: run 'init' (skill brand-setup)")
        self.items = read_json(self.registry_path)["items"]

    def save(self):
        write(self.registry_path, json.dumps({"items": self.items}, ensure_ascii=False, indent=2) + "\n")

    def item(self, item_id):
        if item_id not in self.items:
            raise ContentError(f"unknown content id: {item_id} (see 'list')")
        return self.items[item_id]

    def file(self, item_id, version=None):
        return self.home / "items" / item_id / f"v{version or self.items[item_id]['version']}.md"

    def approved_copy(self, item_id):
        return self.home / "approved" / f"{item_id}.md"

    def text(self, item_id):
        path = self.file(item_id)
        if not path.is_file():
            raise ContentError(f"missing file: {path}")
        return path.read_text(encoding="utf-8")

    def changed(self, item_id):
        """True when the approved version was edited afterwards."""
        approval = self.items[item_id].get("approval")
        if not approval or approval["version"] != self.items[item_id]["version"]:
            return False
        path = self.file(item_id)
        return not path.is_file() or digest(path) != approval["sha256"]

    def rules(self):
        rules = read_json(self.rules_path)
        expected = {"approved_by": str, "required_text": list, "forbidden_terms": list,
                    "max_chars": dict, "review_days": dict}
        if not isinstance(rules, dict) or set(rules) != set(expected) or any(
                not isinstance(rules[k], t) for k, t in expected.items()):
            raise ContentError(f"rules.json must have exactly: {', '.join(expected)}")
        for entry in rules["required_text"]:
            if (not isinstance(entry, dict) or not str(entry.get("text", "")).strip()
                    or set(entry) - {"text", "jurisdictions", "types"}):
                raise ContentError("each required_text entry needs 'text' and may have 'jurisdictions' and 'types'")
        if not all(isinstance(t, str) and t.strip() for t in rules["forbidden_terms"]):
            raise ContentError("forbidden_terms must be a list of words or expressions")
        for key in ("max_chars", "review_days"):
            if not all(isinstance(v, int) and v > 0 for v in rules[key].values()):
                raise ContentError(f"{key} values must be positive whole numbers")
        return rules

    def check(self, item_id):
        """Return (errors, warnings). Passing is not a legal approval."""
        entry, rules, text = self.item(item_id), self.rules(), self.text(item_id)
        kind, country, flat = entry["type"], entry["jurisdiction"], plain(text)
        errors, warnings = [], []

        placeholders = re.findall(r"\{\{.*?\}\}|\bTODO\b|\bPENDENTE\b|\bX{3,}\b|\[[^\]\n]{0,80}\](?!\()", text)
        if placeholders:
            errors.append(f"unfilled placeholders: {', '.join(sorted(set(placeholders))[:8])}")
        for pattern in EXCLUDING:
            if match := re.search(rf"\b{pattern}\b", flat):
                errors.append(f"excluding language: '{match.group(0)}'")
        for term in rules["forbidden_terms"]:
            if re.search(rf"(?<!\w){re.escape(plain(term))}(?!\w)", flat):
                errors.append(f"term forbidden by the company: '{term}'")
        for pattern in STEERING:
            if match := re.search(rf"\b{pattern}\b", flat):
                warnings.append(f"describes who should live there: '{match.group(0)}'. Describe the property")
        for pattern in CLAIMS:
            if match := re.search(rf"\b{pattern}\b", flat):
                warnings.append(f"claim that needs proof: '{match.group(0)}'")
        if re.search(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b|\b\d{3}-\d{2}-\d{4}\b", text):
            errors.append("looks like a personal identification number")
        for required in rules["required_text"]:
            if (country in required.get("jurisdictions", JURISDICTIONS) and kind in required.get("types", ADVERTISING)
                    and plain(required["text"]) not in flat):
                errors.append(f"missing mandatory text: '{required['text']}'")
        if kind in ADVERTISING:
            if country == "brazil" and not re.search(r"creci[^\n\d]{0,12}\d{2,}", flat):
                errors.append("Brazil: advertising needs the CRECI registration number")
            if country == "united-states" and "equal housing" not in flat:
                warnings.append("United States: check the brokerage name and the Equal Housing statement")
        if kind == "listing":
            if country == "brazil" and not entry.get("authorization"):
                errors.append("Brazil: record the owner's written authorization (--authorization)")
            if country == "europe" and not re.search(r"energ\w+|\bepc\b", flat):
                warnings.append("Europe: check the energy performance class")
        limit = rules["max_chars"].get(entry["channel"])
        if limit and len(text.strip()) > limit:
            errors.append(f"{len(text.strip())} characters, the limit for {entry['channel']} is {limit}")
        for field, label in (("expires", "content expired"), ("rights_until", "image or usage rights ended")):
            if entry.get(field) and date(entry[field]) < self.today:
                errors.append(f"{label} on {entry[field]}")
        return errors, warnings


def online(entry):
    return [p for p in entry.get("publications", []) if not p.get("removed")]


def history(library, entry, event, **detail):
    entry["history"].append({"date": library.today.isoformat(), "event": event,
                             **{k: v for k, v in detail.items() if v}})


def read_source(library, name):
    path = Path(name)
    path = path if path.is_absolute() else library.project / path
    if not path.is_file() or path.stat().st_size > MAX_BYTES:
        raise ContentError(f"file not found or larger than 1 MB: {name}")
    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as error:
        raise ContentError(f"{name}: save the file as UTF-8 text") from error
    if not text.strip():
        raise ContentError(f"{name} is empty")
    return text


def command_init(library, args):
    empty_rules = {"approved_by": "", "required_text": [], "forbidden_terms": [], "max_chars": {},
                   "review_days": REVIEW_DAYS}
    created = []
    for path, text in ((library.registry_path, json.dumps({"items": {}}) + "\n"),
                       (library.rules_path, json.dumps(empty_rules, indent=2) + "\n"),
                       (library.home / "brand.md", BRAND_TEMPLATE)):
        if not path.exists():
            write(path, text)
            created.append(str(path.relative_to(library.project)))
    return {"created": created, "note": "existing files were kept"}


def command_new(library, args):
    text = read_source(library, args.file)
    slug = re.sub(r"[^a-z0-9]+", "-", plain(args.title)).strip("-")[:40] or "content"
    number = 1
    while f"{slug}-{number:03d}" in library.items:
        number += 1
    item_id = f"{slug}-{number:03d}"
    entry = {"title": args.title, "type": args.type, "channel": args.channel, "jurisdiction": args.jurisdiction,
             "status": "draft", "version": 1, "history": [], "publications": [], "attention": []}
    for field in ("property", "campaign", "authorization", "expires", "rights_until"):
        if value := getattr(args, field):
            if field in ("expires", "rights_until"):
                date(value)
            entry[field] = value
    library.items[item_id] = entry
    history(library, entry, "created")
    write(library.file(item_id), text)
    library.save()
    errors, warnings = library.check(item_id)
    return {"id": item_id, "file": str(library.file(item_id).relative_to(library.project)),
            "errors": errors, "warnings": warnings}


def command_revise(library, args):
    entry = library.item(args.id)
    if entry["status"] == "archived":
        raise ContentError("archived content cannot be revised: create a new one")
    text = read_source(library, args.file)
    entry["version"] += 1
    entry.update(status="draft", attention=[])
    history(library, entry, "revised", version=entry["version"], note=args.note)
    write(library.file(args.id), text)
    library.save()
    errors, warnings = library.check(args.id)
    return {"id": args.id, "version": entry["version"], "errors": errors, "warnings": warnings}


def command_set(library, args):
    entry = library.item(args.id)
    changes = {f: getattr(args, f) for f in ("property", "authorization", "expires", "rights_until", "review_by")
               if getattr(args, f) is not None}
    if not changes:
        raise ContentError("nothing to change")
    for field, value in changes.items():
        if value and field in ("expires", "rights_until", "review_by"):
            date(value)
        entry[field] = value
    history(library, entry, "details changed", note=", ".join(sorted(changes)))
    library.save()
    return {"id": args.id, "changed": changes}


def command_check(library, args):
    ids = args.ids or [i for i, e in library.items.items() if e["status"] != "archived"]
    result = {}
    for item_id in ids:
        errors, warnings = library.check(item_id)
        result[item_id] = {"errors": errors, "warnings": warnings}
    return {"results": result, "note": "automatic checks do not replace legal and brand review"}


def command_submit(library, args):
    entry = library.item(args.id)
    if entry["status"] != "draft":
        raise ContentError(f"only a draft can be submitted (status: {entry['status']})")
    errors, warnings = library.check(args.id)
    entry["status"] = "in-review"
    history(library, entry, "submitted")
    library.save()
    return {"id": args.id, "status": "in-review", "errors": errors, "warnings": warnings}


def command_reject(library, args):
    entry = library.item(args.id)
    if entry["status"] != "in-review":
        raise ContentError("only content in review can be rejected")
    entry["status"] = "draft"
    history(library, entry, "rejected", note=args.reason)
    library.save()
    return {"id": args.id, "status": "draft"}


def command_approve(library, args):
    entry = library.item(args.id)
    if entry["status"] not in ("draft", "in-review"):
        raise ContentError(f"cannot approve content with status {entry['status']}: use 'revise' first")
    if not args.by.strip():
        raise ContentError("--by needs the name or role of the person who approved")
    errors, warnings = library.check(args.id)
    if errors and not (args.override or "").strip():
        raise ContentError("checks failed: " + "; ".join(errors) + ". Fix the text, or, if the approver accepts "
                           "it, use --override \"reason\".")
    days = library.rules()["review_days"].get(entry["type"], REVIEW_DAYS[entry["type"]])
    review_by = args.review_by or (library.today + datetime.timedelta(days=days)).isoformat()
    date(review_by)
    entry.update(status="approved", review_by=review_by, approval={
        "by": args.by.strip(), "date": library.today.isoformat(), "version": entry["version"],
        "sha256": digest(library.file(args.id)), **({"override": args.override, "errors": errors} if errors else {})})
    history(library, entry, "approved", by=args.by.strip(), note=args.override)
    write(library.approved_copy(args.id), library.text(args.id))
    library.save()
    return {"id": args.id, "status": "approved", "review_by": review_by, "warnings": warnings,
            "overridden": errors}


def command_publish(library, args):
    entry = library.item(args.id)
    if entry["status"] not in ("approved", "published"):
        raise ContentError(f"only approved content can be recorded as published (status: {entry['status']})")
    if library.changed(args.id):
        raise ContentError("the text changed after approval: use 'revise' and approve again")
    for field in ("expires", "rights_until"):
        if entry.get(field) and date(entry[field]) < library.today:
            raise ContentError(f"{field.replace('_', ' ')} passed on {entry[field]}")
    when = args.date or library.today.isoformat()
    date(when)
    for publication in online(entry):
        if publication["where"] == args.where:
            publication["removed"] = when  # replaced by this publication
    entry["publications"].append({"where": args.where, "date": when, "version": entry["version"]})
    entry["status"] = "published"
    history(library, entry, "published", note=args.where)
    library.save()
    return {"id": args.id, "status": "published", "online": [p["where"] for p in online(entry)]}


def command_unpublish(library, args):
    entry = library.item(args.id)
    targets = [p for p in online(entry) if args.where in (None, p["where"])]
    if not targets:
        raise ContentError("no matching publication is online")
    for publication in targets:
        publication["removed"] = library.today.isoformat()
    if entry["status"] == "published" and not online(entry):
        entry["status"] = "approved"
    history(library, entry, "removed from", note=", ".join(p["where"] for p in targets))
    library.save()
    return {"id": args.id, "status": entry["status"], "online": [p["where"] for p in online(entry)]}


def command_archive(library, args):
    entry = library.item(args.id)
    if online(entry):
        raise ContentError("still online at: " + ", ".join(p["where"] for p in online(entry)) +
                           ". Remove it there, then run 'unpublish'.")
    entry.update(status="archived", attention=[])
    history(library, entry, "archived", note=args.reason)
    library.approved_copy(args.id).unlink(missing_ok=True)
    library.save()
    return {"id": args.id, "status": "archived"}


def command_property(library, args):
    """A property changed: everything that mentions it must be reviewed."""
    wanted = args.reference.strip().lower()
    affected = []
    for item_id, entry in library.items.items():
        if entry.get("property", "").strip().lower() != wanted or entry["status"] == "archived":
            continue
        entry["status"] = "needs-update"
        entry["attention"].append(f"property {args.event} on {library.today.isoformat()}")
        history(library, entry, f"property {args.event}", note=args.note)
        library.approved_copy(item_id).unlink(missing_ok=True)
        affected.append({"id": item_id, "title": entry["title"], "online": [p["where"] for p in online(entry)]})
    library.save()
    return {"property": args.reference, "event": args.event, "affected": affected}


def summary(item_id, entry, **extra):
    return {"id": item_id, "title": entry["title"], "type": entry["type"], "status": entry["status"],
            "online": [p["where"] for p in online(entry)], **extra}


def command_due(library, args):
    limit = library.today + datetime.timedelta(days=args.days)
    groups = {name: [] for name in (
        "remove_or_update_now", "publish_new_version", "changed_after_approval", "needs_update", "expired",
        "expiring", "rights_ended", "rights_ending", "review_overdue", "review_soon", "waiting_approval")}
    for item_id, entry in sorted(library.items.items()):
        if entry["status"] == "archived":
            continue
        problems = []
        if library.changed(item_id):
            groups["changed_after_approval"].append(summary(item_id, entry))
            problems.append("changed after approval")
        if entry["status"] == "needs-update":
            groups["needs_update"].append(summary(item_id, entry, why=entry["attention"]))
            problems.extend(entry["attention"])
        for field, past, near in (("expires", "expired", "expiring"), ("rights_until", "rights_ended", "rights_ending"),
                                  ("review_by", "review_overdue", "review_soon")):
            if not entry.get(field):
                continue
            when = date(entry[field])
            if when < library.today:
                groups[past].append(summary(item_id, entry, date=entry[field]))
                if field != "review_by":
                    problems.append(f"{past.replace('_', ' ')} {entry[field]}")
            elif when <= limit:
                groups[near].append(summary(item_id, entry, date=entry[field]))
        if entry["status"] == "in-review":
            groups["waiting_approval"].append(summary(item_id, entry))
        if problems and online(entry):
            groups["remove_or_update_now"].append(summary(item_id, entry, why=problems))
        elif entry["status"] == "approved" and online(entry) and any(
                p["version"] < entry["version"] for p in online(entry)):
            groups["publish_new_version"].append(summary(item_id, entry, version=entry["version"]))
    return {"date": library.today.isoformat(), "horizon_days": args.days,
            **{name: found for name, found in groups.items() if found}}


def command_list(library, args):
    return {"items": [summary(i, e, version=e["version"], property=e.get("property", ""))
                      for i, e in sorted(library.items.items())
                      if (not args.status or e["status"] == args.status)
                      and (not args.type or e["type"] == args.type)
                      and (not args.property or e.get("property", "").lower() == args.property.lower())]}


def command_show(library, args):
    entry = library.item(args.id)
    return {"id": args.id, **entry, "changed_after_approval": library.changed(args.id),
            "text": library.text(args.id)}


def command_index_plan(library, args):
    """What to add to, and remove from, the knowledge base so that it only holds valid content."""
    base = library.project / "private/knowledge"
    if not (base / "config.json").is_file():
        return {"knowledge_base": False}
    manifest = base / "manifest.json"  # created with the first document
    documents = read_json(manifest)["documents"] if manifest.is_file() else {}
    indexed = {d["source"]: (doc_id, d) for doc_id, d in documents.items()
               if d["source"].startswith(f"{ROOT}/")}
    wanted = {}
    for item_id, entry in library.items.items():
        copy = library.approved_copy(item_id)
        if (entry["status"] in ("archived", "needs-update") or not copy.is_file()
                or (entry.get("expires") and date(entry["expires"]) < library.today)
                or digest(copy) != entry.get("approval", {}).get("sha256")):
            continue
        wanted[str(copy.relative_to(library.project))] = (item_id, entry)
    add = []
    for source, (item_id, entry) in sorted(wanted.items()):
        current = indexed.get(source)
        if not current or current[1].get("state") != "indexed" or current[1]["sha256"] != digest(library.project / source):
            add.append({"file": source, "title": entry["title"], "category": "marketing-content",
                        "jurisdiction": entry["jurisdiction"], "status": "approved",
                        "approved_by": entry["approval"]["by"]})
    remove = sorted(doc_id for source, (doc_id, _) in indexed.items() if source not in wanted)
    return {"knowledge_base": True, "add": add, "remove": remove}


def parser():
    result = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    result.add_argument("--project", default=".", help="company project folder (default: current folder)")
    result.add_argument("--today", help="reference date YYYY-MM-DD (default: today)")
    commands = result.add_subparsers(dest="command", required=True)

    def command(name, help_text, item=False):
        sub = commands.add_parser(name, help=help_text)
        if item:
            sub.add_argument("id")
        return sub

    command("init", "create the library, the rules file and the brand profile")
    new = command("new", "register a new draft")
    new.add_argument("--file", required=True)
    new.add_argument("--title", required=True)
    new.add_argument("--type", required=True, choices=TYPES)
    new.add_argument("--channel", required=True)
    new.add_argument("--jurisdiction", required=True, choices=JURISDICTIONS)
    new.add_argument("--property", help="property reference")
    new.add_argument("--campaign")
    new.add_argument("--authorization", help="reference of the owner's authorization to advertise")
    new.add_argument("--expires")
    new.add_argument("--rights-until", help="end of image or usage rights")
    revise = command("revise", "add a new version", item=True)
    revise.add_argument("--file", required=True)
    revise.add_argument("--note")
    change = command("set", "change dates or references", item=True)
    for field in ("--property", "--authorization", "--expires", "--rights-until", "--review-by"):
        change.add_argument(field)
    command("check", "run the automatic checks").add_argument("ids", nargs="*")
    command("submit", "send a draft to review", item=True)
    command("reject", "return to draft", item=True).add_argument("--reason", required=True)
    approve = command("approve", "record a person's approval", item=True)
    approve.add_argument("--by", required=True)
    approve.add_argument("--override", help="reason to approve despite failed checks")
    approve.add_argument("--review-by")
    publish = command("publish", "record that a person published it", item=True)
    publish.add_argument("--where", required=True, help="portal, network or address")
    publish.add_argument("--date")
    command("unpublish", "record that a person removed it", item=True).add_argument("--where")
    command("archive", "retire content", item=True).add_argument("--reason", required=True)
    prop = command("property", "flag content after a property change")
    prop.add_argument("reference")
    prop.add_argument("--event", required=True, choices=EVENTS)
    prop.add_argument("--note")
    command("due", "what needs attention").add_argument("--days", type=int, default=14)
    listing = command("list", "list content")
    listing.add_argument("--status", choices=("draft", "in-review", "approved", "published", "needs-update", "archived"))
    listing.add_argument("--type", choices=TYPES)
    listing.add_argument("--property")
    command("show", "show one item and its text", item=True)
    command("index-plan", "what to send to the knowledge base")
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        today = date(args.today) if args.today else datetime.date.today()
        library = Library(args.project, today)
        if args.command != "init":
            library.load()
        answer = globals()[f"command_{args.command.replace('-', '_')}"](library, args)
    except ContentError as error:
        print(json.dumps({"error": str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2
    print(json.dumps(answer, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
