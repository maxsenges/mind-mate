#!/usr/bin/env python3
"""Fill in the GitHub owner, repository name and stewards across the repository.

Usage: python3 scripts/set_placeholders.py --owner next-society --repo mind-mate --stewards alice bob
Idempotent: placeholders that are already replaced are left alone.
"""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {".git", "dist", "__pycache__"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--owner", required=True)
    ap.add_argument("--repo", default="mind-mate")
    ap.add_argument("--stewards", nargs="*", default=[])
    a = ap.parse_args()
    stewards = [s.lstrip("@") for s in a.stewards if s.strip()]
    s1 = f"@{stewards[0]}" if stewards else f"@{a.owner}"
    s2 = f"@{stewards[1]}" if len(stewards) > 1 else ""
    changed = []
    for f in ROOT.rglob("*"):
        if f.is_dir() or SKIP & set(f.parts) or f.suffix not in {".md", ".yml", ".yaml", ".txt", ""}:
            continue
        if f.name not in ("CODEOWNERS",) and f.suffix == "":
            continue
        text = f.read_text(encoding="utf-8")
        new = (text.replace("{{OWNER}}", a.owner).replace("{{REPO}}", a.repo)
                   .replace("@STEWARD_ONE", s1).replace(" @STEWARD_TWO", f" {s2}" if s2 else "")
                   .replace("@STEWARD_TWO", s2))
        if new != text:
            f.write_text(new, encoding="utf-8")
            changed.append(str(f.relative_to(ROOT)))
    print("updated:", ", ".join(changed) if changed else "nothing (already set)")
    if not s2:
        print("note: only one steward set. The rule of two asks for a second one; re-run with two handles later.")


if __name__ == "__main__":
    main()
