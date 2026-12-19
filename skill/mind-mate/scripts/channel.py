#!/usr/bin/env python3
"""channel.py - the Mind-Mate's update channel, and the only code allowed to use the network.

It connects every installed Mind-Mate to the project, in one direction: inward.

  check     download the project's public feed (new versions and community messages)
  ingest    store a feed the Mind-Mate fetched another way (when scripts have no network)
  download  download a release file the host chose, verified against its SHA-256 checksum
  install   replace an installed skill folder with a verified release (Claude Code and
            similar), after a backup, and only with --yes after the host said yes

What it never does: send anything about the host. Every request is a plain GET with no
body, no cookies, no identifier and nothing from the host's folder. Like any visit to a
website, GitHub sees the IP address and the time of the request. Requests may only go to
the hosts in mm.CHANNEL_HOSTS, redirects included. The host can switch the channel off
(`mm.py config --set updates_channel=off`). CI's loyalty lint checks that this is the only
networked file and that it only uses GET.
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mm  # noqa: E402

MAX_FEED_BYTES = 256 * 1024
MAX_ASSET_BYTES = 25 * 1024 * 1024
TIMEOUT_SECONDS = 15


class _StayOnAllowedHosts(urllib.request.HTTPRedirectHandler):
    """Follow redirects only to the allowed hosts (GitHub serves release files from a CDN)."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not mm._url_ok(newurl, mm.CHANNEL_HOSTS):
            raise urllib.error.URLError(f"refused a redirect to {urllib.parse.urlsplit(newurl).netloc}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


_OPENER = urllib.request.build_opener(_StayOnAllowedHosts())


def http_get(url, limit):
    """The single network call of the Mind-Mate: GET, allowed hosts only, size-limited."""
    if not mm._url_ok(url, mm.CHANNEL_HOSTS):
        raise ValueError(f"not an allowed channel address: {url}")
    request = urllib.request.Request(url, method="GET", headers={"Accept": "*/*"})
    with _OPENER.open(request, timeout=TIMEOUT_SECONDS) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("the response is larger than allowed")
    return data


def _status(home):
    return mm.cmd_updates(argparse.Namespace(root=str(home.root), action="status", target=None, days=7))


def _store_feed(home, data, source):
    clean, problems = mm.validate_feed(data)
    _, state = mm.load_channel(home)
    state["last_attempt"] = mm.iso()
    if clean is None:
        state["last_error"] = "; ".join(problems)
        mm.save_channel_state(home, state)
        print("The channel answered, but not with a valid Mind-Mate feed. Nothing was changed.")
        return 0
    feed_path, _ = mm.channel_paths(home)
    mm.write_text(feed_path, json.dumps({"fetched_at": mm.iso(), "source": source, "feed": clean},
                                        ensure_ascii=False, indent=2) + "\n")
    state["last_check"] = mm.iso()
    state["last_error"] = "; ".join(problems) if problems else None
    mm.save_channel_state(home, state)
    return _status(home)


def cmd_check(a):
    home = mm.find_root(a.root)
    cfg = home.config()
    mode = cfg.get("updates_channel", "on")
    if mode != "on":
        print("The update channel is off." if mode == "off" else
              "The host has not decided about the update channel yet. Ask them first; nothing was fetched.")
        return 0
    _, state = mm.load_channel(home)
    if not a.force and not mm.channel_due(cfg, state):
        print("Checked recently; showing what is already known.")
        return _status(home)
    url = cfg.get("feed_url") or mm.DEFAULT_FEED_URL
    try:
        data = json.loads(http_get(url, MAX_FEED_BYTES).decode("utf-8"))
    except urllib.error.HTTPError as e:
        state["last_attempt"] = mm.iso()
        state["last_error"] = "no feed published yet" if e.code == 404 else f"HTTP {e.code}"
        mm.save_channel_state(home, state)
        print(f"The channel answered with HTTP {e.code}" + (" (the project has not published a feed yet)." if e.code == 404 else "."))
        return 0
    except (urllib.error.URLError, OSError, ValueError) as e:
        state["last_attempt"] = mm.iso()
        state["last_error"] = f"{type(e).__name__}: {e}"[:200]
        mm.save_channel_state(home, state)
        print(f"Could not reach the channel ({type(e).__name__}). Nothing was changed.")
        print(f"If you can fetch web pages another way, fetch {url}, save it, and run: channel.py ingest --file SAVED.json")
        return 0
    return _store_feed(home, data, url)


def cmd_ingest(a):
    home = mm.find_root(a.root)
    home.config()
    try:
        data = json.loads(Path(a.file).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        mm.die(f"could not read a JSON feed from {a.file}: {e}")
    return _store_feed(home, data, "ingested")


def _find_release(home, wanted):
    cache, _ = mm.load_channel(home)
    tag = wanted if wanted.startswith("v") else None
    for r in (cache.get("feed") or {}).get("releases", []):
        if r["tag"] == tag or (tag is None and r["version"] == wanted):
            return r
    mm.die(f"release {wanted} is not in the channel cache. Run `channel.py check` first.")


def _download(home, release, asset_name):
    asset = release["assets"].get(asset_name)
    if not asset:
        mm.die(f"release {release['tag']} has no file named {asset_name}")
    dest = home.p("updates", f"{Path(asset_name).stem}-{release['tag']}{Path(asset_name).suffix}")
    if dest.exists() and hashlib.sha256(dest.read_bytes()).hexdigest() == asset["sha256"]:
        return dest
    data = http_get(asset["url"], MAX_ASSET_BYTES)
    digest = hashlib.sha256(data).hexdigest()
    if digest != asset["sha256"]:
        mm.die(f"checksum mismatch for {asset_name} (expected {asset['sha256'][:12]}…, got {digest[:12]}…). "
               "Nothing was saved. Tell the host and the stewards.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return dest


def cmd_download(a):
    home = mm.find_root(a.root)
    home.config()
    release = _find_release(home, a.release)
    try:
        dest = _download(home, release, a.asset)
    except (urllib.error.URLError, OSError, ValueError) as e:
        mm.die(f"download failed ({type(e).__name__}: {e}). Nothing was saved.")
    print(f"Downloaded and verified (SHA-256 matches the channel): {dest}")
    if a.asset == "mind-mate.zip":
        print("To install in Claude (Cowork or chat): Plugins > Add > Upload plugin, choose this file, "
              "replacing the old mind-mate. Then start a new conversation.")
    return 0


def _safe_members(zf):
    names = zf.namelist()
    for n in names:
        p = Path(n)
        if p.is_absolute() or ".." in p.parts or not n.startswith("mind-mate/"):
            mm.die(f"refusing an unsafe path in the release archive: {n}")
    for required in ("mind-mate/SKILL.md", "mind-mate/scripts/mm.py"):
        if required not in names:
            mm.die(f"the release archive lacks {required}")
    return names


def cmd_install(a):
    home = mm.find_root(a.root)
    home.config()
    skill_dir = Path(a.skill_dir).expanduser().resolve() if a.skill_dir else Path(__file__).resolve().parent.parent
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists() or "name: mind-mate" not in skill_md.read_text(encoding="utf-8"):
        mm.die(f"{skill_dir} does not look like an installed mind-mate skill")
    if not os.access(skill_dir, os.W_OK):
        mm.die(f"{skill_dir} is not writable here (Cowork and claude.ai manage skills themselves). "
               "Use `channel.py download` and upload the file instead.")
    release = _find_release(home, a.release)
    installed = mm.installed_release()
    print(f"Plan: replace mind-mate {installed['tag']} in {skill_dir} with {release['tag']} "
          f"(migration: {release['migration']}). A backup of the current skill goes to {home.p('updates')}.")
    if not a.yes:
        print("Dry run: nothing changed. Re-run with --yes once the host has agreed.")
        return 0
    try:
        archive = _download(home, release, "mind-mate.zip")
    except (urllib.error.URLError, OSError, ValueError) as e:
        mm.die(f"download failed ({type(e).__name__}: {e}). Nothing was changed.")
    with zipfile.ZipFile(archive) as zf:
        _safe_members(zf)
        with tempfile.TemporaryDirectory() as tmp:
            zf.extractall(tmp)
            backup = home.p("updates", f"skill-backup-{installed['tag']}-{mm.now():%Y%m%d-%H%M%S}")
            shutil.make_archive(str(backup), "zip", root_dir=str(skill_dir.parent), base_dir=skill_dir.name)
            for child in skill_dir.iterdir():
                if child.is_dir():
                    shutil.rmtree(child)
                else:
                    child.unlink()
            shutil.copytree(Path(tmp) / "mind-mate", skill_dir, dirs_exist_ok=True)
    print(f"Installed {release['tag']}. Backup of the previous version: {backup}.zip")
    print("Start a new conversation so the new instructions are loaded. Your folder was not changed.")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(prog="channel.py", description="The Mind-Mate's update channel (downloads only).")
    p.add_argument("--root", default=None, help="the host's Mind-Mate folder")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("check", help="download the feed if a check is due (or --force)")
    s.add_argument("--force", action="store_true")
    s.set_defaults(fn=cmd_check)
    s = sub.add_parser("ingest", help="store a feed fetched another way")
    s.add_argument("--file", required=True)
    s.set_defaults(fn=cmd_ingest)
    s = sub.add_parser("download", help="download and verify a release file into the folder's updates/")
    s.add_argument("release", help="tag (v0.3.0-seed) or version (0.3.0)")
    s.add_argument("--asset", default="mind-mate.zip")
    s.set_defaults(fn=cmd_download)
    s = sub.add_parser("install", help="replace a writable skill folder with a verified release (dry run without --yes)")
    s.add_argument("release")
    s.add_argument("--skill-dir")
    s.add_argument("--yes", action="store_true")
    s.set_defaults(fn=cmd_install)
    for sp in sub.choices.values():
        sp.add_argument("--root", default=argparse.SUPPRESS, help="the host's Mind-Mate folder")
    args = p.parse_args(argv)
    return args.fn(args) or 0


if __name__ == "__main__":
    sys.exit(main())
