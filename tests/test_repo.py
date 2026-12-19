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

    def test_loyalty_lint_catches_violations(self):
        bad = ROOT / "tests" / "_tmp_bad.py"
        bad.write_text("import urllib.request\nimport os\nos.system('curl x')\n", encoding="utf-8")
        try:
            problems = loyalty_lint.check_file(bad)
        finally:
            bad.unlink()
        self.assertEqual(len(problems), 2)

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

    def test_no_private_memory_committed(self):
        for cfg in ROOT.rglob(".mindmate/config.json"):
            self.assertIn("evals", cfg.parts, f"a real Mind-Mate folder seems to be in the repo: {cfg}")


if __name__ == "__main__":
    unittest.main()
