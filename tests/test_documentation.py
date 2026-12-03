"""Keeps the documentation consistent with the repository."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "executive/hooks"))
sys.dont_write_bytecode = True
import setup_check  # noqa: E402


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


MARKET = json.loads(read(".claude-plugin/marketplace.json"))["plugins"]
FOLDERS = {entry["name"]: entry["source"].removeprefix("./") for entry in MARKET}
REPOSITORY = "diegomarcello/claude-rental-team"
SKIP = {".git", ".content-source", "private", "company-templates", "marketing-content"}


def names(folder, pattern):
    return [p.parent.name if p.name == "SKILL.md" else p.stem for p in (ROOT / folder).glob(pattern)]


class DocumentationTest(unittest.TestCase):
    def test_one_version_everywhere(self):
        version = re.search(r"^## (\d+\.\d+\.\d+)", read("CHANGELOG.md"), re.M).group(1)
        self.assertEqual({entry["version"] for entry in MARKET}, {version})
        for folder in FOLDERS.values():
            self.assertEqual(json.loads(read(f"{folder}/.claude-plugin/plugin.json"))["version"], version, folder)
        for path in ROOT.glob("*/skills/*/SKILL.md"):
            self.assertIn(f"  version: {version}\n", path.read_text(encoding="utf-8"), path)
        self.assertIn(f"(v{version})", read("README.md"))

    def test_readme_counts(self):
        readme = read("README.md")
        totals = [0, 0, 0]
        for folder in FOLDERS.values():
            counts = [len(names(folder, p)) for p in ("agents/*.md", "skills/*/SKILL.md", "commands/*.md")]
            totals = [a + b for a, b in zip(totals, counts)]
            row = re.search(rf"^\| \[{folder}\]\({folder}/\) \|.*\| (\d+) \| (\d+) \| (\d+) \|$", readme, re.M)
            self.assertIsNotNone(row, folder)
            self.assertEqual([int(n) for n in row.groups()], counts, folder)
        self.assertIn(f"{len(FOLDERS)} plugins, {totals[0]} agents, {totals[1]} skills, {totals[2]} commands.", readme)

    def test_plugin_readmes_list_their_content(self):
        for plugin, folder in FOLDERS.items():
            text = read(f"{folder}/README.md")
            install = text.split("## Install\n", 1)[1].split("\n## ", 1)[0]
            self.assertIn(REPOSITORY, install, folder)
            self.assertIn(f"Add `{plugin}`", install, folder)
            if folder == "jurisdictions":
                continue
            for name in names(folder, "skills/*/SKILL.md") + names(folder, "agents/*.md"):
                self.assertIn(f"`{name}`", text, f"{folder}: {name}")
            for name in names(folder, "commands/*.md"):
                self.assertIn(f"/{name}", text, f"{folder}: {name}")

    def test_installation_covers_plugins_and_setup_items(self):
        text = read("INSTALLATION.md")
        for plugin in FOLDERS:
            self.assertIn(f"| `{plugin}` |", text)
        for item in setup_check.ITEMS:
            self.assertIn(f"`{item}`", text)

    def test_guide_catalog_lists_every_skill_and_command(self):
        catalog = read("executive/skills/plugin-guide/references/catalog.md")
        for folder in FOLDERS.values():
            for name in names(folder, "skills/*/SKILL.md") + names(folder, "commands/*.md"):
                if not name.startswith("router-") and name != "plugin-guide":
                    self.assertIn(f"`{name}`", catalog, f"{folder}: {name}")
        for plugin in FOLDERS:
            self.assertIn(f"`{plugin}`", catalog)

    def test_links_resolve(self):
        for path in ROOT.rglob("*.md"):
            parts = path.relative_to(ROOT).parts
            # delivered references keep their original links; templates point to files that may not exist yet
            if SKIP & set(parts) or "references" in parts or "assets" in parts or parts[:2] == ("docs", "content"):
                continue
            if path.name == "company-context.md" or (parts[0] == "templates" and path.name.endswith("-template.md")):
                continue
            for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", path.read_text(encoding="utf-8")):
                if "://" not in target:
                    self.assertTrue((path.parent / target).exists(), f"{path.relative_to(ROOT)}: {target}")


if __name__ == "__main__":
    unittest.main()
