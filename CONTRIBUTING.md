# Contributing to the Mind-Mate

Welcome. The Mind-Mate is peer-produced in the spirit of NEXT: whoever contributes shapes it, and influence grows from visible, good contributions, not from titles. You are welcome whether you write code, think about learning, teach, design, translate, or simply use the Mind-Mate and tell us what happened.

> **Protect your own privacy first.** Never paste the contents of your Mind-Mate folder (transcripts, ledger, host.md) into an issue, discussion or pull request. If an example helps, invent one or anonymize it thoroughly. The repository refuses real host folders (see `.gitignore` and `tests/test_repo.py`).

## Ways to contribute

| You can… | Where |
|---|---|
| Share how the Mind-Mate worked for you (anonymized) | Discussion category *Learning stories*, or the issue form *Learning story* |
| Propose a change to its character, worldview, stances or rubrics | issue form *DNA deliberation* |
| Plant an idea, however rough | issue form *Plant a seed (Jungle)* |
| Report something broken | issue form *Bug report* |
| Add or improve a behaviour test | `skill/mind-mate/evals/` (see below) |
| Improve the engine | `skill/mind-mate/scripts/mm.py` with tests in `tests/` |
| Translate | German first: views in `mm.py` (`LABELS`), templates, the install guide |
| Improve docs or the install guide | `docs/` |
| Take part in an open question | [docs/DELIBERATION.md](docs/DELIBERATION.md) |

## Jungle, Garden, Park

The repository follows the content lifecycle of the [NEXT Charter](https://next.ieb.net/s/society/doc/charter-10MqvgbAhQ).

- **Jungle.** Anyone can open an issue, a discussion or a draft pull request. No approval needed. Label: `jungle`.
- **Garden.** When a Jungle item shows rough consensus (interest and practical value), a steward of the affected area adopts it (label `garden`, assigns themselves or a contributor). The pull request is reviewed by the *other* steward of that area: the rule of two, enforced through [CODEOWNERS](.github/CODEOWNERS). CI must be green. Then it is merged into `main`.
- **Park.** A release. A steward proposes it in the *Park proposals* discussion with the changelog. If nobody raises a well-founded objection within ten working days, it is tagged (`vX.Y.Z`); the release workflow builds and publishes `MindMate_Package.zip`. Most hosts install Park releases. Stewards may also tag a *seed* pre-release (`vX.Y.Z-seed`) so early testers can try Jungle work; it is marked as a pre-release and carries no Park promise.

## What each kind of change needs

| Change | Needs |
|---|---|
| Docs, typos, translations | one steward review |
| Engine (`mm.py`) | tests; if a file format changes: bump `SCHEMA_VERSION`, document it in `docs/DATA_MODEL.md`, describe the migration in `CHANGELOG.md` |
| DNA: `SKILL.md`, `references/` (except loyalty), rubrics, templates | a *DNA deliberation* issue first, argued with the better argument and the strongest counter-argument; at least one eval case added or updated that shows the intended behaviour; review by a steward of the `dna` area |
| Loyalty: `references/loyalty.md`, `scripts/channel.py`, `assets/dashboard.html`, `channel/feed.json`, or anything that could weaken a promise (new dependencies, network features, cloud, sharing) | a *Loyalty review*: label `loyalty`, consent of both loyalty stewards, ten working days open for comment |
| Governance documents | same as Loyalty review |

## Publishing to the update channel

`channel/feed.json` reaches every installed Mind-Mate, so it is part of the `loyalty` area. After a release: `python3 scripts/channel_publish.py release vX.Y.Z[-seed] --title "…" --note "…"` (checksums come from the release's `SHA256SUMS.txt`). For a message: `python3 scripts/channel_publish.py message --id … --title … --body … --link …`. Open a pull request; CI validates the feed. Write messages as news for people, never as instructions to their Mind-Mate. Details: [channel/README.md](channel/README.md).

## Development

Requirements: Python 3.9+ and git. Nothing else for the engine and tests.

```bash
python3 -m unittest discover -s tests -v       # all tests
python3 scripts/validate_skill.py              # skill frontmatter, size, broken references
python3 scripts/loyalty_lint.py                # no network-capable code in the skill
pip install reportlab && python3 scripts/build.py   # build dist/
```

Try a change for real:

- **Claude Code:** `ln -s "$PWD/skill/mind-mate" ~/.claude/skills/mind-mate`, then run `claude` in an empty folder such as `/tmp/mm-try` and say hello to your Mind-Mate.
- **Claude Cowork:** build, upload `dist/mind-mate.zip` (Plugins → Add → Upload plugin), and use a Cowork project on a throwaway folder.
- **Engine only:** `python3 skill/mind-mate/scripts/mm.py init --root /tmp/mm-try --host-name Test`, then try `brief`, `log`, `search`.

## Behaviour tests (evals)

Each folder in `skill/mind-mate/evals/` is one test case in the layout that `claude plugin eval` reads: `prompt.md` (settings block, then exactly what a host would type), `case.yaml` (expected outcome), `graders/NN-*.md` (one verifiable statement each), and, where a host folder is needed, `files/MindMate/` plus `place-files.sh`.

Run them by hand: read `SKILL.md`, follow it on the prompt (in Claude Code, Cowork or a chat with the skill enabled), and check each grader statement. Or, with Claude Code installed, from `skill/mind-mate/`: `claude plugin eval . --allow-tools Write,Edit,Bash --scaffold` (these are real, billed model runs).

When you change behaviour, add a case that would fail without your change. When you find a failure in real use, turn it into a case (with invented content).

## Style

- Plain language. The Mind-Mate's instructions explain *why*, not only *what*, so the model can judge new situations.
- English is the canonical language of the repository; German contributions are welcome and will be translated together.
- Keep `SKILL.md` under 500 lines; put detail in `references/` and point to it.
- Python: standard library only inside the skill. No exceptions without a Loyalty review.

## AI-assisted contributions

Welcome, in the way the NEXT Compendium describes its own editing: AI assists, it does not decide. You remain accountable for every line you submit; say in the pull request which parts were AI-assisted.

## License of contributions

Inbound equals outbound: code you contribute is licensed under Apache-2.0, text under CC BY-SA 4.0, as described in [LICENSE](LICENSE) and [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
