import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
sys.path.insert(0, str(DOCS))
sys.dont_write_bytecode = True
import build  # noqa: E402

CONTENT = {p.name: p.read_text(encoding="utf-8") for p in (DOCS / "content").glob("*.md")}
CONTENT_EN = {p.name: p.read_text(encoding="utf-8") for p in (DOCS / "content" / "en").glob("*.md")}


class DocsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = build.build()

    def test_generated_pages_are_up_to_date(self):
        for path, text in self.pages.items():
            self.assertEqual(path.read_text(encoding="utf-8"), text,
                             f"{path.name} is out of date: run python3 docs/build.py")
        self.assertEqual(sorted([*DOCS.glob("*.html"), *(DOCS / "en").glob("*.html")]), sorted(self.pages))

    def test_every_content_file_is_a_page(self):
        self.assertEqual(sorted(CONTENT), sorted(f"{name}.md" for name, _ in build.PAGES))
        self.assertEqual(sorted(CONTENT_EN), sorted(f"{name}.md" for name, _ in build.PAGES_EN))
        self.assertEqual(len(build.PAGES), len(build.PAGES_EN))

    def test_header_has_the_support_button_and_the_language_switch(self):
        for path, text in self.pages.items():
            self.assertIn(f'<a class="support" href="{build.SUPPORT_URL}" target="_blank" rel="noopener"', text, path.name)
            other = "../" if path.parent.name == "en" else "en/"
            self.assertIn(f'<a class="language" href="{other}', text, path.name)
        self.assertEqual(build.SUPPORT_URL, "https://zuquis-support.lovable.app/")

    def test_both_editions_describe_the_same_numbers(self):
        for path, text in self.pages.items():
            if path.name == "index.html":
                counts = re.findall(r"<dd>(\d+)</dd>", text)
                self.assertEqual(len(counts), 4, path)
                self.assertEqual(counts, re.findall(r"<dd>(\d+)</dd>", self.pages[DOCS / "index.html"]))

    def test_local_links_and_anchors_resolve(self):
        ids = {p.resolve(): set(re.findall(r' id="([^"]+)"', t)) for p, t in self.pages.items()}
        for path, text in self.pages.items():
            found = re.findall(r' id="([^"]+)"', text)
            self.assertEqual(len(found), len(set(found)), f"repeated id in {path}")
            for target in re.findall(r'(?:href|src)="([^"]+)"', text):
                if "://" in target:
                    continue
                file, _, anchor = target.partition("#")
                resolved = (path.parent / file).resolve() if file else path.resolve()
                self.assertTrue(resolved.is_file(), f"{path.name}: {target}")
                if anchor:
                    self.assertIn(anchor, ids[resolved], f"{path.name}: {target}")

    def test_names_mentioned_in_the_text_exist(self):
        plugins = {name: ROOT / folder for name, folder, _ in build.plugins()}
        for file, text in [*CONTENT.items(), *CONTENT_EN.items()]:
            for plugin, kind in re.findall(r"`/?(rt-[a-z-]+):([a-z-]+)`", text):
                found = [plugins[plugin] / "skills" / kind / "SKILL.md",
                         plugins[plugin] / "commands" / f"{kind}.md"]
                self.assertTrue(any(p.is_file() for p in found), f"{file}: {plugin}:{kind}")
            for plugin in re.findall(r"(rt-[a-z-]+)@claude-rental-team", text):
                self.assertIn(plugin, plugins, file)
            for plugin in re.findall(r"`(rt-[a-z-]+)`", text):
                agent = list(ROOT.glob(f"*/agents/{plugin}.md"))
                self.assertTrue(plugin in plugins or agent, f"{file}: {plugin}")

    def test_preparation_file(self):
        text = (DOCS / "assets/preparacao-claude.txt").read_text(encoding="utf-8")
        plugins = {name: ROOT / folder for name, folder, _ in build.plugins()}
        for plugin, skill in re.findall(r"(rt-[a-z-]+):([a-z-]+)", text):
            self.assertTrue((plugins[plugin] / "skills" / skill / "SKILL.md").is_file(), f"{plugin}:{skill}")
        for plugin in re.findall(r"\brt-[a-z]+(?:-[a-z]+)*", text):
            self.assertIn(plugin, plugins)
        args = re.search(r"^ +(--valor-principal .+)$", text, re.M).group(1)
        script = next(ROOT.glob("*/skills/*/scripts/accounts_receivable.py"))
        out = subprocess.run([sys.executable, "-B", str(script), *args.split()],
                             capture_output=True, text=True, check=True).stdout
        self.assertIn('"2558.33"', out)
        self.assertIn("R$ 2.558,33", CONTENT["preparar-com-claude.md"])

    def test_calculation_examples_match_the_scripts(self):
        text = CONTENT["dia-a-dia.md"]
        expected = {
            "accounts_receivable.py": ('"8.33"', '"2558.33"'),
            "owner_payout.py": ('"4150.00"', '"2026-11-13"'),
        }
        commands = re.findall(r"^python3 (\w+\.py) (.+)$", text, re.M)
        self.assertEqual({name for name, _ in commands}, set(expected))
        for name, args in commands:
            script = next(ROOT.glob(f"*/skills/*/scripts/{name}"))
            out = subprocess.run([sys.executable, "-B", str(script), *args.split()],
                                 capture_output=True, text=True, check=True).stdout
            for value in expected[name]:
                self.assertIn(value, out)
        for shown in ("R$ 8,33", "R$ 2.558,33", "R$ 4.150,00", "13/11/2026"):
            self.assertIn(shown, text)

    def test_english_preparation_file_matches_the_portuguese_one(self):
        english = (DOCS / "assets/preparation-claude.txt").read_text(encoding="utf-8")
        portuguese = (DOCS / "assets/preparacao-claude.txt").read_text(encoding="utf-8")
        plugins = {name: ROOT / folder for name, folder, _ in build.plugins()}
        for plugin, skill in re.findall(r"(rt-[a-z-]+):([a-z-]+)", english):
            self.assertTrue((plugins[plugin] / "skills" / skill / "SKILL.md").is_file(), f"{plugin}:{skill}")
        for plugin in re.findall(r"rt-[a-z]+(?:-[a-z]+)*", english):
            self.assertIn(plugin, plugins)
        for pattern in (r"^ +(--valor-principal .+)$", r"https://[^\s)]+"):
            self.assertEqual(re.findall(pattern, english, re.M), re.findall(pattern, portuguese, re.M))
        self.assertIn("R$ 2,558.33", CONTENT_EN["prepare-with-claude.md"])

    def test_english_calculation_examples_match_the_scripts(self):
        text = CONTENT_EN["daily-use.md"]
        portuguese = CONTENT["dia-a-dia.md"]
        self.assertEqual(re.findall(r"^python3 .+$", text, re.M), re.findall(r"^python3 .+$", portuguese, re.M))
        for shown in ("R$ 8.33", "R$ 2,558.33", "R$ 4,150.00", "2026-11-13"):
            self.assertIn(shown, text)

    def test_english_pages_link_the_english_preparation_file(self):
        self.assertIn("../assets/preparation-claude.txt", CONTENT_EN["prepare-with-claude.md"])
        self.assertTrue((DOCS / "assets/preparation-claude.txt").is_file())


if __name__ == "__main__":
    unittest.main()
