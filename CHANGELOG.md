# Changelog

All notable changes are documented here. Versions follow semantic versioning; a change to a host-folder format always bumps the schema version and describes the migration.

## [0.2.0] - 2026-12-19 · update channel and Control Dashboard

### Changed (Loyalty Charter)
- **Promise 3 is reworded.** Before: the engine contains no networking code at all. Now: exactly one file, `scripts/channel.py`, may use the network, only with GET requests to GitHub hosts, sending nothing about the host. The loyalty lint enforces this. A new promise 12 makes every update the host's choice. Promise 3 also states that looking something up for the host (for example their own public profile) happens only when they ask or agree, after being told what will be sent where. New promise 13: the host authors their own portrait; documents and profiles are drafts to correct, with no contact data and nothing others wrote.

### Added
- **Update channel** (`channel.py`, `channel/feed.json`): every installed Mind-Mate can learn about new releases and read short messages from the project. On by default for new hosts and disclosed in the first meeting; existing hosts are asked once (`updates_channel: ask`). Hosts choose per release: install, skip, or remind later. Downloads are verified against SHA-256 checksums. In Claude Code the Mind-Mate can install a release after the host's yes, with a backup; in Cowork and chat it places the verified file in `updates/` for the host to upload.
- **Control Dashboard** (`dashboard.html` in the host's folder): browse and amend settings, profile and compass, conversations, learning events and themes (rename, forget), experiments, evidence, outbox consent, updates and messages. Runs only locally; its Content-Security-Policy forbids all network connections. Full editing in Chromium browsers, read-only elsewhere, demo mode with sample data.
- **Auto-save.** No formal close needed: the Mind-Mate saves a checkpoint every few host messages (`autosave_every`, default 4) and at a goodbye, in one compact call that appends only new turns plus at most three provisional learning events. The next session confirms them in one line (`mm.py confirm`). In Claude Code, `mm.py claude-code-setup` adds a hook (Stop, PreCompact, SessionEnd) that writes the full transcript from Claude Code's own log at no token cost (`mm.py autosave-hook`). Promise 1 now says that conversations are saved automatically as you go. Dashboard: auto-save settings, auto-saved sessions and provisional events marked. Two new eval cases.
- **Getting to know you** in the first meeting: after the disclosure and settings, the host chooses how the Mind-Mate gets to know them (conversation; a shared CV, LinkedIn PDF, bio or portfolio; public profiles from links or, with a separate yes, a name search, with identity confirmed by the host). Documents yield a draft portrait the host corrects; the questions only the host can answer are always asked. New reference `getting-to-know-you.md`, `sources/` folder, `mm.py source add/list`, `mm.py forget --source`, a Sources section in the dashboard, three new eval cases.
- `mm.py updates` (status, skip, later, unskip, seen), `mm.py dashboard`, release stamping (`RELEASE`), `SHA256SUMS.txt` in every release, `scripts/channel_publish.py`, `scripts/validate_channel.py`.

### Fixed
- Front matter values containing quotes now round-trip exactly.
- Update ordering: pre-releases of the same version are now recognized as newer (0.2.0-seed < 0.2.0-seed.2 < 0.2.0); before, a host on 0.2.0-seed was never offered a later 0.2.0 seed. Hosts on seeds 1-3 still need one manual update to seed.4.
- Summary views refresh automatically when the ledgers changed outside `mm.py` (for example in the dashboard).

### Migration
- Schema 0.1 → 0.2, automatic and non-destructive: channel settings added (`updates_channel: ask` for existing folders), `updates/` and `.mindmate/channel/` created, the dashboard placed in the folder.

## [0.1.0] - 2026-12-19 · first seed (Jungle)

### Added
- The `mind-mate` skill: One Rule (scaffold, never substitute), Loyalty Charter, NEXT worldview, five stances (Midwife, Coach, Lab Partner, Weaver, Mirror), first-meeting ritual with up-front disclosure, session open and close protocol, care boundaries, non-partisan participation.
- Learning model: dimensions head, heart, hand, polis; depth ladder spark to contribute; intensity; agency (a personal agency audit); self-efficacy evidence with attribution.
- `mm.py` memory engine (schema 0.1): init, brief, save-session with checkpoints, log, efficacy, record, experiments, BM25 search (accent-insensitive), rebuild, forget (dry run by default), export, verify, config; English and German views.
- Travel mode for chats without a writable folder.
- Repository: governance after the NEXT Charter (Jungle, Garden, Park; rule of two), CI with loyalty lint on Linux, macOS and Windows, release workflow, issue forms, seven eval cases, install guide (Markdown and PDF), GitHub bootstrap script, seed pre-releases for early testers.
