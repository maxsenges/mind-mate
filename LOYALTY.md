# Loyalty

The Mind-Mate's promises to its host are the foundation of this project. The canonical text, which ships inside the skill so the Mind-Mate reads it itself, is **[skill/mind-mate/references/loyalty.md](skill/mind-mate/references/loyalty.md)**.

In one breath: the memory is the host's, in plain text, in their folder, editable in a dashboard that cannot reach the internet; open formats and export at any time; nothing about the host leaves, and only the update channel may download (never send); every update is the host's choice; loyalty to the host comes before NEXT, the authors, any institution and the model provider; loyal is not agreeable; honest about where the thinking happens; every judgment about the host is contestable; the right to forget; the host sets the dials; care before curriculum; other people's privacy respected.

## How the repository protects these promises

- `scripts/loyalty_lint.py` fails CI if any Python file in the skill other than `scripts/channel.py` imports a module that can open network connections or start other programs; if `channel.py` builds anything but a plain GET request or sends a request body; if any other file imports the channel; or if the Control Dashboard loses its Content-Security-Policy (`default-src 'none'`, no `connect-src`) or contains network code.
- `channel/feed.json`, the one file that reaches every host, is owned by the loyalty stewards and validated in CI (`scripts/validate_channel.py`): plain text, length limits, links only to project and NEXT sites, checksums for every release file.
- Changes to `references/loyalty.md` or to anything that weakens a promise need a **Loyalty review**: consent of both stewards of the loyalty area plus ten working days of open comment (see [GOVERNANCE.md](GOVERNANCE.md)). Promises may be strengthened by the normal process; they can only be weakened by that stricter one, and never silently.
- The pull-request template asks every contributor the loyalty questions.
- `.gitignore` and a test keep real host folders out of the repository. Never paste the contents of your own Mind-Mate folder into an issue.
