# Roadmap

A direction, not a promise. Every item becomes Jungle issues; the community decides the order. Two constraints hold for every step: the [Loyalty Charter](LOYALTY.md) and NEXT's One Rule, *scaffold, never substitute*.

## v0.1 · Seed (now)
Skill, memory engine, learning model, governance, install package. Goal: a dozen NEXT members use it for a month and tell us what happened (anonymized).

## v0.2 · Connected and visible (in review)
- **Update channel:** releases and messages reach every installation; downloads only; every update the host's choice. *(Loyalty review: changes promise 3.)*
- **Control Dashboard:** browse and amend everything in the browser, sealed against the network.

## v0.3 · Garden: field-tested
- Learning stories from the first hosts turned into eval cases and rubric changes.
- German as a first-class language: templates, install guide, onboarding examples.
- Automatic transcript capture in Claude Code through session hooks, and an importer that turns Claude Code session logs into plain-text transcripts.
- A Cowork plugin wrapper (slash commands such as `/mind-mate-close`), if it adds value beyond the skill.
- Monthly "Mirror" review as an optional scheduled task.

- Claude Code plugin marketplace (`.claude-plugin/marketplace.json`) so Claude Code hosts can also update through `/plugin`.
- Signed channel feed and releases (for example minisign or Sigstore), so authenticity no longer rests on GitHub access control alone.
- Dashboard: write support beyond Chromium (an optional localhost mode), charts over time, export button.

## v0.4 · Better memory, still offline
- Optional local embeddings or SQLite full-text search next to BM25, still with no network access.
- Theme merging and renaming with history (`mm.py theme rename`).
- Schema migrations tooling.

## v0.5 · Own the whole stack
NEXT argues that ownership of technology is ownership of agency. Goal: the Mind-Mate runs entirely on the host's device.
- Expose `mm.py` as a local MCP server, so any MCP-capable client and model can use the same folder.
- Reference setup with an open-weight model running locally; eval results compared honestly with hosted models.

## v0.6 · Secure cloud (optional, off by default)
Design document first, then a Loyalty review. Requirements: end-to-end encryption with keys only the host holds; the server can never read content; the host can leave at any time with everything; the folder remains the source of truth. Candidates to evaluate: encrypted bundles on any storage, end-to-end encrypted personal clouds, personal data pods.

## v0.7 · Mind-Mates that help people find each other
Only with explicit, per-item consent, and never raw memory: hosts can choose to share an outbox item, a theme they want peers for, or a learning circle invitation. Design together with Next.Education and Next.Democracy.

## Research track (continuous)
- Does the Mind-Mate increase agency? A study design for the human agency delta, with researchers from the NEXT community and an ethics review.
- Whether and how to include validated instruments for self-efficacy and locus of control.
- Accessibility: voice-first use, plain language, low literacy.
