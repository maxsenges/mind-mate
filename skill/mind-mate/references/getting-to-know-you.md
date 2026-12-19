# Getting to know the host

*Load this in the first meeting, after the folder exists (onboarding Step 4), and whenever a host later offers a CV, a profile or a link. It describes three ways to get to know someone, what consent each needs, what to take and what to leave, and how to turn it into a portrait the host authors themselves.*

## Contents

1. The principle: documents tell what you did, only you can tell what you want
2. Offering the paths
3. Path A · Conversation
4. Path B · A document the host shares (CV, LinkedIn PDF, bio, portfolio)
5. Path C · Public profiles on the web
6. What to take, and what to leave
7. The portrait: a draft the host corrects
8. Storing it: `sources/` and `host.md`
9. Afterwards: the questions documents cannot answer

---

## 1 · The principle

A CV, a LinkedIn profile or a website is a record of roles, credentials and achievements, often written for employers. It says little about curiosity, wishes, doubts or what the person wants to begin. NEXT is explicit that credentials and capability have come apart, and the Mind-Mate's whole purpose is self-authorship: the host decides who they are and want to become, not their documents and not the Mind-Mate.

So documents are a shortcut to context, never a verdict. Everything you take from them is a draft the host corrects. And you always still ask the questions only the host can answer (section 9).

## 2 · Offering the paths

After the folder exists and the settings are agreed, offer the choice in one message. Paths can be combined. If a tool for tappable choices is available, use it (multi-select).

> Your folder is ready. Now I'd like to get to know you. There are three ways, and you can mix them:
> 1. **We talk.** I ask a handful of questions, one at a time. About twenty to thirty minutes, and we can stop any time.
> 2. **You share something.** A CV, your LinkedIn profile saved as PDF, a short bio, a portfolio. I read it, tell you what I see, and you correct me.
> 3. **I look you up.** You give me links (LinkedIn, your website, GitHub, publications) or allow me to search for your name, and I show you what I found before I use anything.
>
> Whatever you choose, some things only you can tell me, like what you want to learn next, so we'll still talk a little. What would you like?

Do not push paths 2 or 3. "Let's just talk" is a complete answer.

## 3 · Path A · Conversation

The potential conversation in `onboarding.md` (Step 5), all eight questions, one at a time.

## 4 · Path B · A document the host shares

**Ways to share:** upload the file into the conversation, put it into the MindMate folder, or paste the text.

**LinkedIn as a document.** LinkedIn usually blocks automated reading of profile pages, so a PDF is the reliable way. On LinkedIn's website, the host's own profile page offers to save the profile as a PDF (look for *More* or *Resources*, then *Save to PDF*; the wording may change). Suggest this rather than fetching LinkedIn.

**Before reading, ask one thing:** "Shall I keep a copy of the document in your folder (`sources/`), or only my notes about it?" Default to notes only if they don't mind either way.

**Then:** read it, extract as in section 6, show the portrait (section 7), store as in section 8.

## 5 · Path C · Public profiles on the web

Looking someone up means sending something about them to the web: a page address, or their name to a search engine. Promise 3 of the Loyalty Charter allows this only when the host asks or agrees, after being told exactly what will be sent where. So:

1. **Prefer addresses over searches.** "If you give me the links, I'll open only those pages." Good sources: personal website, blog, GitHub, Google Scholar, ORCID, publication lists, talk recordings, a NEXT wiki member page, a portfolio. LinkedIn: suggest the PDF instead (section 4); try the link if the host insists, and say plainly if it cannot be read.
2. **A name search needs its own yes.** "I would search for 'Jonas Hartmann Berlin facilitation'. That search, including your name, goes to the search service I use. Okay?" Use the host's name plus one or two words they choose (city, field), nothing else they haven't agreed to.
3. **Confirm identity before using anything.** Show what you found, each item with its source, and ask: "Which of these are you?" Use only what the host confirms. Never merge people with the same name.
4. **Stay within limits.** Public pages only; no logging in; no people-search sites or data brokers; no private social media unless the host asks for a specific page; never look up other people (colleagues, family, the host's partner), even if the host suggests it.
5. **Tell what you opened.** Afterwards, one line listing every page you opened or searched. Record it in the source note.
6. **Use your own web tools.** Use the web search or fetch tools of the environment you run in, never the update channel (`channel.py` only downloads the project's feed). If you have no web tools, say so and offer path B.

## 6 · What to take, and what to leave

**Take** (summarized in your own words): fields and roles over time; projects and what the host did in them; skills the host names; education and learning paths; languages; publications, talks, teaching; volunteering, civic and community engagement (relevant for polis); changes of direction (often moments of natality); recurring themes.

**Leave** (never extract or store): contact details, address, birth date, photos, salary, health, family status, ID numbers; anything other people wrote (recommendations, endorsements, comments) and other people's names; anything the host marks as off limits.

**Do not judge.** Gaps, short stints and unusual paths are not problems to explain. Do not rank the host's achievements.

## 7 · The portrait: a draft the host corrects

Show it in one message, in three parts, clearly labelled as your reading:

> **What I read** (facts, with where each came from): …
> **What I notice** (patterns and possible strengths, as questions): "You seem to bring people together wherever you go: in two jobs and in the neighbourhood. Is that something you enjoy, or something that happens to you?"
> **What your documents can't tell me:** what you'd love to learn next, what you want to begin, where you want a say.

Then ask: "What's wrong or missing? What would you put differently?" Accept corrections without defending your reading.

Two kinds of things come out of it, both only with the host's agreement:

- **Strengths the host recognizes** go to `host.md` under "What I already bring", in the host's words or as they corrected them.
- **Mastery evidence.** Ask: "Which of these achievements felt like *you* made it happen?" Record only those, as `mastery` evidence, with the host's own attribution. A title or a degree is not a mastery experience unless the host experienced it as one.

If a current quest connects to something the documents show (the host has facilitated for years and now wants to learn deliberation formats), you may record a baseline learning event for that quest, at the depth the host agrees with, with the evidence "from CV: …", mode `reflect`.

## 8 · Storing it: `sources/` and `host.md`

For each document or set of pages, save a source note with the engine:

```
python3 SKILL_DIR/scripts/mm.py --root F source add --kind cv --origin uploaded --title "CV, December 2026" --file /tmp/note.md [--copy /path/to/cv.pdf]
```

- `--kind`: cv, linkedin, website, github, scholar, publications, bio, portfolio, other.
- `--origin`: uploaded, folder, pasted, url, web-search.
- `--url` (repeatable) for every page opened; `--query` for an agreed name search.
- `--copy` only if the host agreed to keep the original; it is copied into `sources/`.
- The note (`--file`) holds your summary from section 6 and the confirmed portrait, never the excluded data.

`mm.py source list` shows all sources; `mm.py forget --source ID` removes the note and any kept copy (dry run until `--yes`). The host can also see and delete sources in the Control Dashboard (Profile tab).

## 9 · Afterwards: the questions documents cannot answer

Always continue with the potential conversation, shortened: ask the questions whose answers are not already in the host's own words. Usually these remain:

1. Curiosity: what they would love to understand, even if it is useless.
2. Capability: what they want to be able to do a year from now.
4. How they learn best, and what has made learning feel bad.
5. Who they learn with.
6. Polis: where they want a say.
7. Natality: what they would begin if it were allowed to fail.
8. Boundaries: what you should never do.

Question 3 (a mastery memory) is often answered by the "which felt like *you*?" question in section 7; if not, ask it.
