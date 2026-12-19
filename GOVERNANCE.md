# Governance

The Mind-Mate is a project of the NEXT community. This document applies the [NEXT Charter](https://next.ieb.net/s/society/doc/charter-10MqvgbAhQ) (v0.3, November 2026) to a software repository. Where this document and the Charter disagree, the Charter wins, with one exception: nothing here or in the Charter may weaken the promises of the [Loyalty Charter](skill/mind-mate/references/loyalty.md) without the Loyalty review described below. Hosts' trust cannot depend on a vote they never took part in.

## Principles (from the NEXT Charter)

- **Rough consensus and running code.** Broad agreement and working solutions over long theoretical debates or full consensus. A prototype, a test case or a transcript (invented or anonymized) is the best argument.
- **Stewardship through contribution.** Influence is earned through visible, high-quality contributions.
- **Subsidiarity.** Decisions are made as locally as possible, by the people active in that area.
- **Transparency by default.** Discussions, decisions and their reasons are public in issues, discussions and pull requests.

## Place within NEXT

The Mind-Mate is a tool of the cross-cutting *Tech* area (the open-source AI toolkit) and serves Mission 1, Next.Education: human-potential development, with AI as a scaffold for agency. Its stewards act like Area Leads for this repository and bring cross-cutting questions to the NEXT Monthly Leads Meeting.

## Roles

| Role | In this repository |
|---|---|
| **Contributor** | anyone who opens an issue, comments, proposes a pull request, shares a learning story, runs evals |
| **Co-Author** | a contributor who takes responsibility for specific files (for example a translation or a reference file), reviews suggestions there and keeps them current |
| **Steward** | the two people responsible for an area (rule of two). They adopt Jungle items into the Garden, review and merge, propose Park releases, and invite and support contributors. Listed in [CODEOWNERS](.github/CODEOWNERS). |
| **Maintainer** | stewards with repository admin rights, needed for settings and releases; ideally the two stewards of the `repository` area |

**Rule of two.** Every area has exactly two stewards: they give clear ownership and cover for each other. A pull request is reviewed by a steward of the area who is not its author. Until an area has its second steward, the initiator of the project serves as interim second steward, as the NEXT Charter provides for missions.

**Areas:** `engine` (scripts, data model), `dna` (SKILL.md, stances, worldview, rubrics, templates), `loyalty` (Loyalty Charter, privacy, security), `docs` (install guide, documentation, translations), `evals` (behaviour tests), `repository` (CI, releases, governance).

**Succession.** If you want to hand over your role, help find your successor and announce it in Discussions.

## How we decide

1. **Locally first.** Stewards decide about their area; co-authors about their files.
2. **Everyday changes** pass with one review by the other steward and green CI (lazy consensus).
3. **DNA changes** start with a *DNA deliberation* issue that states the better argument, the strongest counter-argument, the effect on hosts, and an eval case. A steward of `dna` adopts or declines it with reasons.
4. **Loyalty review** (anything touching the Loyalty Charter, privacy, network access, dependencies, cloud, sharing, or governance documents): label `loyalty`, open for comment for ten working days, then decided by consent of both `loyalty` stewards and no well-founded objection from any other steward. A change that weakens a promise must say so in its title.
5. **Park (release).** Proposed in the *Park proposals* discussion with the changelog; tagged if nobody raises a well-founded objection within ten working days.
6. **No consent?** If an objection cannot be resolved within two rounds, the question goes to the NEXT Monthly Leads Meeting, where the Charter's rules apply (consent, then two-thirds majority of the Leads).

A *well-founded objection* explains how the proposal would harm hosts, the project or NEXT, or contradicts the Loyalty Charter, and ideally proposes an alternative. Preference alone is not an objection; it is a contribution to the discussion.

## Changing this document

Proposed openly as a pull request with the `loyalty` and `governance` labels, ten working days of comment, decided by consent of all stewards; otherwise as in step 6.
