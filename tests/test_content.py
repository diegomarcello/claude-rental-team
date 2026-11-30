import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "marketing/scripts"))
sys.path.insert(0, str(ROOT / "tests"))
sys.dont_write_bytecode = True
import content  # noqa: E402
import test_knowledge  # noqa: E402

GOOD = "Apartamento de 2 dormitórios com 65 m² e 1 vaga. Aluguel de R$ 2.500. CRECI-SP 12345-J."


class Library:
    """Helpers over a temporary company project."""

    def run_content(self, *args, ok=True, today="2026-12-01"):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = content.main(["--project", str(self.project), "--today", today, *args])
        self.assertEqual(code, 0 if ok else 2, err.getvalue() + out.getvalue())
        return json.loads(out.getvalue() if ok else err.getvalue())

    def draft(self, text=GOOD, name="anuncio.md", title="Apartamento Centro", kind="listing",
              jurisdiction="brazil", extra=("--property", "AP-1", "--authorization", "AUT-7")):
        (self.project / name).write_text(text, encoding="utf-8")
        return self.run_content("new", "--file", name, "--title", title, "--type", kind, "--channel", "portal",
                                "--jurisdiction", jurisdiction, *extra)

    def published(self, **options):
        item = self.draft(**options)["id"]
        self.run_content("approve", item, "--by", "Coordenação")
        self.run_content("publish", item, "--where", "Portal A")
        return item


class ContentTest(Library, unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        self.run_content("init")

    def rules(self, **changes):
        path = self.project / "marketing-content/rules.json"
        path.write_text(json.dumps({**json.loads(path.read_text()), **changes}), encoding="utf-8")

    def test_init_keeps_existing_files(self):
        brand = self.project / "marketing-content/brand.md"
        brand.write_text("minha marca")
        self.assertEqual(self.run_content("init")["created"], [])
        self.assertEqual(brand.read_text(), "minha marca")

    def test_good_listing_passes(self):
        self.assertEqual(self.draft()["errors"], [])

    def test_checks_find_problems(self):
        result = self.draft("Ótimo imóvel, sem crianças, ideal para casal, rentabilidade garantida. "
                            "{{preco}} TODO CPF 529.982.247-25", extra=())
        errors, warnings = " | ".join(result["errors"]), " | ".join(result["warnings"])
        for expected in ("sem criancas", "{{preco}}", "TODO", "identification", "CRECI", "authorization"):
            self.assertIn(expected, errors)
        self.assertIn("ideal para casal", warnings)
        self.assertIn("rentabilidade garantida", warnings)

    def test_portuguese_word_todo_is_not_a_placeholder(self):
        self.assertEqual(self.draft(GOOD + " Piso novo em todo o apartamento.")["errors"], [])

    def test_company_rules(self):
        self.rules(required_text=[{"text": "Imobiliária Exemplo", "jurisdictions": ["brazil"]}],
                   forbidden_terms=["pechincha"], max_chars={"portal": 40})
        errors = " | ".join(self.draft(GOOD + " Uma pechincha!")["errors"])
        for expected in ("Imobiliária Exemplo", "pechincha", "limit for portal is 40"):
            self.assertIn(expected, errors)

    def test_broken_rules_are_reported(self):
        self.rules(forbidden_terms="x")
        (self.project / "a.md").write_text("x")
        self.assertIn("forbidden_terms", self.run_content(
            "new", "--file", "a.md", "--title", "a", "--type", "blog", "--channel", "site",
            "--jurisdiction", "brazil", ok=False)["error"])

    def test_approval_blocks_errors_unless_a_reason_is_given(self):
        item = self.draft("Sem identificação")["id"]
        self.assertIn("CRECI", self.run_content("approve", item, "--by", "Ana", ok=False)["error"])
        self.run_content("approve", item, "--by", "Ana", "--override", "peça interna")
        approval = self.run_content("show", item)["approval"]
        self.assertEqual(approval["override"], "peça interna")
        self.assertTrue(approval["errors"])

    def test_publication_needs_approval_of_the_exact_text(self):
        item = self.draft()["id"]
        self.assertIn("approved", self.run_content("publish", item, "--where", "Portal A", ok=False)["error"])
        self.run_content("approve", item, "--by", "Ana")
        file = self.project / f"marketing-content/items/{item}/v1.md"
        file.write_text(GOOD.replace("2.500", "1.500"), encoding="utf-8")
        self.assertIn("changed", self.run_content("publish", item, "--where", "Portal A", ok=False)["error"])
        self.assertEqual(self.run_content("due")["changed_after_approval"][0]["id"], item)

    def test_property_change_flags_online_content(self):
        item = self.published()
        affected = self.run_content("property", "ap-1", "--event", "rented")["affected"]
        self.assertEqual(affected[0]["online"], ["Portal A"])
        self.assertEqual(self.run_content("due")["remove_or_update_now"][0]["id"], item)
        self.assertFalse((self.project / f"marketing-content/approved/{item}.md").exists())
        self.assertIn("revise", self.run_content("approve", item, "--by", "Ana", ok=False)["error"])
        self.assertIn("online", self.run_content("archive", item, "--reason", "alugado", ok=False)["error"])
        self.run_content("unpublish", item)
        self.run_content("archive", item, "--reason", "alugado")
        self.assertNotIn("needs_update", self.run_content("due"))

    def test_new_version_must_be_published_again(self):
        item = self.published()
        (self.project / "novo.md").write_text(GOOD.replace("2.500", "2.700"), encoding="utf-8")
        self.run_content("revise", item, "--file", "novo.md")
        self.run_content("approve", item, "--by", "Ana")
        self.assertEqual(self.run_content("due")["publish_new_version"][0]["id"], item)
        self.run_content("publish", item, "--where", "Portal A")
        self.assertNotIn("publish_new_version", self.run_content("due"))
        self.assertTrue((self.project / f"marketing-content/items/{item}/v1.md").exists())

    def test_dates(self):
        item = self.draft(extra=("--authorization", "A", "--expires", "2026-12-10",
                                 "--rights-until", "2026-12-05"))["id"]
        self.run_content("approve", item, "--by", "Ana")
        self.run_content("publish", item, "--where", "Portal A")
        soon = self.run_content("due")
        self.assertEqual({k for k in soon if k.endswith("ing")}, {"expiring", "rights_ending"})
        later = self.run_content("due", today="2027-01-15")
        for group in ("expired", "rights_ended", "review_overdue", "remove_or_update_now"):
            self.assertIn(group, later)
        self.assertIn("passed", self.run_content(
            "publish", item, "--where", "Portal B", today="2027-01-15", ok=False)["error"])

    def test_invalid_date_is_rejected(self):
        (self.project / "a.md").write_text(GOOD, encoding="utf-8")
        self.assertIn("date", self.run_content(
            "new", "--file", "a.md", "--title", "a", "--type", "blog", "--channel", "site",
            "--jurisdiction", "brazil", "--expires", "31/12/2026", ok=False)["error"])

    def test_no_knowledge_base(self):
        self.assertEqual(self.run_content("index-plan"), {"knowledge_base": False})


class ContentWithKnowledgeTest(Library, test_knowledge.Case):
    """The index plan drives the real knowledge tool against the simulated services."""

    def test_index_follows_the_library(self):
        self.init_pinecone()
        self.run_content("init")
        item = self.published()

        def apply():
            plan = self.run_content("index-plan")
            for doc in plan["add"]:
                self.run_kb("add", doc["file"], "--category", doc["category"], "--jurisdiction",
                            doc["jurisdiction"], "--status", doc["status"], "--approved-by", doc["approved_by"],
                            "--title", doc["title"])
            if plan["remove"]:
                self.run_kb("remove", *plan["remove"])
            return plan

        self.assertEqual(len(apply()["add"]), 1)
        self.assertEqual(apply(), {"knowledge_base": True, "add": [], "remove": []})
        found = self.run_kb("search", "apartamento", "--category", "brand-guide",
                            "--category", "marketing-content")["results"]
        self.assertEqual(found[0]["title"], "Apartamento Centro")
        self.run_content("property", "AP-1", "--event", "rented")
        self.assertEqual(len(apply()["remove"]), 1)
        self.assertEqual(self.run_kb("list")["documents"], [])
        self.assertEqual(self.run_content("show", item)["status"], "needs-update")

if __name__ == "__main__":
    unittest.main()
