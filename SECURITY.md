# Security and privacy issues

Please report security problems privately, using GitHub's **Report a vulnerability** (Security tab) on this repository, not in a public issue.

In scope, and treated as security issues:

- Anything that could make the Mind-Mate send, expose or leak a host's data, or let someone else read it.
- Code inside the skill that can reach the network or start other programs (the loyalty lint should catch this; tell us if it doesn't).
- Instructions in the skill that could lead the Mind-Mate to store data outside the host's folder, delete without confirmation, or post on the host's behalf.
- Prompt-injection paths: content in files, web pages or community posts that could make the Mind-Mate act against its host.

Out of scope: how the model provider processes conversations (that is governed by the provider's terms and the host's account settings, and is stated openly in the Loyalty Charter).

We aim to acknowledge reports within a week. Fixes for loyalty or privacy issues may be released outside the usual ten-day Park window, with an explanation afterwards.
