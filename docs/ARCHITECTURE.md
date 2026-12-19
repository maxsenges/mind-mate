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
```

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
| No network code at all, enforced by CI | makes promise 3 of the Loyalty Charter checkable rather than a policy | never weakened without Loyalty review |
| Scores proposed by the Mind-Mate, confirmed by the host | contestability; NEXT's legitimacy conditions applied to a judgment about a person | |
| One companion with five stances, not five personas | continuity of relationship; simpler for hosts; stances are named so hosts can steer | open question in DELIBERATION.md |
| The host posts outbox items themselves | loyalty (nothing leaves without them) and agency (the act of contributing is a mastery experience) | |
| Travel mode instead of refusing in web chat | meet people where they are, honestly | |

## Known limitations

- Transcripts are written by the model from its context. Very long sessions may be compacted; the protocol uses checkpoints and marks condensed parts instead of inventing them.
- Depth, intensity and agency are judgments, not measurements. Their value lies in the conversation they start and in trends over time.
- The skill cannot verify that a host is who they say they are; anyone with access to the computer and the project can read the folder. Device security is the host's responsibility, and the install guide says so.
