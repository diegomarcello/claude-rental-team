"""Market data collector against a simulated site, Supabase and MongoDB driver."""
import contextlib
import io
import json
import os
import sys
import tempfile
import threading
import types
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "property-management/scripts"))
sys.dont_write_bytecode = True
import collector  # noqa: E402
import md_extract  # noqa: E402
import md_fetch  # noqa: E402
import md_storage  # noqa: E402


needs_collecting = unittest.skipUnless(md_fetch.robots_supported(), "this Python is refused for collecting")


def detail(title, price, extra=""):
    data = {"@type": "Product", "name": title, "offers": {"price": price}}
    return (f'<html><body><script type="application/ld+json">{json.dumps(data)}</script>'
            f'<h1 class="t">{title}</h1><div class="info"><span class="city">Campinas</span></div>'
            f'<p>Área útil: 65 m²</p><p class="date">1ª praça: 10/12/2026 às 14:30</p>{extra}</body></html>')


class Site(BaseHTTPRequestHandler):
    pages = {}
    status = {}
    requests = []
    posts = []

    def log_message(self, *args):
        pass

    def send(self, status, body="", kind="text/html; charset=utf-8", headers=()):
        raw = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(raw)))
        for name, value in headers:
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        Site.requests.append((self.path, self.headers.get("User-Agent"), self.headers.get("Cookie")))
        if self.path in Site.status:
            code, location = Site.status[self.path]
            return self.send(code, "", headers=[("Location", location)] if location else [])
        if self.path not in Site.pages:
            return self.send(404)
        kind = "text/plain" if self.path.endswith(".txt") else "text/html; charset=utf-8"
        if self.path.endswith(".xml"):
            kind = "application/xml"
        return self.send(200, Site.pages[self.path], kind)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        Site.posts.append((self.path, dict(self.headers), body))
        self.send(201)


class Case(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Site)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        Site.status, Site.requests, Site.posts = {}, [], []
        Site.pages = {
            "/robots.txt": "User-agent: *\nDisallow: /privado/\n",
            "/lista": '<a href="/imovel/1">1</a><a href="/imovel/2">2</a><a class="next" href="/lista2">p</a>',
            "/lista2": '<a href="/imovel/3">3</a><a href="/privado/imovel/9">9</a><a href="https://other.invalid/imovel/4">x</a>',
            "/imovel/1": detail("Apartamento 1", "450000.00"),
            "/imovel/2": detail("Casa 2", 900000),
            "/imovel/3": "<html><h1 class='t'>Sala 3</h1><p>Consulte. CPF 529.982.247-25</p></html>",
        }
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "company"
        self.project.mkdir()
        home = mock.patch.dict(os.environ, {"HOME": str(Path(tmp.name) / "home")})
        home.start()
        self.addCleanup(home.stop)
        self.env = {}

    def run_md(self, *args, ok=True, private=True):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = collector.main(["--project", str(self.project), *args], env=self.env, allow_private=private)
        self.assertEqual(code, 0 if ok else 2, err.getvalue() + out.getvalue())
        return json.loads(out.getvalue() if ok else err.getvalue())

    def source(self, **changes):
        source = {
            "id": "leiloes", "name": "Leilões Exemplo", "kind": "auction", "country": "brazil",
            "start_urls": [f"{self.url}/lista"], "detail_pattern": r"/imovel/\d+", "next_selector": "a.next",
            "terms_url": f"{self.url}/termos",
            "fields": {"title": {"css": "h1.t"}, "price": {"jsonld": "offers.price"},
                       "city": {"css": "div.info span.city"}, "area_m2": {"regex": r"Área útil: (\d+)"},
                       "first_auction_date": {"css": "p.date"}, "transaction": {"value": "auction"}},
        }
        source.update(changes)
        (self.project / "fonte.json").write_text(json.dumps(source), encoding="utf-8")
        return self.run_md("source-add", "fonte.json")

    def ready(self, **changes):
        self.run_md("init")
        self.source(**changes)
        self.run_md("approve", "leiloes", "--by", "Gerente")

    def run_source(self):
        return self.run_md("run", "leiloes")["runs"][0]


class ExtractTest(unittest.TestCase):
    def test_numbers(self):
        for text, country, expected in (
                ("R$ 2.500,00", "brazil", 2500), ("R$ 1.500", "brazil", 1500), ("450000.00", "brazil", 450000),
                ("R$ 1.000,00 2ª praça", "brazil", 1000), ("US$ 1,234.50", "united-states", 1234.5),
                ("1 234,56 €", "europe", 1234.56), ("65,5 m²", "brazil", 65.5), ("Consulte", "brazil", None)):
            self.assertEqual(md_extract.number(text, country), expected, text)

    def test_dates(self):
        self.assertEqual(md_extract.date("10/12/2026 às 14h30", "brazil"), "2026-12-10T14:30")
        self.assertEqual(md_extract.date("12/10/2026", "united-states"), "2026-12-10")
        self.assertIsNone(md_extract.date("31/02/2026", "brazil"))

    def test_personal_data_and_unknown_fields_are_dropped(self):
        record = md_extract.normalize({
            "title": "Imóvel de CPF 529.982.247-25, contato a@b.com (11) 98765-4321", "owner_name": "Fulano",
            "description": "devedor Fulano", "notice_url": "javascript:alert(1)", "address": "x" * 900,
        }, "brazil", "https://s.example/i/1")
        self.assertEqual(set(record), {"title", "address"})
        self.assertNotIn("currency", md_extract.normalize({"title": "x", "price": 1}, "europe", "https://s.example/"))
        self.assertNotRegex(record["title"], r"529|@|98765")
        self.assertEqual(len(record["address"]), md_extract.MAX_TEXT)

    def test_unsupported_selector_is_an_error(self):
        with self.assertRaises(ValueError):
            md_extract.select(md_extract.parse("<a>"), "a:nth-child(2)")


class RobotsVersionTest(Case):
    def test_only_versions_that_read_all_rules_are_accepted(self):
        for version in ((3, 12, 0), (3, 12, 16), (3, 13, 0), (3, 13, 13), (3, 14, 0), (3, 14, 4)):
            self.assertFalse(md_fetch.robots_supported(version), version)
        for version in ((3, 13, 14), (3, 13, 18), (3, 14, 5), (3, 15, 0), (3, 16, 0)):
            self.assertTrue(md_fetch.robots_supported(version), version)

    def test_a_refused_python_reads_no_page_but_keeps_the_data_usable(self):
        with mock.patch.object(md_fetch, "robots_supported", return_value=True):
            self.ready()
        Site.requests.clear()
        with mock.patch.object(md_fetch, "robots_supported", return_value=False):
            for command in (("test", "leiloes", f"{self.url}/imovel/1"), ("approve", "leiloes", "--by", "G"),
                            ("run", "leiloes"), ("run", "--all")):
                self.assertIn("collecting needs Python", self.run_md(*command, ok=False)["error"], command)
            self.assertEqual(self.run_md("sources")["sources"][0]["approved_by"], "Gerente")
            self.assertEqual(self.run_md("query")["total"], 0)
        self.assertEqual(Site.requests, [])


@needs_collecting
class FetchTest(Case):
    def fetcher(self, private=True, **options):
        return md_fetch.Fetcher([self.url], 5, "0", allow_private=private, **options)

    def test_private_addresses_are_refused(self):
        for url in ("http://127.0.0.1/x", "http://169.254.169.254/latest", "http://10.0.0.1/"):
            with self.assertRaises(md_fetch.FetchError, msg=url):
                md_fetch.Fetcher([url], 5, "0").check_address(url)
        self.assertEqual(Site.requests, [])

    def test_delay_has_a_floor(self):
        self.assertEqual(md_fetch.Fetcher(["https://a.example"], 0, "0").delay, md_fetch.MIN_DELAY)

    def test_robots_is_obeyed_and_agent_is_honest(self):
        fetcher = self.fetcher()
        with self.assertRaisesRegex(md_fetch.FetchError, "robots"):
            fetcher.get(f"{self.url}/privado/imovel/9")
        self.assertEqual([path for path, *_ in Site.requests], ["/robots.txt"])
        self.assertIn("claude-rental-team-collector", Site.requests[0][1])

    def test_robots_wildcards_and_rule_order_are_obeyed(self):
        Site.pages["/robots.txt"] = ("User-agent: *\nAllow: /\nDisallow: /privado/\n"
                                     "Disallow: /*/secreto\nDisallow: /*.php$\n")
        fetcher = self.fetcher()
        for path in ("/privado/1", "/imovel/secreto", "/imovel/1.php"):
            with self.assertRaisesRegex(md_fetch.FetchError, "robots", msg=path):
                fetcher.get(self.url + path)
        fetcher.get(f"{self.url}/imovel/1")
        self.assertEqual([path for path, *_ in Site.requests], ["/robots.txt", "/imovel/1"])

    def test_crawl_delay_is_respected(self):
        Site.pages["/robots.txt"] = "User-agent: *\nCrawl-delay: 30\n"
        waits = []
        fetcher = self.fetcher(sleep=waits.append)
        fetcher.get(f"{self.url}/lista")
        self.assertTrue(waits and waits[-1] > 20)

    def test_unavailable_robots_blocks(self):
        Site.status["/robots.txt"] = (500, None)
        with self.assertRaises(md_fetch.Blocked):
            self.fetcher().get(f"{self.url}/lista")

    def test_refusal_and_human_check_block(self):
        Site.status["/lista"] = (429, None)
        Site.pages["/lista2"] = "<html><head><title>Just a moment...</title></head></html>"
        for path in ("/lista", "/lista2"):
            with self.assertRaises(md_fetch.Blocked, msg=path):
                self.fetcher().get(self.url + path)

    def test_redirects_are_checked(self):
        Site.status["/fora"] = (302, "https://other.invalid/x")
        Site.status["/proibido"] = (302, "/privado/imovel/9")
        for path in ("/fora", "/proibido"):
            with self.assertRaises(md_fetch.FetchError, msg=path):
                self.fetcher().get(self.url + path)
        self.assertNotIn("/privado/imovel/9", [p for p, *_ in Site.requests])


@needs_collecting
class CollectorTest(Case):
    def test_collection_needs_a_person_approval(self):
        self.run_md("init")
        self.source()
        self.assertIn("approve", self.run_md("run", "leiloes", ok=False)["error"])
        self.run_md("approve", "leiloes", "--by", "Gerente")
        self.source(max_pages=10)
        self.assertEqual(self.run_md("sources")["sources"][0]["approved_by"], "Gerente")
        self.source(start_urls=[f"{self.url}/lista2"])
        self.assertIn("approve", self.run_md("run", "leiloes", ok=False)["error"])

    def test_robots_forbidden_source_cannot_be_approved(self):
        self.run_md("init")
        self.source(start_urls=[f"{self.url}/privado/lista"])
        self.assertIn("robots", self.run_md("approve", "leiloes", "--by", "G", ok=False)["error"])

    def test_logins_and_unknown_fields_are_refused(self):
        self.run_md("init")
        for change in ({"cookies": "a=1"}, {"fields": {"description": {"css": "p"}}},
                       {"delay_seconds": 0}, {"start_urls": ["http://u:p@127.0.0.1/"]}):
            with self.assertRaises(AssertionError, msg=change):
                self.source(**change)

    def test_run_stores_listings_and_queues_incomplete_pages(self):
        self.ready()
        first = self.run_source()
        self.assertEqual((first["new"], first["pending"]), (2, 1))
        self.assertTrue(first["errors"], "the robots.txt refusal is reported")
        listings = self.run_md("query", "--city", "campinas", "--max-price", "500000")["listings"]
        self.assertEqual(listings[0]["data"], {
            "title": "Apartamento 1", "price": 450000.0, "city": "Campinas", "area_m2": 65.0,
            "first_auction_date": "2026-12-10T14:30", "transaction": "auction", "currency": "BRL"})
        page = self.run_md("pending")["pages"][0]
        self.assertNotIn("529.982", json.dumps(page))
        self.assertTrue(all(cookie is None for *_, cookie in Site.requests))

    def test_changes_and_removals(self):
        self.ready()
        Site.pages["/lista2"] = ""
        self.run_source()
        Site.pages["/imovel/1"] = detail("Apartamento 1", "400000.00")
        Site.pages["/lista"] = '<a href="/imovel/1">1</a><a class="next" href="/lista2">p</a>'
        second = self.run_source()
        self.assertEqual((second["changed"], second["gone"], second["complete_run"]), (1, 1, True))
        events = self.run_md("changes", "--since", "2000-01-01")["events"]
        self.assertEqual(sorted(e["event"] for e in events), ["changed", "gone", "new", "new"])
        change = next(e for e in events if e["event"] == "changed")
        self.assertEqual(change["detail"], {"price": [450000.0, 400000.0]})

    def test_incomplete_run_never_marks_listings_as_gone(self):
        self.ready()
        Site.pages["/lista2"] = ""
        self.run_source()
        for failure in ((429, None), (500, None)):
            Site.status["/imovel/1"] = failure
            self.assertEqual(self.run_source()["gone"], 0)
        Site.status = {}
        Site.pages["/lista"] = "<p>site novo</p>"
        self.assertEqual(self.run_source()["gone"], 0)
        self.assertEqual(self.run_md("query")["total"], 2)

    def test_block_stops_the_source(self):
        self.ready()
        Site.status["/imovel/1"] = (403, None)
        summary = self.run_source()
        self.assertIn("403", summary["blocked"])
        self.assertNotIn("/imovel/2", [p for p, *_ in Site.requests])

    def test_sitemap(self):
        Site.pages["/mapa.xml"] = f"<?xml version='1.0'?><urlset><url><loc>{self.url}/imovel/1</loc></url></urlset>"
        self.ready(start_urls=[f"{self.url}/mapa.xml"])
        self.assertEqual(self.run_source()["new"], 1)

    def test_import_completes_pending_and_rejects_other_sites(self):
        self.ready()
        self.run_source()
        (self.project / "r.json").write_text(json.dumps([
            {"url": f"{self.url}/imovel/3", "price": "R$ 120.000,00", "owner": "x"},
            {"url": "https://other.invalid/imovel/4", "title": "x", "price": 1}]), encoding="utf-8")
        result = self.run_md("import", "leiloes", "r.json")
        self.assertEqual((result["new"], len(result["rejected"])), (1, 1))
        self.assertEqual(self.run_md("pending")["total"], 0)
        sala = self.run_md("query", "--max-price", "130000")["listings"][0]["data"]
        self.assertEqual(sala, {"title": "Sala 3", "price": 120000.0, "transaction": "auction", "currency": "BRL"})

    def test_csv_export_neutralises_formulas(self):
        Site.pages["/imovel/1"] = detail("=HYPERLINK(1)", 10)
        self.ready()
        self.run_source()
        self.run_md("query", "--csv", "saida.csv")
        self.assertIn("'=HYPERLINK(1)", (self.project / "saida.csv").read_text())


class SyncTest(Case):
    @needs_collecting
    def test_supabase_receives_only_changes(self):
        self.run_md("init", "--sync", "supabase", "--url", self.url)
        self.source()
        self.run_md("approve", "leiloes", "--by", "G")
        self.run_source()
        self.assertIn("SUPABASE_SECRET_KEY", self.run_md("sync", ok=False)["error"])
        self.env["SUPABASE_SECRET_KEY"] = "sb_secret_abc"
        self.assertEqual(self.run_md("sync")["sent"], 2)
        path, headers, rows = Site.posts[0]
        headers = {k.lower(): v for k, v in headers.items()}
        self.assertEqual(path, "/rest/v1/market_listings?on_conflict=key")
        self.assertEqual(headers["apikey"], "sb_secret_abc")
        self.assertNotIn("authorization", headers)
        self.assertIn("merge-duplicates", headers["prefer"])
        self.assertEqual(set(rows[0]), {"key", "source_id", "url", "status", "data", "first_seen",
                                        "last_seen", "changed_at"})
        self.assertEqual(self.run_md("sync")["sent"], 0)
        self.assertIn("enable row level security", self.run_md("supabase-sql")["run_in_supabase_sql_editor"])

    def test_external_destination_needs_approval(self):
        self.run_md("init", "--sync", "supabase", "--url", "https://abc.invalid")
        self.env["SUPABASE_SECRET_KEY"] = "sb_secret_abc"
        self.assertIn("approve-sync", self.run_md("sync", ok=False)["error"])
        self.run_md("approve-sync", "--by", "Diretoria")
        self.assertTrue(self.run_md("approve-sync")["approved"])
        self.run_md("init", "--force", "--sync", "supabase", "--url", "https://other.invalid")
        self.assertFalse(self.run_md("approve-sync")["approved"])

    def test_secrets_cannot_be_stored(self):
        for sync in ({"type": "mongodb", "uri": "mongodb://u:p@h"}, {"type": "supabase", "url": "http://x.example"},
                     {"type": "supabase", "url": "https://x.example", "key_env": "AWS_SECRET"}):
            with self.assertRaises(md_storage.StorageError, msg=sync):
                md_storage.validate_sync(sync)

    def test_mongodb_destination_hides_credentials(self):
        settings = md_storage.validate_sync({"type": "mongodb"})
        remote = md_storage.destination(settings, {"RT_MONGODB_URI": "mongodb+srv://user:pw@cluster.example/db"})
        self.assertIn("cluster.example", remote)
        self.assertNotIn("pw", remote)
        self.assertEqual(md_storage.destination(settings, {"RT_MONGODB_URI": "mongodb://localhost:27017"}), "")

    @needs_collecting
    def test_mongodb_upserts_by_key(self):
        calls = []
        collection = types.SimpleNamespace(bulk_write=lambda ops, ordered: calls.append(ops))
        driver = types.SimpleNamespace(MongoClient=lambda uri, **options: FakeClient(collection),
                                       UpdateOne=lambda query, update, upsert: (query, update, upsert))
        self.run_md("init", "--sync", "mongodb")
        self.source()
        self.run_md("approve", "leiloes", "--by", "G")
        self.run_source()
        self.env["RT_MONGODB_URI"] = "mongodb://localhost:27017"
        with mock.patch.dict(sys.modules, {"pymongo": driver}):
            self.assertEqual(self.run_md("sync")["sent"], 2)
        query, update, upsert = calls[0][0]
        self.assertTrue(upsert)
        self.assertEqual(query["_id"], update["$set"]["key"])


class FakeClient:
    def __init__(self, collection):
        self.collection = collection

    def __getitem__(self, name):
        return {"market_listings": self.collection}

    def close(self):
        pass


if __name__ == "__main__":
    unittest.main()
