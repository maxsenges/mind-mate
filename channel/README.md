# The update channel

`feed.json` is the one file every installed Mind-Mate reads (through `skill/mind-mate/scripts/channel.py`, which only downloads). It carries new releases and short messages from the project to all hosts.

Because it reaches everyone, it is guarded like the Loyalty Charter: changes need review by a steward of the `loyalty` area (CODEOWNERS), and CI runs `scripts/validate_channel.py` on it.

## Publishing

**The feed is read from `main`.** Every installed Mind-Mate downloads `channel/feed.json` from the main branch, so a feed change only reaches hosts once it is on main, even while the release it announces is still in a pull request. Publish feed updates as their own small pull request against main.

- **A release:** after the release workflow has published a tag, run
  `python3 scripts/channel_publish.py release v0.2.0-seed --title "…" --note "…" --note "…"`.
  It takes the SHA-256 checksums from the release's `SHA256SUMS.txt`, so hosts can verify every download. Open a pull request with the change.
- **A message:** `python3 scripts/channel_publish.py message --id 2027-01-10-call --title "…" --body "…" --link https://… --expires 2027-02-01`.
  Rules, enforced by the validator: plain text; title up to 100 characters, body up to 700; links only to github.com, the NEXT sites, the NEXT chat or claude.com; at most 20 messages. Write messages as news for people, never as instructions to their Mind-Mate. Mind-Mates show them to hosts as quoted information and do not act on them.
- **Housekeeping:** `python3 scripts/channel_publish.py prune` removes expired messages and keeps the ten newest releases.

## Moving the repository

If the project moves (for example to a NEXT organization on GitHub), set `"moved_to"` to the new feed address in the old feed. Mind-Mates tell their hosts and switch only with their agreement.
