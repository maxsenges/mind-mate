"""The Control Dashboard writes the same formats mm.py reads.

Runs the dashboard's real core logic in Node (tests/dashboard_harness.js) against folders
created by mm.py, then reads the results back with mm.py. Skipped when Node is missing.
"""
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MM_PATH = ROOT / "skill" / "mind-mate" / "scripts" / "mm.py"
HARNESS = ROOT / "tests" / "dashboard_harness.js"
NODE = shutil.which("node")

spec = importlib.util.spec_from_file_location("mm", MM_PATH)
mm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mm)


def run_mm(home, *args, stdin=None):
    p = subprocess.run([sys.executable, str(MM_PATH), "--root", str(home), *args], input=stdin,
                       capture_output=True, text=True, encoding="utf-8")
    assert p.returncode == 0, p.stderr
    return p.stdout


@unittest.skipUnless(NODE, "node is not installed")
class DashboardTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / "MindMate"
        subprocess.run([sys.executable, str(MM_PATH), "init", "--root", str(self.home), "--host-name", "J"], check=True, capture_output=True)
        run_mm(self.home, "save-session", "--title", "Arendt first try", "--summary", "s", stdin="**Host:** hi\n")
        run_mm(self.home, "save-session", "--title", "Second session", "--date", "2026-01-02T10:00", stdin="**Host:** more\n")
        sid = sorted(p.stem for p in (self.home / "conversations").rglob("*.md") if "second" in p.stem)[0]
        run_mm(self.home, "log", "--theme", "Hannah Arendt: natality", "--dimension", "head", "--depth", "2", "--intensity", "3", "--agency", "4")
        run_mm(self.home, "log", "--theme", "Facilitation", "--dimension", "polis", "--depth", "1", "--intensity", "3", "--agency", "5", "--session", sid)
        run_mm(self.home, "efficacy", "--source", "mastery", "--text", "ran a meeting", "--theme", "Facilitation", "--session", sid)
        self.sid = sid

    def tearDown(self):
        self.tmp.cleanup()

    def harness(self, op):
        p = subprocess.run([NODE, str(HARNESS), str(self.home), op], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)

    def test_edits_round_trip_through_mm(self):
        out = self.harness("edit")
        self.assertEqual(out["badSetting"], "rejected")
        self.assertEqual(out["badEvent"], "rejected")
        # slugify parity between JavaScript and Python
        self.assertEqual(out["slugs"], [mm.slugify("Größe & Café: über Bildung"), mm.slugify("Ask two neighbours for feedback on the agenda", 40)])
        # tricky front matter survives
        f = next(p for p in (self.home / "conversations").rglob("*.md") if "arendt" in p.stem)
        meta, _ = mm.parse_front_matter(f.read_text(encoding="utf-8"))
        self.assertEqual(meta["title"], 'Arendt: "natality", revisited')
        self.assertEqual(meta["summary"], "Now: with a colon")
        self.assertEqual(meta["next_step"], "#1 draft, then ask")
        self.assertEqual(meta["themes"], ["Arendt", "Politics"])
        # ledger and evidence written in a form mm.py accepts
        home = mm.Home(self.home)
        ids = {e["theme_id"] for e in home.ledger()}
        self.assertIn(mm.slugify("Arendt: natality"), ids)
        self.assertNotIn(mm.slugify("Hannah Arendt: natality"), ids)
        self.assertIn("grosse-cafe-uber-bildung", ids)
        # experiment readable by mm.py
        listed = run_mm(self.home, "experiment", "list")
        self.assertIn(out["experiment"], listed)
        self.assertIn("running", listed)
        # settings honoured
        cfg = json.loads((self.home / ".mindmate" / "config.json").read_text(encoding="utf-8"))
        self.assertEqual((cfg["language"], cfg["update_track"], cfg["update_check_days"]), ("de", "park", 3))
        # views are stale after dashboard edits and refresh in the next brief
        self.assertTrue(mm.views_stale(home))
        brief = run_mm(self.home, "brief")
        self.assertIn("Arendt", brief)
        self.assertFalse(mm.views_stale(home))
        self.assertIn("Themen", (self.home / "learning" / "themes.md").read_text(encoding="utf-8"))
        self.assertIn("OK", run_mm(self.home, "verify"))

    def test_windows_line_endings_are_understood(self):
        for f in self.home.rglob("*"):
            if f.is_file() and f.suffix in (".md", ".jsonl", ".json"):
                f.write_bytes(f.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        out = self.harness("edit")
        self.assertEqual(out["sessions"], 2)
        f = next(p for p in (self.home / "conversations").rglob("*.md") if "arendt" in p.stem)
        meta, _ = mm.parse_front_matter(f.read_text(encoding="utf-8"))
        self.assertEqual(meta["title"], 'Arendt: "natality", revisited')

    def test_mm_writes_unix_line_endings(self):
        for f in self.home.rglob("*"):
            if f.is_file() and f.suffix in (".md", ".jsonl", ".json"):
                self.assertNotIn(b"\r\n", f.read_bytes(), f)

    def test_delete_session_and_forget_theme(self):
        out = self.harness("delete")
        self.assertEqual(out["deleted"], self.sid)
        self.assertFalse(list((self.home / "conversations").rglob(f"{self.sid}.md")))
        home = mm.Home(self.home)
        self.assertFalse([e for e in home.ledger() if e.get("session") == self.sid])
        self.assertFalse([e for e in home.evidence() if e.get("theme_id") == "facilitation"])
        self.assertIn("OK", run_mm(self.home, "verify"))

    def test_forget_source_removes_note_and_copy(self):
        cv = Path(self.tmp.name) / "cv.pdf"
        cv.write_bytes(b"%PDF sample")
        run_mm(self.home, "source", "add", "--kind", "cv", "--title", "CV 2026", "--copy", str(cv), stdin="# CV 2026\n\nnotes\n")
        self.assertEqual(len(list((self.home / "sources").iterdir())), 2)
        out = self.harness("delete-source")
        self.assertEqual((out["sourcesBefore"], out["sourcesAfter"]), (1, 0))
        self.assertEqual(list((self.home / "sources").iterdir()), [])

    def test_update_order_matches_python(self):
        order = self.harness("updates-order")["order"]
        self.assertEqual(order["seed1"], ["v0.3.0-seed", "v0.2.0", "v0.2.0-seed.4", "v0.2.0-seed.3"])
        self.assertEqual(order["seed3"], ["v0.3.0-seed", "v0.2.0", "v0.2.0-seed.4"])
        self.assertEqual(order["park"], ["v0.3.0-seed"])

    def test_conflicting_write_is_refused(self):
        self.assertEqual(self.harness("conflict")["conflict"], "detected")


if __name__ == "__main__":
    unittest.main()
