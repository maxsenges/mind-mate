"""End-to-end tests for the Mind-Mate memory engine (mm.py).

Every test works in a fresh temporary folder and calls mm.py the way the Mind-Mate
does: as a subprocess with --root. Standard library only: python -m unittest.
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MM = ROOT / "skill" / "mind-mate" / "scripts" / "mm.py"
EXAMPLE = ROOT / "skill" / "mind-mate" / "assets" / "templates" / "session-events.example.json"


def run(*args, root=None, stdin=None, check=True):
    cmd = [sys.executable, str(MM)]
    if root is not None:
        cmd += ["--root", str(root)]
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    proc = subprocess.run(cmd + list(args), input=stdin, capture_output=True, text=True,
                          encoding="utf-8", env=env)
    if check and proc.returncode != 0:
        raise AssertionError(f"mm.py {' '.join(args)} failed ({proc.returncode}):\n{proc.stdout}\n{proc.stderr}")
    return proc


class EngineTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / "MindMate"
        run("init", "--root", str(self.home), "--host-name", "Ada", "--lang", "en")

    def tearDown(self):
        self.tmp.cleanup()

    def save(self, title="First meeting", body="**Host:** I want to understand Arendt.\n"):
        out = run("save-session", "--title", title, "--summary", "s", "--next-step", "read ch. 5",
                  "--themes", "Arendt", root=self.home, stdin=body).stdout
        return out.split("\t")[0].strip()

    def record_example(self, sid):
        data = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        data["session"] = sid
        f = Path(self.tmp.name) / "events.json"
        f.write_text(json.dumps(data), encoding="utf-8")
        run("record", "--file", str(f), root=self.home)

    # --- structure -------------------------------------------------------------
    def test_init_creates_structure_and_is_idempotent(self):
        for d in ["conversations", "learning", "experiments", "efficacy", "commons/outbox", "index", ".mindmate"]:
            self.assertTrue((self.home / d).is_dir(), d)
        for f in ["README.md", "host.md", "compass.md", "commons/next.md", "learning/ledger.jsonl"]:
            self.assertTrue((self.home / f).exists(), f)
        (self.home / "host.md").write_text("# Host\nmine\n", encoding="utf-8")
        run("init", "--root", str(self.home))
        self.assertEqual((self.home / "host.md").read_text(encoding="utf-8"), "# Host\nmine\n")
        cfg = json.loads((self.home / ".mindmate" / "config.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["next_invitations"], "gentle")
        self.assertEqual(cfg["transcripts"], "full")

    def test_init_requires_explicit_root(self):
        proc = run("init", check=False)
        self.assertNotEqual(proc.returncode, 0)

    def test_root_found_from_inside_folder(self):
        proc = subprocess.run([sys.executable, str(MM), "where"], capture_output=True, text=True,
                              cwd=self.home / "learning")
        self.assertEqual(Path(proc.stdout.strip()).resolve(), self.home.resolve())

    # --- sessions ----------------------------------------------------------------
    def test_save_session_and_append_checkpoint(self):
        sid = self.save()
        path = next((self.home / "conversations").rglob(f"{sid}.md"))
        text = path.read_text(encoding="utf-8")
        self.assertIn("next_step: read ch. 5", text)
        self.assertIn("I want to understand Arendt", text)
        run("save-session", "--append", sid, "--next-step", "write one paragraph", root=self.home,
            stdin="**Mind-Mate (Midwife):** What would you begin?\n")
        text = path.read_text(encoding="utf-8")
        self.assertIn("checkpoint", text)
        self.assertIn("next_step: write one paragraph", text)

    def test_same_title_same_minute_does_not_overwrite(self):
        a = self.save(title="Twice")
        b = self.save(title="Twice")
        self.assertNotEqual(a, b)

    def test_transcripts_off_stores_no_text(self):
        run("config", "--set", "transcripts=off", root=self.home)
        out = run("save-session", "--title", "x", "--summary", "only a summary", root=self.home, stdin="secret talk").stdout
        self.assertIn("not stored", out)
        text = next((self.home / "conversations").rglob("*.md")).read_text(encoding="utf-8")
        self.assertNotIn("secret talk", text)
        self.assertIn("only a summary", text)

    def test_autosave_checkpoints_provisional_insights_and_confirm(self):
        ev = json.dumps({"learning": [{"theme": "Arendt", "dimension": "head", "depth": 2, "intensity": 3, "agency": 4, "evidence": "own words"}]})
        out = run("save-session", "--append", "current", "--title", "Arendt again", "--status", "open", "--turns", "4",
                  "--events", ev, root=self.home, stdin="**Host:** one\n\n**Mind-Mate (Midwife):** two\n").stdout
        sid = out.split("\t")[0]
        self.assertIn("1 learning", out)
        run("save-session", "--append", "current", "--status", "open", "--turns", "8", root=self.home,
            stdin="**Host:** three\n\n**Mind-Mate (Midwife):** four\n")
        files = list((self.home / "conversations").rglob("*.md"))
        self.assertEqual(len(files), 1)  # appended to the open session, not a new file
        text = files[0].read_text(encoding="utf-8")
        self.assertIn("saved_turns: 8", text)
        self.assertTrue(text.index("one") < text.index("three"))
        # silent close at goodbye: provisional summary and next step
        run("save-session", "--append", "current", "--status", "autosaved", "--summary", "Arendt in own words (provisional)",
            "--next-step", "write one paragraph", root=self.home, stdin="**Host:** bye\n")
        ledger = (self.home / "learning" / "ledger.jsonl").read_text(encoding="utf-8")
        self.assertIn('"confirmed_by_host": false', ledger)
        brief = run("brief", root=self.home).stdout
        self.assertIn("NOT CLOSED", brief)
        self.assertIn("provisional: Arendt", brief)
        self.assertIn("(?)", (self.home / "learning" / "depth.md").read_text(encoding="utf-8"))
        self.assertIn("Provisional", run("confirm", "--session", sid, root=self.home).stdout)
        run("confirm", "--session", sid, "--yes", root=self.home)
        self.assertNotIn('"confirmed_by_host": false', (self.home / "learning" / "ledger.jsonl").read_text(encoding="utf-8"))
        self.assertIn("status: closed", files[0].read_text(encoding="utf-8"))
        self.assertNotIn("NOT CLOSED", run("brief", root=self.home).stdout)

    def test_stale_open_session_is_marked_autosaved_and_not_continued(self):
        run("save-session", "--append", "current", "--title", "Yesterday", "--status", "open", "--turns", "2",
            root=self.home, stdin="**Host:** hi\n")
        f = next((self.home / "conversations").rglob("*.md"))
        old = f.stat().st_mtime - 3600
        os.utime(f, (old, old))
        self.assertIn("NOT CLOSED", run("brief", root=self.home).stdout)
        run("save-session", "--append", "current", "--title", "Today", "--status", "open", root=self.home, stdin="**Host:** new\n")
        self.assertEqual(len(list((self.home / "conversations").rglob("*.md"))), 2)

    def test_claude_code_hook_saves_full_transcript_for_free(self):
        log = Path(self.tmp.name) / "cc.jsonl"
        lines = [
            {"type": "user", "timestamp": "2026-12-19T14:00:00.000Z", "message": {"role": "user", "content": "Hi Mind-Mate, I want to understand Arendt."}},
            {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "text", "text": "What is your take so far?"},
                                                                             {"type": "tool_use", "name": "Bash", "input": {"command": "mm.py brief"}}]}},
            {"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "content": "# Mind-Mate brief ..."}]}},
            {"type": "user", "isMeta": True, "message": {"role": "user", "content": "<command-name>/clear</command-name>"}},
            {"type": "user", "isSidechain": True, "message": {"role": "user", "content": "subagent chatter"}},
            {"type": "user", "message": {"role": "user", "content": "<system-reminder>internal</system-reminder>Natality is beginning."}},
            {"type": "assistant", "message": {"role": "assistant", "content": [{"type": "thinking", "thinking": "hidden"}, {"type": "text", "text": "Yes. Say more."}]}},
        ]
        log.write_text("\n".join(json.dumps(x) for x in lines) + "\nnot json\n", encoding="utf-8")
        hook = json.dumps({"session_id": "abc12345-xyz", "transcript_path": str(log), "cwd": str(self.home / "learning"), "hook_event_name": "Stop"})
        self.assertEqual(run("autosave-hook", stdin=hook).returncode, 0)
        files = list((self.home / "conversations").rglob("*claude-code-abc12345.md"))
        self.assertEqual(len(files), 1)
        text = files[0].read_text(encoding="utf-8")
        for want in ("**Host:** Hi Mind-Mate", "**Mind-Mate:** What is your take so far?", "**Host:** Natality is beginning.", "Yes. Say more."):
            self.assertIn(want, text)
        for unwanted in ("tool_result", "mm.py brief", "subagent", "internal", "hidden", "/clear"):
            self.assertNotIn(unwanted, text)
        # the Mind-Mate adds insights to the same session; the next hook run keeps them and does not duplicate
        run("save-session", "--append", "current", "--summary", "Arendt start", "--status", "open", root=self.home)
        run("autosave-hook", stdin=hook.replace('"Stop"', '"SessionEnd"'))
        files = list((self.home / "conversations").rglob("*.md"))
        self.assertEqual(len(files), 1)
        text = files[0].read_text(encoding="utf-8")
        self.assertIn("summary: Arendt start", text)
        self.assertIn("status: autosaved", text)
        self.assertEqual(text.count("Hi Mind-Mate"), 1)
        cfg = json.loads((self.home / ".mindmate" / "config.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["transcript_capture"], "hook")

    def test_claude_code_hook_never_fails(self):
        self.assertEqual(run("autosave-hook", stdin="not json").returncode, 0)
        self.assertEqual(run("autosave-hook", stdin=json.dumps({"cwd": "/nonexistent", "transcript_path": "/nope"})).returncode, 0)

    def test_claude_code_setup_writes_project_hooks(self):
        self.assertIn("Dry run", run("claude-code-setup", root=self.home).stdout)
        self.assertFalse((self.home / ".claude" / "settings.json").exists())
        run("claude-code-setup", "--yes", root=self.home)
        run("claude-code-setup", "--yes", root=self.home)  # idempotent
        hooks = json.loads((self.home / ".claude" / "settings.json").read_text(encoding="utf-8"))["hooks"]
        for event in ("Stop", "PreCompact", "SessionEnd"):
            self.assertEqual(len(hooks[event]), 1)
            self.assertIn("autosave-hook", hooks[event][0]["hooks"][0]["command"])

    # --- learning model --------------------------------------------------------------
    def test_record_builds_views(self):
        self.record_example(self.save())
        themes = (self.home / "learning" / "themes.md").read_text(encoding="utf-8")
        self.assertIn("Hannah Arendt: natality", themes)
        self.assertIn("2 understand", themes)
        depth = (self.home / "learning" / "depth.md").read_text(encoding="utf-8")
        self.assertIn("Explained natality in own words", depth)
        intensity = (self.home / "learning" / "intensity.md").read_text(encoding="utf-8")
        self.assertIn("polis", intensity)
        evidence = (self.home / "efficacy" / "evidence.md").read_text(encoding="utf-8")
        self.assertIn("four neighbours came", evidence)
        agency = (self.home / "learning" / "agency.md").read_text(encoding="utf-8")
        self.assertIn("effort: 1", agency)

    def test_log_validates_ranges(self):
        bad = run("log", "--theme", "X", "--dimension", "head", "--depth", "7", "--intensity", "3",
                  "--agency", "3", root=self.home, check=False)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("depth", bad.stderr)
        bad = run("log", "--theme", "X", "--dimension", "soul", "--depth", "1", "--intensity", "3",
                  "--agency", "3", root=self.home, check=False)
        self.assertNotEqual(bad.returncode, 0)

    def test_german_views(self):
        run("config", "--set", "language=de", root=self.home)
        run("log", "--theme", "Holzbau", "--dimension", "hand", "--depth", "3", "--intensity", "4",
            "--agency", "5", "--minutes", "90", root=self.home)
        themes = (self.home / "learning" / "themes.md").read_text(encoding="utf-8")
        self.assertIn("Themen", themes)
        self.assertIn("Anwenden", themes)

    # --- experiments -----------------------------------------------------------------
    def test_experiment_lifecycle_and_brief(self):
        out = run("experiment", "new", "--title", "Ask two neighbours", "--hypothesis", "Co-shaping helps",
                  "--do", "Send the draft", "--due", "2000-01-01", root=self.home).stdout
        eid = out.split("\t")[0]
        brief = run("brief", root=self.home).stdout
        self.assertIn("OVERDUE", brief)
        run("experiment", "update", "--id", eid, "--status", "done", "--result", "One reply",
            "--reflection", "Ask earlier next time", root=self.home)
        text = (self.home / "experiments" / f"{eid}.md").read_text(encoding="utf-8")
        self.assertIn("status: done", text)
        self.assertIn("One reply", text)
        self.assertNotIn("OVERDUE", run("brief", root=self.home).stdout)

    def test_brief_first_meeting_and_continuity(self):
        self.assertIn("first meeting", run("brief", root=self.home).stdout)
        self.save()
        brief = run("brief", root=self.home).stdout
        self.assertIn("read ch. 5", brief)

    # --- retrieval -------------------------------------------------------------------
    def test_search_finds_transcripts_accent_insensitive(self):
        self.save(body="**Host:** Das Repair-Café im Kiez braucht eine Agenda.\n")
        hits = json.loads(run("search", "repair", "cafe", "agenda", "--json", root=self.home).stdout)
        self.assertTrue(hits)
        self.assertTrue(hits[0]["path"].replace("\\", "/").startswith("conversations/"))

    def test_index_refreshes_when_files_change(self):
        self.save(body="**Host:** nothing special\n")
        run("index", root=self.home)
        self.save(title="Later", body="**Host:** Quadratic voting fascinates me.\n")
        hits = json.loads(run("search", "quadratic", "--json", root=self.home).stdout)
        self.assertTrue(hits)

    # --- rights ----------------------------------------------------------------------
    def test_forget_is_dry_run_until_yes(self):
        sid = self.save()
        self.record_example(sid)
        ledger = self.home / "learning" / "ledger.jsonl"
        before = ledger.read_text(encoding="utf-8")
        out = run("forget", "--theme", "Hannah Arendt: natality", root=self.home).stdout
        self.assertIn("Nothing deleted", out)
        self.assertEqual(ledger.read_text(encoding="utf-8"), before)
        run("forget", "--theme", "Hannah Arendt: natality", "--yes", root=self.home)
        self.assertNotIn("natality", ledger.read_text(encoding="utf-8"))
        run("forget", "--session", sid, "--yes", root=self.home)
        self.assertFalse(list((self.home / "conversations").rglob(f"{sid}.md")))
        self.assertEqual(ledger.read_text(encoding="utf-8").strip(), "")

    def test_export_contains_everything_but_index(self):
        self.save()
        run("index", root=self.home)
        out = Path(run("export", "--out", str(Path(self.tmp.name) / "e.zip"), root=self.home).stdout.strip())
        names = zipfile.ZipFile(out).namelist()
        self.assertTrue(any(n.endswith("host.md") for n in names))
        self.assertTrue(any("/conversations/" in n for n in names))
        self.assertFalse(any("/index/" in n for n in names))

    def test_verify_and_rebuild(self):
        self.record_example(self.save())
        self.assertIn("OK", run("verify", root=self.home).stdout)
        (self.home / "learning" / "themes.md").unlink()
        run("rebuild", root=self.home)
        self.assertTrue((self.home / "learning" / "themes.md").exists())

    def test_sources_add_list_forget(self):
        cv = Path(self.tmp.name) / "cv.pdf"
        cv.write_bytes(b"%PDF sample")
        out = run("source", "add", "--kind", "cv", "--origin", "uploaded", "--title", "CV 2026", "--copy", str(cv),
                  root=self.home, stdin="# CV 2026\n\n## What I read\n- facilitated tenant meetings\n").stdout
        sid = out.split("\t")[0]
        run("source", "add", "--kind", "website", "--origin", "url", "--title", "Site", "--url", "https://example.org/a",
            "--url", "https://example.org/b", root=self.home, stdin="summary")
        listing = run("source", "list", root=self.home).stdout
        self.assertIn("copy:", listing)
        self.assertIn("notes only", listing)
        site = next((self.home / "sources").glob("*website*.md")).read_text(encoding="utf-8")
        self.assertIn("urls: [https://example.org/a, https://example.org/b]", site)
        hits = json.loads(run("search", "tenant", "meetings", "--json", root=self.home).stdout)
        self.assertTrue(hits and hits[0]["path"].replace("\\", "/").startswith("sources/"))
        self.assertIn("Nothing deleted", run("forget", "--source", sid, root=self.home).stdout)
        run("forget", "--source", sid, "--yes", root=self.home)
        self.assertEqual(sorted(p.name for p in (self.home / "sources").iterdir()), [next((self.home / "sources").glob("*website*.md")).name])
        bad = run("source", "add", "--kind", "diary", "--title", "x", root=self.home, check=False)
        self.assertNotEqual(bad.returncode, 0)

    def test_config_rejects_unknown_settings(self):
        self.assertNotEqual(run("config", "--set", "cloud_sync=on", root=self.home, check=False).returncode, 0)
        run("config", "--set", "next_invitations=off", root=self.home)
        cfg = json.loads((self.home / ".mindmate" / "config.json").read_text(encoding="utf-8"))
        self.assertEqual(cfg["next_invitations"], "off")


if __name__ == "__main__":
    unittest.main()
