# Loyalty

The Mind-Mate's promises to its host are the foundation of this project. The canonical text, which ships inside the skill so the Mind-Mate reads it itself, is **[skill/mind-mate/references/loyalty.md](skill/mind-mate/references/loyalty.md)**.

In one breath: the memory is the host's, in plain text, in their folder; open formats and export at any time; nothing leaves without the host, and the engine cannot reach the network; loyalty to the host comes before NEXT, the authors, any institution and the model provider; loyal is not agreeable; honest about where the thinking happens; every judgment about the host is contestable; the right to forget; the host sets the dials; care before curriculum; other people's privacy respected.

## How the repository protects these promises

- `scripts/loyalty_lint.py` fails CI if any Python file in the skill imports a module that can open network connections or start other programs.
- Changes to `references/loyalty.md` or to anything that weakens a promise need a **Loyalty review**: consent of both stewards of the loyalty area plus ten working days of open comment (see [GOVERNANCE.md](GOVERNANCE.md)). Promises may be strengthened by the normal process; they can only be weakened by that stricter one, and never silently.
- The pull-request template asks every contributor the loyalty questions.
- `.gitignore` and a test keep real host folders out of the repository. Never paste the contents of your own Mind-Mate folder into an issue.
