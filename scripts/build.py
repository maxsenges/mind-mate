#!/usr/bin/env python3
"""Build the Mind-Mate release artefacts into dist/.

  dist/mind-mate.zip           the skill, ready to upload (Plugins > Add > Upload plugin)
  dist/MindMate_Package.zip    what hosts receive: a "Mind-Mate" folder with the skill zip
                               and the install guide (Markdown, plus PDF if reportlab is installed)

Steps: validate the skill, run the loyalty lint, check versions agree, package.
Usage: python3 scripts/build.py [--no-pdf]
"""
import argparse
import hashlib
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import loyalty_lint  # noqa: E402
import validate_skill  # noqa: E402

SKILL = ROOT / "skill" / "mind-mate"
DIST = ROOT / "dist"
GUIDE_NAME = "How to Install Your Mind-Mate"
EXCLUDE_DIRS = {"__pycache__", "node_modules"}
EXCLUDE_FILES = {".DS_Store"}


def version():
    v = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    engine = re.search(r'ENGINE_VERSION = "([^"]+)"', (SKILL / "scripts" / "mm.py").read_text(encoding="utf-8"))
    if not engine or engine.group(1) != v:
        sys.exit(f"VERSION ({v}) and mm.py ENGINE_VERSION ({engine and engine.group(1)}) disagree")
    return v


def package_skill(out, tag=None):
    count = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        if tag:  # lets an installed Mind-Mate know exactly which release it is
            z.writestr("mind-mate/RELEASE", tag + "\n")
            count += 1
        for f in sorted(SKILL.rglob("*")):
            rel = f.relative_to(SKILL)
            if not f.is_file() or EXCLUDE_DIRS & set(rel.parts) or f.name in EXCLUDE_FILES or f.suffix == ".pyc":
                continue
            if rel.parts[0] == "evals":  # tests stay in the repository
                continue
            z.write(f, Path("mind-mate") / rel)
            count += 1
    return count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-pdf", action="store_true")
    ap.add_argument("--tag", help="release tag to stamp into the skill (set by the release workflow)")
    a = ap.parse_args()

    v = version()
    problems = validate_skill.validate(SKILL)
    if problems:
        sys.exit("skill invalid:\n  " + "\n  ".join(problems))
    _, violations = loyalty_lint.run(ROOT / "skill")
    if violations:
        sys.exit("loyalty lint failed:\n  " + "\n  ".join(violations))

    DIST.mkdir(exist_ok=True)
    skill_zip = DIST / "mind-mate.zip"
    if a.tag and a.tag.lstrip("v").split("-")[0] != v:
        sys.exit(f"tag {a.tag} does not match VERSION {v}")
    n = package_skill(skill_zip, a.tag)
    print(f"skill: {skill_zip.relative_to(ROOT)} ({n} files)")

    guide_md = (ROOT / "docs" / "INSTALL.md").read_text(encoding="utf-8").replace("{{VERSION}}", v)
    if "{{OWNER}}" in guide_md:  # repository not created yet (before scripts/bootstrap_github.sh)
        print("note: GitHub owner not set yet; the install guide points to the NEXT chat instead")
        guide_md = guide_md.replace("contribute at https://github.com/{{OWNER}}/{{REPO}}",
                                    "contribute via the NEXT community chat, https://next-society.zulipchat.com")
    guide_md_path = DIST / f"{GUIDE_NAME}.md"
    guide_md_path.write_text(guide_md, encoding="utf-8")
    guide_pdf = None
    if not a.no_pdf:
        try:
            import md2pdf
            guide_pdf = DIST / f"{GUIDE_NAME}.pdf"
            md2pdf.render(guide_md_path, guide_pdf, f"Mind-Mate {v} · install guide · peer-produced by the NEXT community")
            print(f"guide: {guide_pdf.relative_to(ROOT)}")
        except ImportError:
            print("note: reportlab not installed, skipping the PDF guide (pip install reportlab)")

    package = DIST / "MindMate_Package.zip"
    with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(skill_zip, "Mind-Mate/mind-mate.zip")
        z.write(guide_md_path, f"Mind-Mate/{GUIDE_NAME}.md")
        if guide_pdf:
            z.write(guide_pdf, f"Mind-Mate/{GUIDE_NAME}.pdf")
    print(f"package: {package.relative_to(ROOT)} (version {v})")
    sums = DIST / "SHA256SUMS.txt"
    files = [skill_zip, package] + ([guide_pdf] if guide_pdf else [])
    sums.write_text("".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}\n" for f in files), encoding="utf-8")
    print(f"checksums: {sums.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
