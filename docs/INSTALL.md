# How to Install Your Mind-Mate

*A step-by-step setup guide · Mind-Mate {{VERSION}} · about fifteen minutes*

Your Mind-Mate is a learning companion that belongs to you. It remembers by writing plain-text files into a folder on your own computer, so the setup has two parts: you give Claude the Mind-Mate skill, and you give the Mind-Mate a folder to live in. Follow the steps in order. If something looks different from what is described here, the troubleshooting section at the end covers the common cases.

> **New in version 0.2:** a **Control Dashboard** to see and change everything your Mind-Mate remembers, right in your browser; an **update channel** that tells you about new versions and community news, while every update stays your decision; and in the first meeting, a choice of **how your Mind-Mate gets to know you**: by talking, from a CV or LinkedIn profile you share, or from your public profiles. All three are explained below. Already using version 0.1? Jump to *Upgrading from version 0.1*.

---

## What you received

A folder called **Mind-Mate** with:

- `mind-mate.zip` is the skill. Do not unzip it; you upload it as it is.
- *How to Install Your Mind-Mate* is this guide, as PDF and as Markdown.

## What you need

- A paid Claude plan and the latest **Claude Desktop** app (for Claude Cowork), from claude.com/download. This is the recommended way: the Mind-Mate works directly in a folder on your computer.
- Or **Claude Code**, if you are comfortable with a terminal (see "Other ways to run it" below).
- For the Control Dashboard: a web browser. **Chrome, Edge or Brave** can edit; Firefox and Safari can only browse.

In the web or mobile chat alone, the Mind-Mate still works, but it cannot keep a folder on your computer. It then hands you a memory file to download after each session ("travel mode").

---

## Step 1 · Unzip the package

Double-click the package you downloaded.

- **On a Mac:** it unzips into a folder called `Mind-Mate`.
- **On Windows:** right-click, choose "Extract All", then "Extract".

Inside you see `mind-mate.zip` and this guide.

## Step 2 · Add the skill to Claude

1. Open Claude (desktop app or claude.ai) and find **Plugins** in the left sidebar. In some accounts this page is still called **Customize**, with a **Skills** tab.
2. Click **Add**, then **Upload plugin** (it also accepts skill zips).
3. Choose `mind-mate.zip` from the Mind-Mate folder.
4. Check that **mind-mate** now appears in your list and is switched on.

If you are on a Team or Enterprise plan and cannot upload, your organization's owner may need to allow skills and plugins.

## Step 3 · Create your Mind-Mate folder

Create a new, empty folder for your Mind-Mate's memory, for example `Documents/MindMate`. Keep it just for this. Everything your Mind-Mate remembers will be written here, as files you can open with any text editor.

Tip: put it somewhere your normal backup covers.

## Step 4 · Create a Cowork project on that folder

A project keeps the folder and the instructions together for every session.

1. Open the **Claude Desktop** app.
2. Find **Projects** in the left sidebar and click **+**.
3. Choose **Use an existing folder** and select your `MindMate` folder.
4. Name the project **Mind-Mate** (or anything you like).
5. In the project's **instructions**, paste the text below. Replace the language if you prefer another one.

> You are my Mind-Mate. In every conversation in this project, use the mind-mate skill. This project's folder is my Mind-Mate folder: keep all of your memory there, exactly as the skill describes, and nowhere else. Begin each conversation by reading my brief and then ask me one question. Speak with me in English.

6. Click **Create**.

## Step 5 · Your first meeting

Open a new conversation **inside the project** and say hello, for example:

- *"Hi Mind-Mate, let's get started."*
- *"Hallo Mind-Mate, lass uns anfangen."*

The first meeting goes like this:

1. Your Mind-Mate introduces itself and tells you five honest things: the worldview it holds (NEXT), its biases, what it remembers and where, where its thinking happens, and that it checks the project's public news once a day (sending nothing about you).
2. It asks where to create its files and a few settings: language, whether to keep full transcripts, how often it may invite you to the NEXT community (off, gentle or active), and whether the news check stays on.
3. It creates its files in your folder. Claude may ask your permission to write there; allow it.
4. It asks how you'd like it to get to know you, and you choose (or combine): **talk**, **share a document** such as your CV or LinkedIn profile, or let it **look up your public profiles**. Whatever you choose, it still asks you what only you can tell it: what you want to learn, become and begin. This can take half an hour or stretch over several sessions. More in *Getting to know you* below.
5. It ends with one small first step that you choose, and shows you your folder, including `dashboard.html`, your Control Dashboard.

---

## How to work with your Mind-Mate, day to day

**Always work inside the project.** A conversation started outside the project does not have your folder, and your Mind-Mate will not remember you there.

**Saving happens by itself.** Your Mind-Mate saves your conversation every few messages, so nothing is lost if you simply close the window. What it noticed about your learning is saved as *provisional*; next time it asks you in one line whether it got it right. If you like a proper ending, say *"That's it for today"*: you get the closing ritual (your takeaway, your next step, a short list of what you learned to confirm). Don't want auto-save? Say *"Please turn auto-save off."*

**Call a stance directly** when you know what you need:

- *"Midwife, help me think this through."* For ideas, books, questions of meaning.
- *"Coach, let's practise."* For practical skills.
- *"Lab partner, let's make this an experiment."* To test something in the real world.
- *"Weaver, who could I do this with?"* For peers, community and having a say.
- *"Mirror, how am I doing?"* For an honest look at your progress.

**Change the settings any time,** in plain words: *"Please turn the NEXT invitations off"*, *"Only keep summaries from now on"*, *"Forget everything about the theme X"*. Your Mind-Mate always shows you what it would delete and waits for your yes.

**Open your folder.** It is yours. `README.md` inside explains what lives where. `learning/themes.md` shows your themes, `efficacy/evidence.md` collects proof of what you have achieved.

**See and change everything yourself** in the Control Dashboard, and **decide about updates** when your Mind-Mate mentions one. Both follow next.

---

## Getting to know you

After the first part of the first meeting (what your Mind-Mate believes, what it remembers, your settings), it turns to you and offers three ways to get to know you. You can combine them.

**1 · Talk.** It asks a handful of questions, one at a time: what you'd love to understand, what you want to be able to do, a moment you made something happen, how and with whom you learn, where you want a say, what you'd begin if it were allowed to fail.

**2 · Share a document.** A CV, a short bio, a portfolio, or your LinkedIn profile. For LinkedIn, saving your profile as a PDF works best, because LinkedIn usually blocks automated reading of its pages: on LinkedIn's website, open your own profile and look for **More** (or **Resources**), then **Save to PDF**. Upload the file into the conversation or put it into your MindMate folder. Your Mind-Mate asks whether to keep a copy in your folder or only its notes.

**3 · Let it look you up.** Give it links to your own pages (website, GitHub, publications, talks, your NEXT member page) and it opens only those. If you'd rather it searched for your name, it first tells you exactly what it would search for, because that search, including your name, goes to the search service it uses, and it waits for your yes. It shows you everything it found and uses only what you confirm is really you. It never looks up other people.

**What happens with it.** Your Mind-Mate shows you what it read, what it noticed, and what your documents can't tell it, as a draft for you to correct. It never takes contact details, your birth date, photos or anything other people wrote about you (such as recommendations). Strengths you recognize go into your profile (`host.md`, "What I already bring"); its notes on each source go into the `sources` folder in your MindMate folder. You can delete a source any time, in the dashboard's *Profile & compass* tab or by asking *"Forget my CV."*

A CV tells what you have done, never who you want to become. That's why a short conversation always follows.

---

## Your Control Dashboard

The dashboard is a page in your MindMate folder, `dashboard.html`, that shows everything your Mind-Mate remembers and lets you change it. It runs only on your computer. Its built-in security rule forbids it any connection to the internet, so nothing you see or change there can leave your device.

### Open it

1. Open your MindMate folder and double-click **`dashboard.html`**. It opens in your web browser.
2. If it opened in Safari or Firefox, you can browse but not edit. To edit, right-click the file, choose **Open With**, and pick **Chrome**, **Edge** or **Brave**.
3. Click **Open my Mind-Mate folder** and select your **MindMate** folder (the one containing `dashboard.html`).
4. Your browser asks whether the page may view the folder, and then whether it may save changes. Allow both. Browsers ask again after you close them; that is normal.

Want to look around first? Click **Explore with sample data**: a made-up host, nothing is saved.

### What you can do there

| Tab | What you can see and change |
|---|---|
| **Overview** | your last session and next step, what is alive now, your balance across head, heart, hand and polis, how much of the work you did yourself (agency), open experiments, drafts waiting for you, news |
| **Settings** | your name, language, NEXT invitations (off, gentle, active), transcripts (full, summary, off), auto-save, the update channel (on, off) and which releases you hear about |
| **Profile & compass** | edit `host.md` (who you are, in your words) and `compass.md` (why you learn, your current quests); see and forget the sources you shared (CV, profiles) |
| **Conversations** | search and read every session (auto-saved ones are marked); correct a title, summary, next step or the transcript; delete a conversation (this also removes what was recorded in it) |
| **Learning** | all your themes with depth, heat and agency; correct or confirm the scores of any learning event (provisional ones are marked); log learning you did on your own; rename a theme; forget a theme |
| **Experiments** | your action-learning experiments: update status and results, start a new one |
| **Evidence** | your proof of what you can do: correct, delete or add entries |
| **Commons** | your notes on NEXT and your contributions; decide about outbox drafts (pending, given, withdrawn) |
| **Updates** | the version you run, available updates (with *Remind me in a week* and *Skip this version*), and messages from the project |

### Good to know

- Your Mind-Mate sees your changes in the next session and refreshes its summary files automatically.
- If your Mind-Mate wrote to a file after you opened the dashboard, the dashboard refuses to overwrite it and asks you to reload. Nothing gets lost by accident.
- Deleting is permanent. Before big clean-ups, ask your Mind-Mate to export a backup of your folder.
- You can always also just ask your Mind-Mate to change something.

---

## Updates and messages

Your Mind-Mate is connected to the project that makes it, in one direction: it can hear from the project, and nothing about you goes back.

### What happens

- At most once a day, at the start of a session, your Mind-Mate downloads the project's public news file from GitHub. It lists new versions and short messages from the community (an invitation to a call, a new question to discuss).
- That download sends **nothing about you**: no name, no identifier, no usage data, nothing from your folder. Like any visit to a website, GitHub sees your internet address and the time.
- When there is something new, your Mind-Mate tells you in one line, usually after you've started talking or at the end of the session. Messages are shown as what they are, news from the community; your Mind-Mate never takes instructions from them.

### You decide about every update

When a new version is available, you choose:

- **Install.** Your Mind-Mate first makes a backup of your folder, then downloads the new version and checks that it is exactly the published file (checksum).
- **Skip this version.** You won't hear about it again.
- **Later.** It reminds you in a week.

You can also make these choices in the dashboard's **Updates** tab.

### Installing an update in Claude Cowork

Claude doesn't let a skill replace itself in Cowork, so installing takes one upload:

1. Say *"Yes, install it."* Your Mind-Mate backs up your folder and puts the verified file into your folder's **`updates`** subfolder (for example `mind-mate-v0.3.0-seed.zip`).
2. In Claude, open **Plugins**, click **Add**, then **Upload plugin**, and choose that file. Replace the old mind-mate when asked.
3. Start a new conversation inside your project. Your Mind-Mate now runs the new version and updates its files if needed, without deleting anything.

In Claude Code, your Mind-Mate installs the update itself after your yes, with a backup of the old version.

### Your settings

- *"Please turn the update channel off"* (or on), or use the dashboard's Settings tab.
- *"Only tell me about stable releases."* Otherwise you also hear about *seed* versions: early test versions for people who like to try new things first.
- *"Don't show me messages from the project"* keeps update notices but hides community messages.

---

## Upgrading from version 0.1

If you installed the Mind-Mate before version 0.2, it doesn't have the update channel yet, so this one time you update by hand:

1. Download the new package (`MindMate_Package.zip`) from the releases page, https://github.com/maxsenges/mind-mate/releases, and unzip it.
2. In Claude, open **Plugins**, click **Add**, then **Upload plugin**, choose the new `mind-mate.zip`, and replace the old version.
3. Start a new conversation in your Mind-Mate project.

Your folder upgrades itself on first use: nothing is deleted, `dashboard.html` appears, and your Mind-Mate asks you once whether you want the update channel switched on. It fetches nothing until you have said yes. From then on, future updates come to you through the channel.

---

## Other ways to run it

**Claude Code.** Unzip `mind-mate.zip` into `~/.claude/skills/` (so that `~/.claude/skills/mind-mate/SKILL.md` exists). Create your folder (`mkdir ~/MindMate`), start `claude` inside it, and say hello. Python 3.9 or newer must be installed. Then ask: *"Set up auto-save for Claude Code."* Your Mind-Mate adds a small hook to your folder's settings, so Claude Code itself saves the complete transcript after every reply, at no extra cost. Start Claude Code from your MindMate folder; if it asks you to review the new hook, approve it.

**Web or mobile chat (travel mode).** Upload the skill as in step 2 and make sure code execution and file creation are turned on in your settings. At the end of each session, your Mind-Mate gives you a memory pack (a zip) to download. Next time, upload the latest pack at the start. When you move to Claude Cowork later, unzip your latest pack and use it as your Mind-Mate folder.

---

## Troubleshooting

**It answers like normal Claude and doesn't seem to know me.**
You are probably in a conversation outside the project, or the skill is switched off. Start a new conversation from inside the project, and check that mind-mate is enabled on the Plugins page.

**It says it can't find its folder.**
Check that the project uses your MindMate folder (project settings), and that you allowed Claude to work in it.

**It wants to write files and Claude asks for permission.**
That's expected: the Mind-Mate's memory is files. Allow it for your MindMate folder.

**I want it to stop inviting me to the NEXT community.**
Say so. It sets the invitations to off and only mentions NEXT when you ask.

**Is what I tell it private?**
Its memory is: everything stays in your folder, and it never sends or posts anything. Its only internet access is downloading the project's public news (which you can switch off), and that download sends nothing about you. The Control Dashboard cannot connect to the internet at all. Its thinking is not entirely local: it runs on Claude, so your conversations are processed by Anthropic under your account's settings. The Mind-Mate will say this honestly whenever you ask.

**A new version came out.**
Your Mind-Mate tells you and asks what you'd like. If you say install, it prepares the verified file in your folder's `updates/`; upload it the same way as in step 2 (replacing the old one), then start a new conversation. Your folder is backed up first and never loses anything in an update.

**The dashboard shows "read-only".**
Your browser can't edit local folders. Open `dashboard.html` in Chrome, Edge or Brave instead (right-click the file, Open With), or ask your Mind-Mate to make the change.

**I closed the window without saying goodbye. Is the conversation lost?**
No. Your Mind-Mate saved it every few messages. Next time it shows you what it noted and asks whether it's right.

**My Mind-Mate can't read my LinkedIn page.**
LinkedIn usually blocks automated reading. Save your profile as a PDF (on your profile: More or Resources, then Save to PDF) and share the file instead.

**I shared my CV and want it gone.**
Say *"Forget my CV,"* or open the dashboard's *Profile & compass* tab and click *Forget this source*. This deletes the notes and any kept copy. Strengths you confirmed stay in your profile until you remove them there.

**I can't find `dashboard.html` in my folder.**
It appears the first time a session runs with version 0.2 or newer. You can also ask: *"Please put the dashboard into my folder."*

**The dashboard says a file changed and asks me to reload.**
Your Mind-Mate wrote to that file after you opened the dashboard. Click **Reload** and make your change again.

**My Mind-Mate mentioned an update I don't want.**
Say *"Skip it."* You won't hear about that version again. You can also turn the update channel off entirely.

**Is an update safe to install?**
Your Mind-Mate only downloads from the project's GitHub releases, checks every file against its published checksum, backs up your folder first, and never installs without your yes. Updates never delete your memory.

**I want to keep a copy of everything.**
Ask your Mind-Mate to export your folder, or simply copy the folder.

---

## What your Mind-Mate is, in one line

A companion that helps you learn by doing it yourself, remembers only what you can read, and keeps inviting you to begin things, with others, in the world.

*Mind-Mate {{VERSION}} · peer-produced by the NEXT community · text CC BY-SA 4.0, code Apache-2.0 · contribute at https://github.com/maxsenges/mind-mate*
