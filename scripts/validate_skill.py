#!/usr/bin/env python3
"""Validate the Mind-Mate skill folder before packaging (standard library only).

Checks the rules claude.ai and the Skills API apply on upload (frontmatter keys,
name, description length, exactly one SKILL.md) plus project rules: SKILL.md stays
under 500 lines and every file it points to exists.
"""
import re
import sys
from pathlib import Path

ALLOWED = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.startswith((" ", "\t")):
            continue
        key, _, value = line.partition(":")
        out[key.strip()] = value.strip()
    return out


def validate(skill_dir):
    skill_dir = Path(skill_dir)
    errors = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return ["SKILL.md not found"]
    text = skill_md.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if fm is None:
        return ["SKILL.md has no YAML frontmatter"]
    extra = set(fm) - ALLOWED
    if extra:
        errors.append(f"unexpected frontmatter keys: {sorted(extra)}")
    name = fm.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"name {name!r} must be kebab-case, max 64 characters")
    if name != skill_dir.name:
        errors.append(f"name {name!r} should match the folder name {skill_dir.name!r}")
    desc = fm.get("description", "")
    if not desc:
        errors.append("description is missing")
    if len(desc) > 1024:
        errors.append(f"description is {len(desc)} characters (max 1024)")
    if "<" in desc or ">" in desc:
        errors.append("description must not contain angle brackets")
    if len(fm.get("compatibility", "")) > 500:
        errors.append("compatibility is longer than 500 characters")
    packaged = [p for p in skill_dir.rglob("SKILL.md")
                if "__pycache__" not in p.parts and p.relative_to(skill_dir).parts[0] != "evals"]
    if len(packaged) != 1:
        errors.append(f"found {len(packaged)} SKILL.md files; exactly one is allowed outside evals/")
    lines = text.count("\n") + 1
    if lines > 500:
        errors.append(f"SKILL.md has {lines} lines; keep it under 500 and move detail to references/")
    for ref in sorted(set(re.findall(r"`((?:references|scripts|assets)/[^`\s]+)`", text))):
        if not (skill_dir / ref).exists():
            errors.append(f"SKILL.md points to {ref}, which does not exist")
    for ref_file in (skill_dir / "references").glob("*.md"):
        body = ref_file.read_text(encoding="utf-8")
        for ref in set(re.findall(r"`((?:references|assets)/[^`\s]+)`", body)):
            if not (skill_dir / ref).exists():
                errors.append(f"{ref_file.name} points to {ref}, which does not exist")
    return errors


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "skill/mind-mate"
    problems = validate(target)
    for p in problems:
        print(f"FAIL: {p}")
    print("Skill is valid." if not problems else f"{len(problems)} problem(s).")
    sys.exit(1 if problems else 0)
