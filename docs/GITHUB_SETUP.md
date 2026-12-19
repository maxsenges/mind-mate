# Setting up the repository on GitHub

For whoever creates the repository (usually a steward). About ten minutes.

## One command

Prerequisites: `git`, `python3` and the [GitHub CLI](https://cli.github.com) (`gh auth login` once). Unzip the repository, then from its folder:

```bash
scripts/bootstrap_github.sh OWNER mind-mate STEWARD_ONE STEWARD_TWO
```

- `OWNER`: the GitHub user or organization that will own it. An organization (for example one for NEXT) is better than a personal account: the project should not depend on one person.
- `STEWARD_ONE`, `STEWARD_TWO`: GitHub handles of the two stewards (rule of two). With only one, it still works; add the second later by re-running `scripts/set_placeholders.py`.

What the script does, in order: fills in the owner, repository name and stewards everywhere; runs the tests; makes the first commit; creates the public repository and pushes; turns on Discussions and private vulnerability reporting and adds topics; creates the labels (Jungle, Garden, Park, areas, missions); seeds the issue tracker with the sixteen deliberation questions and six starter issues; protects `main` (CI must pass, one review by a code owner). It is safe to re-run.

## By hand afterwards

GitHub offers no API for these steps:

1. **Discussion categories** (Discussions → categories): *Jungle* (open-ended ideas), *DNA deliberation*, *Learning stories*, *Park proposals* (announcement-style, so only stewards open threads).
2. **Pin the welcome discussion** (text below).
3. **Invite co-stewards** with write access (Settings → Collaborators and teams).
4. **Optional: connect the NEXT chat.** Zulip has a GitHub integration that streams repository events into a stream such as `#mind-mate`; set it up in Zulip under integrations, or ask a NEXT chat admin.
5. **Seed pre-release for early testers** (optional, any time): `git tag v0.1.0-seed && git push origin v0.1.0-seed`. The release workflow publishes the package as a pre-release. Then announce it to every installed Mind-Mate: `python3 scripts/channel_publish.py release v0.1.0-seed --title "…" --note "…"` and merge that change to `channel/feed.json`.
6. **First release (Park).** Post a *Park proposal* with the changelog; after ten working days without well-founded objection: `git tag v0.1.0 && git push origin v0.1.0`. The release workflow builds and attaches `MindMate_Package.zip`. Until then, the package produced in the founding conversation can be shared directly with early testers.

## Welcome discussion (pin it)

> **Welcome to the Mind-Mate: a learning companion that belongs to its host**
>
> The Mind-Mate is a Claude skill that helps people explore and unfold their potential, Bildung and practical skills alike, growing self-efficacy and the confidence to begin things with others. Its memory lives as plain text in a folder the host owns; nothing leaves without them. It holds the NEXT worldview and is openly biased toward action-learning, experiments, peer production and (non-partisan) participation.
>
> It is a seed. Its character, rubrics and worldview are meant to be deliberated into shape by us. Ways in: try it and share an anonymized learning story; pick one of the deliberation issues and bring the better argument; take a good first issue; or plant a seed in the Jungle.
>
> How we work follows the NEXT Charter: Jungle, Garden, Park; rule of two; rough consensus and running code. Start with README.md and CONTRIBUTING.md.

## Announcement for the NEXT chat (draft)

> Hi all, I've started an open-source project that I'd love to develop with you: **the Mind-Mate**, a personal learning companion built on our NEXT worldview. It's a Claude skill whose One Rule comes straight from Mission 1, *scaffold, never substitute*, and which is 100% loyal to its host: all memory lives as plain-text files on the host's own computer (conversations, themes, depth, intensity and agency of learning), nothing gets posted without them, and the code can't even reach the network. It leans toward self-efficacy, experiments, peer production and participation, and invites people into our missions, at a level each host sets themselves.
>
> It's a Jungle seed and needs a deep dialogue: its rubrics, its stances, how strongly it should invite people to NEXT, whether depth should ever decrease, how it stays non-partisan… Sixteen open questions are waiting as issues. You don't need to code: trying it and sharing a learning story is one of the most valuable contributions.
>
> Repository: https://github.com/maxsenges/mind-mate · Install package in the releases (or ask me for the seed version).

## Jungle page for the NEXT wiki (draft)

Title: *Mind-Mate: a loyal learning companion for Mission 1*

> **Owner:** @… · **Status:** Jungle
>
> **What.** An open-source Claude skill that accompanies a person in unfolding their potential, as a personal application of Mission 1 (human-potential development). It operationalizes the agency audit for one life: every learning event records who did the thinking (the host or the AI), so hosts can watch their own *human agency delta*.
>
> **Why it belongs to NEXT.** It turns the Compendium's mindset chapter into daily practice: AI in the zone of proximal development, desirable difficulties, self-efficacy through mastery experiences, ownership of one's tools and data, and a path from learning to contribution (the depth ladder ends at "contribute").
>
> **How to join.** GitHub: https://github.com/maxsenges/mind-mate. Contribution ideas: learning stories, DNA deliberation, translations, evals, engine.
>
> **Open questions for this page.** Should the Mind-Mate become a playbook recipe in Next.Education? Which mission leads want to co-steward its worldview file?
