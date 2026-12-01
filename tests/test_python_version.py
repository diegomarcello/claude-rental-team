"""Every script refuses Python older than 3.12."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MESSAGE = "Python 3.12 or newer is required, found 3.11."
SCRIPTS = [ROOT / "docs/build.py"] + sorted(
    path for pattern in ("*/scripts/*.py", "*/skills/*/scripts/*.py") for path in ROOT.glob(pattern)
    if "__main__" in path.read_text(encoding="utf-8"))
HOOK = ROOT / "executive/hooks/setup_check.py"
# runs a script as if the interpreter were older
AS_3_11 = ("import runpy, sys; sys.version_info = (3, 11, 9, 'final', 0); "
           "sys.argv = [sys.argv[1], '--help']; runpy.run_path(sys.argv[0], run_name='__main__')")


def run_as_old(path):
    return subprocess.run([sys.executable, "-B", "-c", AS_3_11, str(path)], input="{}",
                          capture_output=True, text=True, timeout=60)


class PythonVersionTest(unittest.TestCase):
    def test_scripts_are_found(self):
        names = {path.name for path in SCRIPTS}
        self.assertLessEqual({"build.py", "collector.py", "knowledge.py", "content.py", "tools.py"}, names)

    def test_scripts_refuse_an_old_python(self):
        for path in SCRIPTS:
            with self.subTest(path.relative_to(ROOT)):
                done = run_as_old(path)
                self.assertEqual(done.returncode, 2, done.stderr)
                self.assertIn(MESSAGE, json.loads(done.stderr)["error"])
                self.assertEqual(done.stdout, "")

    def test_hook_warns_without_failing_the_session(self):
        done = run_as_old(HOOK)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn(MESSAGE, json.loads(done.stdout)["systemMessage"])


if __name__ == "__main__":
    unittest.main()
