"""Marketing tool configuration. No request leaves the computer: HTTP is replaced."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "marketing/scripts"))
sys.dont_write_bytecode = True
import content  # noqa: E402
import tools  # noqa: E402


class ToolsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name) / "company"
        self.project.mkdir()
        home = mock.patch.dict(os.environ, {"HOME": str(Path(tmp.name) / "home")})
        home.start()
        self.addCleanup(home.stop)
        self.calls = []
        self.reply = {"id": "1"}
        fake = mock.patch.object(tools, "http_get", lambda url, token: self.calls.append((url, token)) or self.reply)
        fake.start()
        self.addCleanup(fake.stop)
        self.env = {}

    def run_tool(self, *args, ok=True):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = tools.main(["--project", str(self.project), *args], env=self.env)
        self.assertEqual(code, 0 if ok else 2, err.getvalue() + out.getvalue())
        return json.loads(out.getvalue() if ok else err.getvalue())

    def configure(self, tool="meta-ads", access="read", fields=("ad_account_id=1234567",), **options):
        args = [arg for field in fields for arg in ("--set", field)]
        return self.run_tool("configure", tool, "--access", access, "--by", "Gerente", *args, **options)

    def test_every_tool_is_well_formed(self):
        for tool, spec in tools.TOOLS.items():
            self.assertIn("read", spec["scopes"], tool)
            self.assertTrue(set(spec["scopes"]) <= set(tools.LEVELS), tool)
            if "check" in spec:
                self.assertTrue(spec["check"].startswith("https://"), tool)
                self.assertRegex(spec["env"], r"_TOKEN$")
            self.assertTrue("check" in spec or "mcp" in spec, tool)

    def test_secrets_and_unknown_fields_are_refused(self):
        error = self.configure(fields=("access_token=EAAB123",), ok=False)["error"]
        self.assertIn("never fields", error)
        self.assertNotIn("EAAB123", error)
        for bad in ("ad_account_id=123/../me", "ad_account_id=abc"):
            self.configure(fields=(bad,), ok=False)
        self.assertFalse((self.project / "marketing-content/tools.json").exists())

    def test_levels_are_limited_by_tool(self):
        self.configure("google-analytics", "publish", ("property_id=123456",), ok=False)
        self.configure("unknown-tool", ok=False)

    def test_missing_key_is_explained_and_nothing_is_sent(self):
        self.configure()
        self.assertIn("META_ADS_TOKEN", self.run_tool("check", "meta-ads", ok=False)["error"])
        self.assertEqual(self.calls, [])

    def test_check_calls_only_the_official_address(self):
        self.configure()
        self.env["META_ADS_TOKEN"] = "SECRET"
        self.assertTrue(self.run_tool("check", "meta-ads")["ok"])
        self.assertEqual(self.calls[0][0],
                         "https://graph.facebook.com/v27.0/act_1234567?fields=id,name,account_status,currency")
        saved = (self.project / "marketing-content/tools.json").read_text()
        self.assertNotIn("SECRET", saved)

    def test_edited_file_cannot_change_the_address(self):
        self.configure()
        path = self.project / "marketing-content/tools.json"
        data = json.loads(path.read_text())
        data["meta-ads"]["fields"]["ad_account_id"] = "1@evil.example/"
        path.write_text(json.dumps(data))
        self.env["META_ADS_TOKEN"] = "SECRET"
        self.run_tool("check", "meta-ads", ok=False)
        self.assertEqual(self.calls, [])

    def test_search_console_site_must_belong_to_the_key(self):
        self.configure("search-console", fields=("site_url=https://imob.example/",))
        self.env["GOOGLE_ACCESS_TOKEN"] = "t"
        self.reply = {"siteEntry": [{"siteUrl": "https://outro.example/"}]}
        self.assertFalse(self.run_tool("check", "search-console")["ok"])
        self.reply = {"siteEntry": [{"siteUrl": "https://imob.example/"}]}
        self.assertTrue(self.run_tool("check", "search-console")["ok"])

    def test_write_permission_in_a_copied_project_is_ignored(self):
        self.configure()
        path = self.project / "marketing-content/tools.json"
        data = json.loads(path.read_text())
        data["meta-ads"]["access"] = "publish"
        path.write_text(json.dumps(data))
        status = self.run_tool("status")["tools"]["meta-ads"]
        self.assertEqual(status["access"], "read")
        self.assertIn("warning", status)

    def test_setup_lists_only_the_permissions_of_the_level(self):
        self.configure()
        read = self.run_tool("setup", "meta-ads")
        self.assertNotIn("ads_management", read["grant_only_these_permissions"])
        self.assertEqual(read["official_mcp_server"]["add_to_claude_settings"],
                         {"permissions": {"ask": ["mcp__meta-ads__*"]}})
        self.configure(access="publish", fields=("ad_account_id=1234567", "app_id=7654321"))
        write = self.run_tool("setup", "meta-ads")
        self.assertIn("ads_management", write["grant_only_these_permissions"])
        self.assertIn("--client-id 7654321 ", write["official_mcp_server"]["install_command_for_the_user"])

    def test_custom_tool_needs_a_note(self):
        self.configure("custom-portal", fields=(), ok=False)
        self.run_tool("configure", "custom-portal", "--access", "read", "--by", "G", "--note", "portal por planilha")
        self.run_tool("check", "custom-portal", ok=False)

    def test_publishing_needs_permission_and_approved_text(self):
        with contextlib.redirect_stdout(io.StringIO()):
            content.main(["--project", str(self.project), "init"])
            (self.project / "a.md").write_text("Post de exemplo. CRECI-SP 12345-J.", encoding="utf-8")
            content.main(["--project", str(self.project), "new", "--file", "a.md", "--title", "Post",
                          "--type", "social-post", "--channel", "instagram", "--jurisdiction", "brazil"])
        self.configure("meta-pages", fields=("page_id=1234567",))
        gate = ("can-publish", "post-001", "--tool", "meta-pages")
        self.assertEqual(len(self.run_tool(*gate)["reasons"]), 2)
        self.configure("meta-pages", "publish", ("page_id=1234567",))
        self.assertIn("not approved", self.run_tool(*gate)["reasons"][0])
        with contextlib.redirect_stdout(io.StringIO()):
            content.main(["--project", str(self.project), "approve", "post-001", "--by", "Ana"])
        self.assertTrue(self.run_tool(*gate)["allowed"])
        (self.project / "marketing-content/items/post-001/v1.md").write_text("outro texto", encoding="utf-8")
        self.assertIn("changed", self.run_tool(*gate)["reasons"][0])

    def test_disable_removes_the_permission(self):
        self.configure(access="publish")
        self.run_tool("disable", "meta-ads")
        self.configure()
        self.assertEqual(self.run_tool("status")["tools"]["meta-ads"]["access"], "read")


if __name__ == "__main__":
    unittest.main()
