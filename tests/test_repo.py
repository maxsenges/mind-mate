"""Repository invariants: the skill is valid, loyal (no network-capable code),
versions agree, and the evals are well-formed."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import loyalty_lint  # noqa: E402
import validate_skill  # noqa: E402

SKILL = ROOT / "skill" / "mind-mate"


class RepoTest(unittest.TestCase):
    def test_skill_is_valid(self):
        self.assertEqual(validate_skill.validate(SKILL), [])

    def test_no_network_capable_code_in_skill(self):
        files, problems = loyalty_lint.run(ROOT / "skill")
        self.assertTrue(files)
        self.assertEqual(problems, [])
        self.assertIn("channel.py", {f.name for f in files})

    def test_loyalty_lint_catches_violations(self):
        bad = ROOT / "tests" / "_tmp_bad.py"
        bad.write_text("import urllib.request\nimport os\nos.system('curl x')\n", encoding="utf-8")
        try:
            problems = loyalty_lint.check_file(bad)
        finally:
            bad.unlink()
        self.assertEqual(len(problems), 2)

    def test_gateway_rules(self):
        tmp = ROOT / "tests" / "_tmp_gateway.py"
        tmp.write_text("import urllib.request\nurllib.request.Request('https://x', data=b'1', method='POST')\n"
                       "urllib.request.urlopen('https://x', b'body')\n", encoding="utf-8")
        try:
            problems = loyalty_lint.check_file(tmp, gateway=True)
        finally:
            tmp.unlink()
        self.assertTrue(any("method" in p for p in problems))
        self.assertTrue(any("body" in p for p in problems))

    def test_only_the_gateway_may_import_the_channel(self):
        tmp = ROOT / "tests" / "_tmp_importer.py"
        tmp.write_text("import channel\n", encoding="utf-8")
        try:
            self.assertTrue(loyalty_lint.check_file(tmp))
        finally:
            tmp.unlink()

    def test_dashboard_must_stay_sealed(self):
        real = (SKILL / "assets" / "dashboard.html").read_text(encoding="utf-8")
        tmp = ROOT / "tests" / "_tmp_dashboard.html"
        try:
            tmp.write_text(real.replace("default-src 'none';", "default-src 'none'; connect-src https:;"), encoding="utf-8")
            self.assertTrue(loyalty_lint.check_dashboard(tmp))
            tmp.write_text(real.replace("// ==CORE END==", "fetch('https://x');\n// ==CORE END=="), encoding="utf-8")
            self.assertTrue(loyalty_lint.check_dashboard(tmp))
        finally:
            tmp.unlink()
        self.assertEqual(loyalty_lint.check_dashboard(SKILL / "assets" / "dashboard.html"), [])

    def test_channel_feed_is_valid_and_validator_is_strict(self):
        import json
        import validate_channel
        self.assertEqual(validate_channel.validate(ROOT / "channel" / "feed.json"), [])
        bad = json.loads((ROOT / "channel" / "feed.json").read_text(encoding="utf-8"))
        long_title = json.loads(json.dumps(bad))
        long_title["releases"] = [{"version": "1.0.0", "tag": "v1.0.0", "track": "park", "date": "2026-12-19", "title": "x" * 101,
                                   "url": "https://github.com/maxsenges/mind-mate/releases/tag/v1.0.0", "assets": {}}]
        tmp = ROOT / "tests" / "_tmp_feed_title.json"
        tmp.write_text(json.dumps(long_title), encoding="utf-8")
        try:
            self.assertTrue(validate_channel.validate(tmp))
        finally:
            tmp.unlink()
        bad["messages"].append({"id": "phish", "date": "2026-12-19", "title": "x", "body": "y", "link": "https://evil.example"})
        tmp = ROOT / "tests" / "_tmp_feed.json"
        tmp.write_text(json.dumps(bad), encoding="utf-8")
        try:
            self.assertTrue(validate_channel.validate(tmp))
        finally:
            tmp.unlink()

    def test_versions_agree(self):
        v = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        engine = re.search(r'ENGINE_VERSION = "([^"]+)"', (SKILL / "scripts" / "mm.py").read_text(encoding="utf-8"))
        self.assertEqual(engine.group(1), v)
        self.assertIn(f"## [{v}]", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_loyalty_charter_is_referenced_from_root(self):
        self.assertIn("skill/mind-mate/references/loyalty.md", (ROOT / "LOYALTY.md").read_text(encoding="utf-8"))

    def test_evals_are_well_formed(self):
        cases = [d for d in (SKILL / "evals").iterdir() if d.is_dir()]
        self.assertGreaterEqual(len(cases), 5)
        for case in cases:
            self.assertRegex(case.name, r"^[a-z][a-z0-9-]*$")
            prompt = (case / "prompt.md").read_text(encoding="utf-8")
            self.assertTrue(prompt.startswith("---\n"), case.name)
            yaml_text = (case / "case.yaml").read_text(encoding="utf-8")
            self.assertIn('schema_version: "1.1"', yaml_text)
            self.assertIn(f"name: {case.name}", yaml_text)
            graders = list((case / "graders").glob("*.md"))
            self.assertTrue(graders, case.name)
            for g in graders:
                self.assertTrue(g.read_text(encoding="utf-8").startswith("---\ntype: llm"), g)
            if "scaffold_script" in yaml_text:
                self.assertTrue((case / "place-files.sh").exists(), case.name)
                self.assertTrue((case / "files").is_dir(), case.name)

    def test_dashboard_version_matches(self):
        text = (SKILL / "assets" / "dashboard.html").read_text(encoding="utf-8")
        v = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertIn(f'<meta name="mindmate-dashboard" content="{v}">', text)

    def test_no_private_memory_committed(self):
        for cfg in ROOT.rglob(".mindmate/config.json"):
            self.assertIn("evals", cfg.parts, f"a real Mind-Mate folder seems to be in the repo: {cfg}")


if __name__ == "__main__":
    unittest.main()
