# Changelog

All notable changes are documented here. Versions follow semantic versioning; a change to a host-folder format always bumps the schema version and describes the migration.

## [0.2.0] - 2026-12-19 · update channel and Control Dashboard

### Changed (Loyalty Charter)
- **Promise 3 is reworded.** Before: the engine contains no networking code at all. Now: exactly one file, `scripts/channel.py`, may use the network, only with GET requests to GitHub hosts, sending nothing about the host. The loyalty lint enforces this. A new promise 12 makes every update the host's choice.

### Added
- **Update channel** (`channel.py`, `channel/feed.json`): every installed Mind-Mate can learn about new releases and read short messages from the project. On by default for new hosts and disclosed in the first meeting; existing hosts are asked once (`updates_channel: ask`). Hosts choose per release: install, skip, or remind later. Downloads are verified against SHA-256 checksums. In Claude Code the Mind-Mate can install a release after the host's yes, with a backup; in Cowork and chat it places the verified file in `updates/` for the host to upload.
- **Control Dashboard** (`dashboard.html` in the host's folder): browse and amend settings, profile and compass, conversations, learning events and themes (rename, forget), experiments, evidence, outbox consent, updates and messages. Runs only locally; its Content-Security-Policy forbids all network connections. Full editing in Chromium browsers, read-only elsewhere, demo mode with sample data.
- `mm.py updates` (status, skip, later, unskip, seen), `mm.py dashboard`, release stamping (`RELEASE`), `SHA256SUMS.txt` in every release, `scripts/channel_publish.py`, `scripts/validate_channel.py`.

### Fixed
- Front matter values containing quotes now round-trip exactly.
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
