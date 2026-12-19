# Architecture

## The idea in one picture

```
   ┌──────────────────────── the host's device ─────────────────────────┐
   │                                                                    │
   │   MindMate/  (plain text, owned by the host)                       │
   │   ├── host.md, compass.md            written with the host         │
   │   ├── conversations/YYYY/*.md        every session                 │
   │   ├── learning/ledger.jsonl ──► themes.md depth.md intensity.md    │
   │   │                              agency.md   (generated views)     │
   │   ├── experiments/  efficacy/  commons/outbox/                     │
   │   └── index/bm25.json                (derived, deletable)          │
   │            ▲                                                       │
   │            │ read / write (only here)                              │
   │   ┌────────┴─────────┐                                             │
   │   │  mm.py engine    │  Python stdlib, no network (loyalty lint)   │
   │   └────────▲─────────┘                                             │
   │            │ runs in the Cowork sandbox or Claude Code             │
   └────────────┼───────────────────────────────────────────────────────┘
                │
   ┌────────────┴─────────────┐        trust boundary: the conversation
   │  Claude + mind-mate skill │  ◄──  is processed by the model provider;
   │  SKILL.md + references    │       the memory is not stored there by
   └──────────────────────────┘        the Mind-Mate

   inward only:  github.com/…/channel/feed.json ──GET──► channel.py ──► .mindmate/channel/
                 (new releases, messages)                (allowlisted hosts, checksums, no body)

   in the host's browser:  dashboard.html ◄──► the folder   (File System Access; CSP: no network)
```

**The update channel** (`scripts/channel.py`) is the only code that may use the network. It downloads the project feed when a check is due (at most daily, triggered by the Mind-Mate at session start, no background process), stores a validated copy, and on the host's yes downloads a release file and verifies its SHA-256 checksum. `mm.py` only reads the cache, so the engine itself stays network-free.

**Looking things up for the host** (for example their public profiles in the first meeting) does not use the update channel. It uses the web tools of the environment the Mind-Mate runs in, only on the host's request or agreement, after saying what will be sent where; the pages opened are recorded in the source note (`sources/`). This is a behavioural rule in the skill, not something the loyalty lint can check, which is why it is spelled out in promise 3 and covered by eval cases.

**The Control Dashboard** (`assets/dashboard.html`, copied into the host folder) is a single HTML file with inline code and a Content-Security-Policy of `default-src 'none'`. In Chromium browsers it asks the host for access to the folder (File System Access API) and reads and writes the same formats as `mm.py`; elsewhere it reads a folder selection read-only. Its core logic is tested in Node against folders written by `mm.py` (`tests/test_dashboard.py`). Writes are refused if a file changed on disk after it was loaded.

## Components

**The skill** (`skill/mind-mate/`) is instructions, not code: `SKILL.md` holds the operating core (One Rule, loyalty, runtime detection, session protocol, stances, learning model summary, bias and boundaries). Reference files carry depth and are read only when needed (progressive disclosure), so a normal session costs little context.

**The engine** (`scripts/mm.py`) makes memory reliable and boring: consistent file names, front matter, validated scores, generated views, retrieval, forgetting and export. The Mind-Mate could write all files by hand; the engine exists so that thousands of sessions later the folder is still consistent.

**The host folder** is the database. Its format is specified in [DATA_MODEL.md](DATA_MODEL.md).

## Session data flow

1. **Open:** the skill detects the runtime, finds the folder, runs `mm.py brief`, reads `host.md` and `compass.md` if needed, opens with continuity and one question.
2. **During:** stances; `mm.py search` before referring to the past; experiments and outbox drafts created with the host.
3. **Close:** takeaway, next step, proposed events (host confirms), evidence, transcript; `save-session` then `record`; one line about what was written.

## Design decisions and why

| Decision | Why | Revisit when |
|---|---|---|
| Plain Markdown and JSONL, no database | readable by the host, portable, diffable, future-proof; ownership you can see | sizes make it slow (unlikely for one person) |
| Ledger as source of truth, views generated | views can be redesigned without touching history; host edits never corrupt the record | |
| BM25 keyword search, no embeddings | zero dependencies, no model download, transparent; one person's corpus is small | v0.3: optional local embeddings |
| Network only in `channel.py`, GET only, allowlisted hosts, enforced by CI | keeps promise 3 checkable: nothing about the host can leave, while every installation can still hear from the project | any widening needs a Loyalty review |
| A pull-based feed on GitHub, not a server | no accounts, no registry of installations, nothing to operate; GitHub sees only IP and time of a download | if the community needs richer two-way features |
| Install only after a yes, from verified files | updates are the host's choice; checksums protect against corrupted or tampered downloads | v0.4+: signatures independent of GitHub |
| Dashboard as a local file with a sealed CSP | ownership you can click: hosts edit their memory without a server, an account or network access | Safari and Firefox lack folder write access; a localhost mode could fill the gap |
| Scores proposed by the Mind-Mate, confirmed by the host | contestability; NEXT's legitimacy conditions applied to a judgment about a person | |
| One companion with five stances, not five personas | continuity of relationship; simpler for hosts; stances are named so hosts can steer | open question in DELIBERATION.md |
| The host posts outbox items themselves | loyalty (nothing leaves without them) and agency (the act of contributing is a mastery experience) | |
| Travel mode instead of refusing in web chat | meet people where they are, honestly | |

## Known limitations

- Transcripts are written by the model from its context. Very long sessions may be compacted; the protocol uses checkpoints and marks condensed parts instead of inventing them.
- Depth, intensity and agency are judgments, not measurements. Their value lies in the conversation they start and in trends over time.
- The skill cannot verify that a host is who they say they are; anyone with access to the computer and the project can read the folder. Device security is the host's responsibility, and the install guide says so.
