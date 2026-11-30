"""Knowledge base tests.

Embedding services and Pinecone are simulated by a local server that follows the
documented request shapes. ChromaDB tests run only where chromadb is installed.
"""
import contextlib
import importlib.util
import io
import json
import math
import os
import re
import sys
import tempfile
import threading
import unittest
import zipfile
import zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parents[1] / "knowledge/scripts"
sys.path.insert(0, str(SCRIPTS))
sys.dont_write_bytecode = True
import kb_backends  # noqa: E402
import kb_documents  # noqa: E402
import knowledge  # noqa: E402

DEPOSIT = ("# Caução\n\nNa locação residencial a empresa aceita caução em dinheiro limitada a três aluguéis, "
           "depositada em conta de poupança vinculada.")
EVICTION = ("# Despejo\n\nAntes da ação de despejo o jurídico envia notificação extrajudicial e aguarda "
            "a resposta do inquilino.")


def toy_vector(text):
    vector = [0.0] * 64
    for word in re.findall(r"\w+", text.lower()):
        vector[zlib.crc32(word.encode()) % 64] += 1
    length = math.sqrt(sum(x * x for x in vector)) or 1
    return [x / length for x in vector]


class Fake(BaseHTTPRequestHandler):
    documents = {}
    requests = []
    fail = None

    def log_message(self, *args):
        pass

    def answer(self, status, body, headers=()):
        raw = json.dumps(body).encode()
        self.send_response(status)
        for name, value in headers:
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Fake.requests.append((self.path, dict(self.headers), body))
        if Fake.fail and self.path.endswith(Fake.fail):
            return self.answer(500, {"error": f"boom {self.headers.get('Api-Key')}"})
        if self.path == "/redirect":
            return self.answer(307, {}, [("Location", "/api/embed")])
        if self.path == "/api/embed":
            return self.answer(200, {"embeddings": [toy_vector(t) for t in body["input"]]})
        if self.path == "/v1/embeddings":
            data = [{"index": i, "embedding": toy_vector(t)} for i, t in enumerate(body["input"])]
            return self.answer(200, {"data": data[::-1]})
        action = self.path.rsplit("/", 1)[1]
        if action == "upsert":
            Fake.documents.update({d["_id"]: d for d in body["documents"]})
            return self.answer(202, {"upserted_count": len(body["documents"])})
        if action == "delete":
            for key in body["ids"]:
                Fake.documents.pop(key, None)
            return self.answer(202, {})
        vector = body["score_by"][0]["values"]
        matches = [{"_id": key, "_score": sum(a * b for a, b in zip(vector, d["embedding"])), "doc_id": d["doc_id"]}
                   for key, d in Fake.documents.items()
                   if all(d[f] in c["$in"] for f, c in body.get("filter", {}).items())]
        matches.sort(key=lambda m: -m["_score"])
        return self.answer(200, {"matches": matches[:body["top_k"]]})


class Case(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        Fake.documents, Fake.requests, Fake.fail = {}, [], None
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "company"
        self.project.mkdir()
        patcher = mock.patch.dict(os.environ, {"HOME": str(Path(tmp.name) / "home")})
        patcher.start()
        self.addCleanup(patcher.stop)
        self.env = {"PINECONE_API_KEY": "SECRET-123"}
        self.write("caucao.md", DEPOSIT)
        self.write("despejo.md", EVICTION)

    def write(self, name, text):
        (self.project / name).write_text(text, encoding="utf-8")

    def run_kb(self, *args, ok=True):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = knowledge.main(["--project", str(self.project), *args], env=self.env)
        self.assertEqual(code, 0 if ok else 2, err.getvalue() + out.getvalue())
        return json.loads(out.getvalue() if ok else err.getvalue())

    def add(self, *files, jurisdiction="brazil", extra=(), ok=True):
        return self.run_kb("add", *files, "--category", "legal-practice", "--jurisdiction", jurisdiction,
                           *extra, ok=ok)

    def init_pinecone(self, embedder="ollama", extra=()):
        url = self.url + ("/v1/embeddings" if embedder == "http" else "")
        return self.run_kb("init", "--backend", "pinecone", "--backend-url", self.url, "--embedder", embedder,
                           "--embedder-url", url, *extra)


class DocumentsTest(Case):
    def test_docx_is_read(self):
        path = self.project / "modelo.docx"
        ns = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("word/document.xml", f'<w:document xmlns:w="{ns}"><w:body>'
                             "<w:p><w:r><w:t>Cláusula 1</w:t></w:r></w:p>"
                             "<w:p><w:r><w:t>O prazo é </w:t></w:r><w:r><w:t>de 30 meses.</w:t></w:r></w:p>"
                             "</w:body></w:document>")
        self.assertEqual(kb_documents.read_blocks(path), ["Cláusula 1", "O prazo é de 30 meses."])

    def test_docx_with_entities_is_rejected(self):
        path = self.project / "ataque.docx"
        with zipfile.ZipFile(path, "w") as archive:
            archive.writestr("word/document.xml", '<!DOCTYPE a [<!ENTITY b "c">]><a>&b;</a>')
        with self.assertRaises(kb_documents.KBError):
            kb_documents.read_blocks(path)

    def test_ligatures_are_expanded_and_ordinals_kept(self):
        self.write("lig.md", "noti\ufb01ca\u00e7\u00e3o n\u00ba 5")
        self.assertEqual(kb_documents.read_blocks(self.project / "lig.md"), ["notifica\u00e7\u00e3o n\u00ba 5"])

    def test_long_text_is_split_without_losing_the_end(self):
        text = " ".join(f"frase número {i}." for i in range(600))
        chunks = kb_documents.chunk(["# Título", text])
        self.assertTrue(all(len(c["text"]) <= kb_documents.CHUNK_CHARS for c in chunks))
        self.assertIn("frase número 599.", chunks[-1]["text"])
        self.assertEqual(chunks[-1]["section"], "Título")

    def test_personal_data_is_counted_not_shown(self):
        found = kb_documents.find_personal_data(
            "CPF 529.982.247-25 ou 52998224725, ana@example.com, (11) 98765-4321")
        self.assertEqual(found, {"cpf": 2, "email": 1, "phone": 1})
        self.assertEqual(kb_documents.find_personal_data("Contrato 12345678900 de 30 meses"), {})


class ConfigTest(Case):
    def check(self, backend, embedder=None):
        return kb_backends.validate_config({"backend": backend, "embedder": embedder or {"type": "ollama"}})

    def test_rejects_secrets_and_unsafe_addresses(self):
        for backend in ({"type": "pinecone", "url": "x.pinecone.io", "api_key": "abc"},
                        {"type": "pinecone", "url": "http://x.pinecone.io"},
                        {"type": "pinecone", "url": "https://user:pw@x.pinecone.io"},
                        {"type": "pinecone", "url": "x.pinecone.io", "api_key_env": "AWS_SECRET_ACCESS_KEY"},
                        {"type": "chroma-local", "collection": "../x"}):
            with self.assertRaises(kb_documents.KBError, msg=backend):
                self.check(backend)

    def test_only_external_places_are_destinations(self):
        self.assertEqual(kb_backends.destinations(self.check({"type": "chroma-local"})), [])
        leaving = kb_backends.destinations(self.check({"type": "pinecone", "url": "abc.pinecone.io"}))
        self.assertIn("https://abc.pinecone.io", leaving[0])

    def test_external_use_needs_approval_stored_outside_the_project(self):
        self.run_kb("init", "--backend", "pinecone", "--backend-url", "abc.invalid", "--embedder", "ollama")
        self.assertIn("approve", self.add("caucao.md", ok=False)["error"])
        self.run_kb("approve", "--by", "Diretoria")
        self.assertTrue(self.run_kb("approve")["approved"])
        self.assertFalse((self.project / "private/knowledge/knowledge-approvals.json").exists())
        self.run_kb("init", "--force", "--backend", "pinecone", "--backend-url", "other.invalid",
                    "--embedder", "ollama")
        self.assertFalse(self.run_kb("approve")["approved"], "a new destination needs a new approval")
        self.assertEqual(Fake.requests, [])

    def test_certificate_problem_is_explained(self):
        failure = kb_backends.urllib.error.URLError("[SSL: CERTIFICATE_VERIFY_FAILED] no issuer")
        with mock.patch.object(kb_backends.urllib.request.OpenerDirector, "open", side_effect=failure):
            with self.assertRaisesRegex(kb_documents.KBError, "SSL_CERT_FILE"):
                kb_backends.post_json("https://x.invalid", {}, {})

    def test_redirects_are_not_followed(self):
        with self.assertRaises(kb_documents.KBError):
            kb_backends.post_json(f"{self.url}/redirect", {"input": ["a"]}, {"Api-Key": "k"})
        self.assertEqual(len(Fake.requests), 1)


class PineconeFlowTest(Case):
    def test_add_search_filter_remove(self):
        self.init_pinecone()
        self.add("caucao.md")
        self.add("despejo.md", jurisdiction="europe")
        best = self.run_kb("search", "qual o limite da caução em dinheiro")["results"]
        self.assertEqual(best[0]["title"], "caucao")
        self.assertIn("três aluguéis", best[0]["text"])
        only = self.run_kb("search", "caução", "--jurisdiction", "europe")["results"]
        self.assertEqual({r["title"] for r in only}, {"despejo"})
        self.assertEqual(self.run_kb("search", "caução", "--approved-only")["results"], [])
        self.run_kb("remove", best[0]["document"])
        self.assertEqual(len(Fake.documents), 1)

    def test_text_is_not_sent_to_the_database(self):
        self.init_pinecone()
        self.add("caucao.md")
        sent = [(path, headers, body) for path, headers, body in Fake.requests if "/documents/" in path]
        self.assertNotIn("aluguéis", json.dumps([body for *_, body in sent], ensure_ascii=False))
        path, headers, body = sent[0]
        self.assertEqual(path, "/namespaces/rental-team/documents/upsert")
        self.assertEqual(headers["X-Pinecone-Api-Version"], "2026-07")
        self.assertEqual(set(body["documents"][0]),
                         {"_id", "embedding", "doc_id", "jurisdiction", "category"})

    def test_dry_run_sends_nothing(self):
        self.init_pinecone()
        report = self.add("caucao.md", extra=["--dry-run"])
        self.assertEqual(report["documents"][0]["chunks"], 1)
        self.assertEqual(Fake.requests, [])

    def test_personal_data_blocks_until_a_reason_is_given(self):
        self.init_pinecone()
        self.write("ficha.md", "Locatário CPF 529.982.247-25")
        error = self.add("ficha.md", ok=False)["error"]
        self.assertNotIn("529", error)
        self.assertEqual(Fake.requests, [])
        self.add("ficha.md", extra=["--allow-personal-data", "autorizado pelo DPO"])
        listed = self.run_kb("list")["documents"][0]
        self.assertEqual(listed["personal_data"]["reason"], "autorizado pelo DPO")

    def test_update_replaces_old_chunks_and_unchanged_is_skipped(self):
        self.init_pinecone()
        self.write("longo.md", "\n\n".join(f"# Cláusula {i}\n\ntexto {i}" for i in range(5)))
        self.add("longo.md")
        self.assertEqual(len(Fake.documents), 5)
        self.assertEqual(self.add("longo.md")["documents"][0]["result"], "unchanged")
        self.write("longo.md", "# Cláusula única\n\nnovo texto")
        self.assertEqual(self.add("longo.md")["documents"][0]["result"], "updated")
        self.assertEqual(len(Fake.documents), 1)

    def test_failed_upload_is_hidden_and_can_be_removed(self):
        self.init_pinecone()
        self.add("despejo.md")
        Fake.fail = "/upsert"
        error = self.add("caucao.md", ok=False)["error"]
        self.assertNotIn("SECRET-123", error)
        Fake.fail = None
        states = {d["title"]: d["state"] for d in self.run_kb("list")["documents"]}
        self.assertEqual(states, {"despejo": "indexed", "caucao": "incomplete"})
        self.assertEqual({r["title"] for r in self.run_kb("search", "caução")["results"]}, {"despejo"})
        doc = next(d["id"] for d in self.run_kb("list")["documents"] if d["title"] == "caucao")
        self.run_kb("remove", doc)

    def test_unknown_database_entries_are_ignored(self):
        self.init_pinecone()
        self.add("caucao.md")
        Fake.documents["intruso-00000"] = {"_id": "intruso-00000", "embedding": toy_vector("caução"),
                                           "doc_id": "intruso", "jurisdiction": "brazil",
                                           "category": "legal-practice"}
        answer = self.run_kb("search", "caução")
        self.assertEqual({r["title"] for r in answer["results"]}, {"caucao"})
        self.assertTrue(answer["warnings"])

    def test_model_change_requires_reindex(self):
        self.init_pinecone()
        self.add("caucao.md")
        self.init_pinecone("http", ["--model", "m", "--force"])
        self.env["OPENAI_API_KEY"] = "k"
        self.assertIn("reindex", self.run_kb("search", "caução", ok=False)["error"])
        self.assertTrue(self.run_kb("reindex")["warnings"])
        self.assertEqual(self.run_kb("search", "caução")["results"][0]["title"], "caucao")

    def test_missing_key_is_explained(self):
        self.init_pinecone()
        self.env.clear()
        self.assertIn("PINECONE_API_KEY", self.run_kb("check", ok=False)["error"])


@unittest.skipUnless(importlib.util.find_spec("chromadb"), "chromadb is not installed")
class ChromaFlowTest(Case):
    def test_add_search_filter_update_remove(self):
        self.run_kb("init", "--backend", "chroma-local", "--embedder", "ollama", "--embedder-url", self.url)
        self.assertEqual(self.run_kb("check")["dimension"], 64)
        self.add("caucao.md")
        self.add("despejo.md", jurisdiction="europe")
        best = self.run_kb("search", "limite da caução em dinheiro", "--jurisdiction", "brazil",
                           "--category", "legal-practice")["results"]
        self.assertEqual([r["title"] for r in best], ["caucao"])
        self.write("caucao.md", "# Caução\n\nregra nova")
        self.add("caucao.md")
        self.assertIn("regra nova", self.run_kb("search", "regra", "--jurisdiction", "brazil")["results"][0]["text"])
        self.run_kb("remove", best[0]["document"])
        self.assertEqual(self.run_kb("search", "caução", "--jurisdiction", "brazil")["results"], [])


if __name__ == "__main__":
    unittest.main()
