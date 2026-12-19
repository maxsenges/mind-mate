"""The update channel: downloads only, verifies everything, and leaves every decision to the host.

No real network access: channel.http_get is replaced by a fake that serves files from memory.
"""
import argparse
import hashlib
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import unittest
import urllib.error
import zipfile
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skill" / "mind-mate" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import channel  # noqa: E402
import mm  # noqa: E402

BASE = "https://github.com/maxsenges/mind-mate/releases/download/v9.0.0-seed/"


def make_skill_zip(version_text="NEW"):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("mind-mate/SKILL.md", "---\nname: mind-mate\ndescription: x\n---\n" + version_text)
        z.writestr("mind-mate/scripts/mm.py", "# new engine\n")
        z.writestr("mind-mate/RELEASE", "v9.0.0-seed\n")
    return buf.getvalue()


def feed(sha, extra_messages=()):
    return {
        "schema": 1, "updated": "2026-12-19",
        "releases": [
            {"version": "9.0.0", "tag": "v9.0.0-seed", "track": "seed", "date": "2026-12-19", "title": "Big one",
             "url": "https://github.com/maxsenges/mind-mate/releases/tag/v9.0.0-seed", "notes": ["n1"],
             "assets": {"mind-mate.zip": {"url": BASE + "mind-mate.zip", "sha256": sha}}, "migration": "none"},
            {"version": "8.0.0", "tag": "v8.0.0", "track": "park", "date": "2026-12-01", "title": "Stable",
             "url": "https://github.com/maxsenges/mind-mate/releases/tag/v8.0.0", "assets": {}},
            {"version": "1.0", "tag": "bad", "track": "seed", "date": "x", "url": "http://evil.example"},
        ],
        "messages": [
            {"id": "hello", "date": "2026-12-19", "lang": "all", "title": "Hi", "body": "Welcome", "link": "https://github.com/maxsenges/mind-mate/discussions/24"},
            {"id": "phish", "date": "2026-12-19", "title": "Click", "body": "x", "link": "https://evil.example/login"},
            *extra_messages,
        ],
    }


class ChannelTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name) / "MindMate"
        with redirect_stdout(io.StringIO()):
            mm.main(["init", "--root", str(self.root), "--host-name", "T"])
        self.zip_bytes = make_skill_zip()
        self.sha = hashlib.sha256(self.zip_bytes).hexdigest()
        self.served = {mm.DEFAULT_FEED_URL: json.dumps(feed(self.sha)).encode(), BASE + "mind-mate.zip": self.zip_bytes}
        self.requested = []
        self._real_get = channel.http_get

        def fake_get(url, limit):
            if not mm._url_ok(url, mm.CHANNEL_HOSTS):
                raise ValueError("not allowed")
            self.requested.append(url)
            if url not in self.served:
                raise urllib.error.HTTPError(url, 404, "nf", {}, None)
            return self.served[url]
        channel.http_get = fake_get

    def tearDown(self):
        channel.http_get = self._real_get
        self.tmp.cleanup()

    def run_cmd(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            channel.main(["--root", str(self.root), *args])
        return buf.getvalue()

    def updates(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            mm.main(["--root", str(self.root), "updates", *args])
        return buf.getvalue()

    def test_real_http_get_refuses_foreign_hosts(self):
        with self.assertRaises(ValueError):
            self._real_get("https://evil.example/feed.json", 100)
        with self.assertRaises(ValueError):
            self._real_get("http://raw.githubusercontent.com/x", 100)  # plain http refused too

    def test_redirects_to_foreign_hosts_are_refused(self):
        handler = channel._StayOnAllowedHosts()
        with self.assertRaises(urllib.error.URLError):
            handler.redirect_request(None, None, 302, "", {}, "https://evil.example/x")

    def test_check_stores_clean_feed_and_respects_due(self):
        out = self.run_cmd("check")
        self.assertIn("UPDATE v9.0.0-seed", out)
        self.assertIn("MESSAGE hello", out)
        cache = json.loads((self.root / ".mindmate/channel/feed.json").read_text())
        self.assertEqual([r["tag"] for r in cache["feed"]["releases"]], ["v9.0.0-seed", "v8.0.0"])  # malformed dropped
        self.assertEqual([m["id"] for m in cache["feed"]["messages"]], ["hello"])  # off-limits link dropped
        self.assertEqual(len(self.requested), 1)
        self.run_cmd("check")  # not due again today
        self.assertEqual(len(self.requested), 1)
        self.run_cmd("check", "--force")
        self.assertEqual(len(self.requested), 2)

    def test_channel_off_or_ask_fetches_nothing(self):
        for mode in ("off", "ask"):
            mm.main(["--root", str(self.root), "config", "--set", f"updates_channel={mode}"])
            self.run_cmd("check", "--force")
        self.assertEqual(self.requested, [])

    def test_missing_feed_is_reported_quietly(self):
        self.served.pop(mm.DEFAULT_FEED_URL)
        self.assertIn("not published a feed yet", self.run_cmd("check"))

    def test_host_decisions(self):
        self.run_cmd("check")
        self.updates("skip", "v9.0.0-seed")
        status = self.updates()
        self.assertNotIn("v9.0.0-seed", status)
        self.assertIn("v8.0.0", status)
        self.updates("unskip", "v9.0.0-seed")
        self.updates("later", "v9.0.0-seed", "--days", "7")
        brief = io.StringIO()
        with redirect_stdout(brief):
            mm.main(["--root", str(self.root), "brief"])
        self.assertNotIn("v9.0.0-seed", brief.getvalue())  # postponed: not offered in the brief
        self.assertIn("postponed", self.updates())
        self.updates("seen", "all")
        self.assertIn("no new messages", self.updates())

    def test_seeds_of_the_same_version_are_ordered(self):
        def rel(tag, track):
            v = tag[1:].split("-")[0]
            return {"version": v, "tag": tag, "track": track, "date": "2026-12-19", "title": tag,
                    "url": f"https://github.com/maxsenges/mind-mate/releases/tag/{tag}", "assets": {}}
        data = {"schema": 1, "releases": [rel("v0.2.0-seed", "seed"), rel("v0.2.0-seed.3", "seed"), rel("v0.2.0-seed.4", "seed"),
                                          rel("v0.2.0", "park"), rel("v0.3.0-seed", "seed")], "messages": []}
        f = Path(self.tmp.name) / "feed.json"
        f.write_text(json.dumps(data))
        self.run_cmd("ingest", "--file", str(f))
        real = mm.installed_release
        try:
            for installed, expected in [
                ("v0.2.0-seed", ["v0.3.0-seed", "v0.2.0", "v0.2.0-seed.4", "v0.2.0-seed.3"]),
                ("v0.2.0-seed.3", ["v0.3.0-seed", "v0.2.0", "v0.2.0-seed.4"]),
                ("v0.2.0", ["v0.3.0-seed"]),
            ]:
                m = mm.TAG_RE.match(installed)
                mm.installed_release = lambda m=m, t=installed: {"version": m.group(1), "tag": t, "track": "seed" if m.group(2) else "park"}
                self.assertEqual([r["tag"] for r in mm.available_updates(mm.Home(self.root))], expected, installed)
            mm.installed_release = lambda: {"version": "0.2.0", "tag": "v0.2.0-dev", "track": "dev"}
            self.assertEqual([r["tag"] for r in mm.available_updates(mm.Home(self.root))], ["v0.3.0-seed"])
        finally:
            mm.installed_release = real

    def test_park_track_hides_seeds(self):
        mm.main(["--root", str(self.root), "config", "--set", "update_track=park"])
        self.run_cmd("check")
        tags = [r["tag"] for r in mm.available_updates(mm.Home(self.root))]
        self.assertEqual(tags, ["v8.0.0"])

    def test_download_verifies_checksum(self):
        self.run_cmd("check")
        out = self.run_cmd("download", "v9.0.0-seed")
        saved = self.root / "updates" / "mind-mate-v9.0.0-seed.zip"
        self.assertTrue(saved.exists())
        self.assertIn("SHA-256 matches", out)
        saved.unlink()
        self.served[BASE + "mind-mate.zip"] = make_skill_zip("TAMPERED")
        with self.assertRaises(SystemExit):
            self.run_cmd("download", "v9.0.0-seed")
        self.assertFalse(saved.exists())

    def test_install_needs_yes_and_makes_a_backup(self):
        self.run_cmd("check")
        skill = Path(self.tmp.name) / "skills" / "mind-mate"
        shutil.copytree(ROOT / "skill" / "mind-mate", skill, ignore=shutil.ignore_patterns("evals", "__pycache__"))
        dry = self.run_cmd("install", "v9.0.0-seed", "--skill-dir", str(skill))
        self.assertIn("Dry run", dry)
        self.assertNotIn("NEW", (skill / "SKILL.md").read_text())
        self.run_cmd("install", "v9.0.0-seed", "--skill-dir", str(skill), "--yes")
        self.assertTrue((skill / "SKILL.md").read_text().endswith("NEW"))
        self.assertEqual((skill / "RELEASE").read_text().strip(), "v9.0.0-seed")
        self.assertTrue(list((self.root / "updates").glob("skill-backup-*.zip")))

    def test_ingest_for_runtimes_without_script_network(self):
        f = Path(self.tmp.name) / "feed.json"
        f.write_text(json.dumps(feed(self.sha)))
        self.assertIn("UPDATE v9.0.0-seed", self.run_cmd("ingest", "--file", str(f)))
        self.assertEqual(self.requested, [])

    def test_v01_folder_migrates_to_ask(self):
        cfg_path = self.root / ".mindmate" / "config.json"
        cfg = json.loads(cfg_path.read_text())
        for k in mm.CHANNEL_DEFAULTS:
            cfg.pop(k, None)
        cfg["schema_version"] = "0.1"
        cfg_path.write_text(json.dumps(cfg))
        new = mm.Home(self.root).config()
        self.assertEqual(new["schema_version"], "0.2")
        self.assertEqual(new["updates_channel"], "ask")
        self.run_cmd("check")
        self.assertEqual(self.requested, [])


if __name__ == "__main__":
    unittest.main()
