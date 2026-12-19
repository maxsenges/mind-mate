#!/usr/bin/env bash
# One-command setup of the Mind-Mate repository on GitHub.
#
#   scripts/bootstrap_github.sh OWNER [REPO] [STEWARD_ONE] [STEWARD_TWO]
#
# OWNER is your GitHub user or organization (for example next-society), REPO defaults
# to mind-mate, the stewards are GitHub handles (rule of two). Safe to re-run.
# Needs: git, python3 and the GitHub CLI (https://cli.github.com), logged in.
set -euo pipefail

OWNER="${1:-}"; REPO="${2:-mind-mate}"; S1="${3:-}"; S2="${4:-}"
if [ -z "$OWNER" ]; then
  echo "usage: scripts/bootstrap_github.sh OWNER [REPO] [STEWARD_ONE] [STEWARD_TWO]"; exit 1
fi
cd "$(dirname "$0")/.."
FULL="$OWNER/$REPO"

need() { command -v "$1" >/dev/null 2>&1 || { echo "Please install $1: $2"; exit 1; }; }
need git "https://git-scm.com"
need python3 "https://www.python.org"
need gh "https://cli.github.com"
gh auth status >/dev/null 2>&1 || gh auth login
git config user.name >/dev/null && git config user.email >/dev/null || {
  echo "Set your git identity first: git config --global user.name 'Your Name'; git config --global user.email you@example.org"; exit 1; }

echo "1/8 Filling in owner, repository and stewards"
# shellcheck disable=SC2086
python3 scripts/set_placeholders.py --owner "$OWNER" --repo "$REPO" --stewards $S1 $S2

echo "2/8 Running the tests"
python3 -m unittest discover -s tests >/dev/null

echo "3/8 First commit"
[ -d .git ] || git init -q -b main
git add -A
git diff --cached --quiet || git commit -q -m "Mind-Mate v$(cat VERSION): first seed (Jungle)"

echo "4/8 Repository github.com/$FULL"
if gh repo view "$FULL" >/dev/null 2>&1; then
  git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/$FULL.git"
  git push -u origin main
else
  gh repo create "$FULL" --public --source=. --remote=origin --push \
    --description "Mind-Mate: a loyal, host-owned learning companion (Claude skill), peer-produced by the NEXT community"
fi

echo "5/8 Settings: discussions on, topics, private vulnerability reporting"
gh repo edit "$FULL" --enable-discussions --enable-issues --enable-wiki=false \
  --add-topic claude-skill --add-topic learning --add-topic self-efficacy --add-topic bildung \
  --add-topic local-first --add-topic peer-production --add-topic next-society >/dev/null
gh api -X PUT "repos/$FULL/private-vulnerability-reporting" >/dev/null 2>&1 || \
  echo "   (could not enable private vulnerability reporting; do it under Settings > Code security)"

echo "6/8 Labels (Jungle, Garden, Park and areas)"
label() { gh label create "$1" --repo "$FULL" --color "$2" --description "$3" --force >/dev/null; }
label jungle            7bb661 "Jungle: new and open, anyone can plant"
label garden            2f6f5e "Garden: adopted by a steward, being tended"
label park              1d4e89 "Park: part of a release"
label dna               8e5ea2 "Character, worldview, stances, rubrics"
label loyalty           b60205 "Touches the Loyalty Charter: needs a Loyalty review"
label governance        5319e7 "How we work and decide"
label deliberation      d4c5f9 "An open question to deliberate"
label engine            0e8a16 "Memory engine and data model"
label evals             fbca04 "Behaviour tests"
label docs              0075ca "Documentation and install guide"
label repository        bfd4f2 "CI, releases and repository settings"
label i18n              c5def5 "Languages and translation"
label learning-story    f9d0c4 "A host's anonymized experience"
label mission:education c2e0c6 "Relates to Next.Education"
label mission:economy   c2e0c6 "Relates to Next.Economy"
label mission:democracy c2e0c6 "Relates to Next.Democracy"
label mission:research  c2e0c6 "Relates to the research mission"
label "good first issue" 7057ff "A good way to start contributing"
label "help wanted"     008672 "Stewards would love help here"
label bug               d73a4a "Something is broken"

echo "7/8 Seeding conversation starters"
if [ -z "$(gh issue list --repo "$FULL" --label deliberation --state all --limit 1 --json number --jq '.[].number')" ]; then
  python3 - "$FULL" <<'PY'
import json, re, subprocess, sys
full = sys.argv[1]
text = open("docs/DELIBERATION.md", encoding="utf-8").read()
issues = []
for m in re.finditer(r"\*\*(\d+) · (.+?)\*\* (.+)", text):
    issues.append((f"Deliberation {m.group(1)}: {m.group(2).rstrip('.')}",
                   m.group(3) + "\n\nHow we deliberate: docs/DELIBERATION.md. Steelman first, then the better argument.",
                   ["deliberation", "dna", "jungle"]))
issues += [
  ("Translate the install guide into German", "Create docs/INSTALL.de.md from docs/INSTALL.md and add it to the package in scripts/build.py.", ["good first issue", "docs", "i18n"]),
  ("Write three new eval cases from invented learning stories", "See CONTRIBUTING.md, section Behaviour tests. Each case: prompt.md, case.yaml, graders/.", ["good first issue", "evals"]),
  ("Engine: `mm.py theme rename` to rename or merge themes with history", "Keep the ledger append-only in spirit: record a rename event, regenerate views.", ["good first issue", "engine"]),
  ("Claude Code: save transcripts automatically at session end", "Roadmap v0.2. Explore a session hook that writes the transcript into the host folder via mm.py. Must keep every Loyalty promise.", ["help wanted", "engine"]),
  ("Expose mm.py as a local MCP server", "Roadmap v0.4: any MCP client and a local open model could use the same folder. Standard library first; any dependency needs a Loyalty review.", ["help wanted", "engine", "loyalty"]),
  ("Requirements for an optional end-to-end encrypted sync", "Roadmap v0.5. Gather requirements and threat model before any code. Host-held keys, server cannot read, off by default.", ["deliberation", "loyalty"]),
]
for title, body, labels in issues:
    cmd = ["gh", "issue", "create", "--repo", full, "--title", title, "--body", body]
    for l in labels:
        cmd += ["--label", l]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
print(f"   created {len(issues)} issues")
PY
else
  echo "   already seeded, skipping"
fi

echo "8/8 Branch protection on main (rule of two: one review by a code owner, CI green)"
gh api -X PUT "repos/$FULL/branches/main/protection" --input - >/dev/null <<'JSON' || \
  echo "   (could not set branch protection; set it under Settings > Branches)"
{
  "required_status_checks": {"strict": true, "contexts": ["checks"]},
  "enforce_admins": false,
  "required_pull_request_reviews": {"required_approving_review_count": 1, "require_code_owner_reviews": true, "dismiss_stale_reviews": true},
  "restrictions": null
}
JSON

cat <<MSG

Done: https://github.com/$FULL

Next, by hand (GitHub has no API for these):
  1. Discussions > categories: create "Jungle", "DNA deliberation", "Learning stories", "Park proposals".
  2. Post and pin the welcome discussion (text in docs/GITHUB_SETUP.md).
  3. Invite your co-steward(s) with write access (Settings > Collaborators).
  4. Announce in the NEXT chat (draft in docs/GITHUB_SETUP.md).
  5. When the first Park window has passed:  git tag v$(cat VERSION) && git push origin v$(cat VERSION)
MSG
if [ -z "$S2" ]; then
  echo "Note: only one steward set. Until a second steward exists, admins can merge without review (enforce_admins is off)."
fi
