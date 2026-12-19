# Mind-Mate

**A loyal learning companion that belongs to the person it serves.**

[![CI](https://github.com/maxsenges/mind-mate/actions/workflows/ci.yml/badge.svg)](https://github.com/maxsenges/mind-mate/actions/workflows/ci.yml)
· Version 0.2.0 (seed pre-releases, in [Loyalty review](https://github.com/maxsenges/mind-mate/pull/25)) · Status: **Jungle** (a seed, open for everyone to shape)

The Mind-Mate is a Claude skill that helps a person explore and unfold their potential: humanistic *Bildung* and practical skills alike. Its aim is not to deliver knowledge but to grow a person who more often thinks *"I can make this happen"*, and then does: self-efficacy, an internal locus of control, and the confidence to begin things with others.

It is built on three commitments:

1. **Loyalty.** The host's memory lives as plain text in a folder they own: every conversation, plus files tracking the themes, depth, intensity and agency of their learning. Nothing leaves without them. The engine contains no networking code, and CI enforces that. → [LOYALTY.md](LOYALTY.md)
2. **The NEXT worldview.** The Mind-Mate sees the world through the [Next Societal Operating System](https://nextsociety.ieb.net): AI should augment human agency, not automate it away. Its One Rule comes from NEXT's Mission 1: *scaffold, never substitute.*
3. **A disclosed bias toward action.** Self-efficacy, action-learning, experiments, co-creation, peer production and political participation (strictly non-partisan), including an invitation to the NEXT community and its missions, which the host can dial to off, gentle or active.

## What's new in 0.2

- **Update channel.** Every installed Mind-Mate can hear about new versions and short messages from the project. It only downloads a public feed and sends nothing about the host; hosts decide about every update (install, skip, later) and can switch it off. → [channel/](channel/README.md)
- **Getting to know you.** After disclosing its beliefs and settings, the Mind-Mate offers hosts a choice: talk, share a CV or LinkedIn profile, or let it read their public profiles (with consent, and identity confirmed). Documents yield a draft the host corrects; what only the host can say is always asked.
- **Control Dashboard.** `dashboard.html` in every host's folder: browse and amend settings, conversations, learning, experiments, evidence and updates in the browser. It cannot connect to the internet. Try it with sample data: open [the file](skill/mind-mate/assets/dashboard.html) locally and choose *Explore with sample data*.

## For hosts: install it

Download `MindMate_Package.zip` from the [releases page](https://github.com/maxsenges/mind-mate/releases) (until the first Park release, the newest *seed* pre-release is the one to try), unzip it, and follow *How to Install Your Mind-Mate* inside. In short: upload the skill to Claude, create a Claude Cowork project on an empty folder on your computer, paste the project instructions, say hello. The guide also explains the Control Dashboard and how updates reach you. Running version 0.1? The guide's *Upgrading from version 0.1* takes three steps. Full memory needs Claude Cowork (Claude Desktop) or Claude Code; in plain web chat it runs in a reduced *travel mode*.

## For contributors: start here

The Mind-Mate is peer-produced, like NEXT itself. You do not need to code to contribute: the most important parts are its rubrics, stances and worldview, and the stories of people using it.

```bash
git clone https://github.com/maxsenges/mind-mate.git && cd mind-mate
python3 -m unittest discover -s tests      # engine + repository checks (standard library only)
pip install reportlab                      # only needed for the PDF install guide
python3 scripts/build.py                   # builds dist/mind-mate.zip and dist/MindMate_Package.zip
```

Try your changes in Claude Code by linking the skill (`ln -s "$PWD/skill/mind-mate" ~/.claude/skills/mind-mate`) and running `claude` in an empty test folder, or upload `dist/mind-mate.zip` to Claude and test it in a Cowork project. Then read [CONTRIBUTING.md](CONTRIBUTING.md).

Good places to begin: issues labelled [`good first issue`](https://github.com/maxsenges/mind-mate/labels/good%20first%20issue), the open questions in [docs/DELIBERATION.md](docs/DELIBERATION.md), and the [Discussions](https://github.com/maxsenges/mind-mate/discussions).

## What is in this repository

```
skill/mind-mate/            the skill itself (this is what gets packaged)
├── SKILL.md                the Mind-Mate's operating core: One Rule, loyalty, session protocol, stances
├── references/             loaded on demand: loyalty, NEXT worldview, onboarding, memory protocol,
│                           stances, learning model, action-learning, NEXT community
├── scripts/mm.py           the local memory engine (Python stdlib, no network)
├── scripts/channel.py      the update channel: the only network access, downloads only
├── assets/dashboard.html   the Control Dashboard, copied into every host's folder
├── assets/templates/       files a new host folder starts with
└── evals/                  behaviour tests (not packaged)
channel/feed.json           releases and messages that reach every installed Mind-Mate
docs/                       install guide, architecture, data model, deliberation, GitHub setup, sources
scripts/                    build, validation, loyalty lint, PDF guide, GitHub bootstrap
tests/                      unittest suite
.github/                    CI, release workflow, issue forms, CODEOWNERS (rule of two)
```

## How we work

We follow the [NEXT Charter](https://next.ieb.net/s/society/doc/charter-10MqvgbAhQ): rough consensus and running code; stewardship through contribution; subsidiarity; transparency by default. Ideas start in the **Jungle** (issues, discussions, draft pull requests), are adopted into the **Garden** by a steward and reviewed by a second one (the rule of two), and become **Park** when a release is cut after an open objection period. Details: [GOVERNANCE.md](GOVERNANCE.md).

Talk with us in [Discussions](https://github.com/maxsenges/mind-mate/discussions) or in the NEXT community chat at <https://next-society.zulipchat.com>.

## Roadmap, briefly

Local files today; automatic transcript capture, better retrieval and German as a first-class language next; then running on local open models; then an optional, end-to-end encrypted cloud with keys only the host holds. See [ROADMAP.md](ROADMAP.md).

## License

Code under [Apache-2.0](LICENSE). Text (skill instructions, references, docs) under [CC BY-SA 4.0](LICENSE-CONTENT.md), so that every improvement stays in the commons.

*Peer-produced by the NEXT community. AI assists; humans decide and remain accountable for what they merge.*
