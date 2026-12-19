#!/usr/bin/env python3
"""Validate channel/feed.json strictly: everything the Mind-Mate would silently drop is an error here."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skill" / "mind-mate" / "scripts"))
import mm  # noqa: E402


def validate(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    clean, problems = mm.validate_feed(data)
    if clean is None:
        return problems
    if len(clean["releases"]) != len(data.get("releases", [])) or len(clean["messages"]) != len(data.get("messages", [])):
        problems.append("some entries would be dropped by Mind-Mates (see above)")
    ids = [m["id"] for m in clean["messages"]]
    if len(ids) != len(set(ids)):
        problems.append("message ids must be unique")
    for m, raw in zip(clean["messages"], data.get("messages", [])):
        if m["title"] != raw.get("title") or m["body"] != raw.get("body"):
            problems.append(f"message {m['id']}: text too long or contains control characters")
    for r, raw in zip(clean["releases"], data.get("releases", [])):
        if r["title"] != raw.get("title") or r["notes"] != (raw.get("notes") or [])[:8] or len(raw.get("notes") or []) > 8:
            problems.append(f"release {r['tag']}: title over 100 or notes over 300 characters (or more than 8 notes)")
    tags = [r["tag"] for r in clean["releases"]]
    if len(tags) != len(set(tags)):
        problems.append("release tags must be unique")
    for r in clean["releases"]:
        if r["assets"] and "mind-mate.zip" not in r["assets"]:
            problems.append(f"release {r['tag']}: lists assets but not mind-mate.zip")
    return problems


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else ROOT / "channel" / "feed.json"
    problems = validate(target)
    for p in problems:
        print(f"FAIL: {p}")
    print("Channel feed is valid." if not problems else f"{len(problems)} problem(s).")
    sys.exit(1 if problems else 0)
