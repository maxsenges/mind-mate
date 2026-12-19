#!/usr/bin/env python3
"""Maintain channel/feed.json (stewards only; then open a pull request).

  release TAG --title T --note N [--note N ...] [--migration none|automatic|ask]
      adds a release entry; checksums come from the published release's SHA256SUMS.txt
  message --id ID --title T --body B [--link URL] [--expires YYYY-MM-DD] [--lang all|en|de]
  prune   drop expired messages, keep the ten newest releases

This is a maintainer tool, not part of the skill: it may use the network (to read the release).
"""
import argparse
import datetime as dt
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = ROOT / "channel" / "feed.json"
sys.path.insert(0, str(ROOT / "scripts"))
import validate_channel  # noqa: E402


def repo():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    m = re.search(r"github\.com/([\w.-]+/[\w.-]+)/actions", text)
    if not m or "{{" in m.group(1):
        sys.exit("cannot find the repository in README.md (run scripts/set_placeholders.py first)")
    return m.group(1)


def load():
    return json.loads(FEED.read_text(encoding="utf-8"))


def warn_if_not_main():
    import subprocess
    try:
        branch = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        return
    if branch and branch != "main":
        print(f"note: you are on '{branch}'. Mind-Mates read the feed from main: publish this change to main.")


def save(data):
    data["updated"] = dt.date.today().isoformat()
    FEED.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    warn_if_not_main()
    problems = validate_channel.validate(FEED)
    if problems:
        sys.exit("feed written but INVALID:\n  " + "\n  ".join(problems))
    print(f"updated {FEED.relative_to(ROOT)}; review it, then open a pull request")


def cmd_release(a):
    r = repo()
    base = f"https://github.com/{r}/releases/download/{a.tag}/"
    sums = urllib.request.urlopen(base + "SHA256SUMS.txt", timeout=20).read().decode()
    checksums = {name.strip(): sha for sha, name in (line.split(None, 1) for line in sums.splitlines() if line.strip())}
    m = re.match(r"^v(\d+\.\d+\.\d+)(-.+)?$", a.tag)
    if not m:
        sys.exit("tag must look like v1.2.3 or v1.2.3-seed")
    entry = {
        "version": m.group(1), "tag": a.tag, "track": "seed" if m.group(2) else "park",
        "date": dt.date.today().isoformat(), "title": a.title, "notes": a.note or [],
        "url": f"https://github.com/{r}/releases/tag/{a.tag}",
        "assets": {name: {"url": base + name, "sha256": sha} for name, sha in checksums.items()
                   if name in ("mind-mate.zip", "MindMate_Package.zip")},
        "schema_version": a.schema, "migration": a.migration,
    }
    data = load()
    data["releases"] = [entry] + [x for x in data["releases"] if x["tag"] != a.tag]
    save(data)


def cmd_message(a):
    data = load()
    msg = {"id": a.id, "date": dt.date.today().isoformat(), "expires": a.expires or "", "lang": a.lang,
           "title": a.title, "body": a.body, "link": a.link or ""}
    data["messages"] = [msg] + [x for x in data["messages"] if x["id"] != a.id]
    save(data)


def cmd_prune(a):
    data = load()
    today = dt.date.today().isoformat()
    data["messages"] = [m for m in data["messages"] if not m.get("expires") or m["expires"] >= today][:20]
    data["releases"] = data["releases"][:10]
    save(data)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("release")
    s.add_argument("tag")
    s.add_argument("--title", required=True)
    s.add_argument("--note", action="append")
    s.add_argument("--schema", default="0.2")
    s.add_argument("--migration", default="automatic", choices=["none", "automatic", "ask"])
    s.set_defaults(fn=cmd_release)
    s = sub.add_parser("message")
    s.add_argument("--id", required=True)
    s.add_argument("--title", required=True)
    s.add_argument("--body", required=True)
    s.add_argument("--link")
    s.add_argument("--expires")
    s.add_argument("--lang", default="all", choices=["all", "en", "de"])
    s.set_defaults(fn=cmd_message)
    sub.add_parser("prune").set_defaults(fn=cmd_prune)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
