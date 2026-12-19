# How to Install Your Mind-Mate

*A step-by-step setup guide · Mind-Mate {{VERSION}} · about fifteen minutes*

Your Mind-Mate is a learning companion that belongs to you. It remembers by writing plain-text files into a folder on your own computer, so the setup has two parts: you give Claude the Mind-Mate skill, and you give the Mind-Mate a folder to live in. Follow the steps in order. If something looks different from what is described here, the troubleshooting section at the end covers the common cases.

---

## What you received

A folder called **Mind-Mate** with:

- `mind-mate.zip` is the skill. Do not unzip it; you upload it as it is.
- *How to Install Your Mind-Mate* is this guide, as PDF and as Markdown.

## What you need

- A paid Claude plan and the latest **Claude Desktop** app (for Claude Cowork), from claude.com/download. This is the recommended way: the Mind-Mate works directly in a folder on your computer.
- Or **Claude Code**, if you are comfortable with a terminal (see "Other ways to run it" below).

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

1. Your Mind-Mate introduces itself and tells you four honest things: the worldview it holds (NEXT), its biases, what it remembers and where, and where its thinking happens.
2. It asks where to create its files and three settings: language, whether to keep full transcripts, and how often it may invite you to the NEXT community (off, gentle or active).
3. It creates its files in your folder. Claude may ask your permission to write there; allow it.
4. It has a conversation with you about what you want to learn, become and begin. This can take half an hour or stretch over several sessions.
5. It ends with one small first step that you choose.

---

## How to work with your Mind-Mate, day to day

**Always work inside the project.** A conversation started outside the project does not have your folder, and your Mind-Mate will not remember you there.

**Say when you are done.** "That's it for today" or "save" starts the closing ritual: your takeaway, your next step, a short list of what you learned (which you can correct), and the transcript saved to your folder.

**Call a stance directly** when you know what you need:

- *"Midwife, help me think this through."* For ideas, books, questions of meaning.
- *"Coach, let's practise."* For practical skills.
- *"Lab partner, let's make this an experiment."* To test something in the real world.
- *"Weaver, who could I do this with?"* For peers, community and having a say.
- *"Mirror, how am I doing?"* For an honest look at your progress.

**Change the settings any time,** in plain words: *"Please turn the NEXT invitations off"*, *"Only keep summaries from now on"*, *"Forget everything about the theme X"*. Your Mind-Mate always shows you what it would delete and waits for your yes.

**Open your folder.** It is yours. `README.md` inside explains what lives where. `learning/themes.md` shows your themes, `efficacy/evidence.md` collects proof of what you have achieved.

**Use your Control Dashboard.** Double-click `dashboard.html` in your MindMate folder. In Chrome, Edge or Brave, click *Open my Mind-Mate folder*, choose the MindMate folder and allow editing: now you can browse and change your settings, conversations, learning themes, experiments and evidence. Firefox and Safari can browse it read-only. The dashboard runs only on your computer and cannot connect to the internet.

**Updates and messages.** Once a day your Mind-Mate checks the project's public news. When there is a new version or a message from the community, it tells you in a line, and you decide: install, skip, or later. Installing in Cowork means uploading one file it prepares for you in `updates/`. If you prefer, switch the news off: *"Please turn the update channel off."*

---

## Other ways to run it

**Claude Code.** Unzip `mind-mate.zip` into `~/.claude/skills/` (so that `~/.claude/skills/mind-mate/SKILL.md` exists). Create your folder (`mkdir ~/MindMate`), start `claude` inside it, and say hello. Python 3.9 or newer must be installed.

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
Its memory is: everything stays in your folder, and it never sends or posts anything. Its only internet access is downloading the project's public news (which you can switch off). Its thinking is not entirely local: it runs on Claude, so your conversations are processed by Anthropic under your account's settings. The Mind-Mate will say this honestly whenever you ask.

**A new version came out.**
Your Mind-Mate tells you and asks what you'd like. If you say install, it prepares the verified file in your folder's `updates/`; upload it the same way as in step 2 (replacing the old one), then start a new conversation. Your folder is backed up first and never loses anything in an update.

**The dashboard shows "read-only".**
Your browser can't edit local folders. Open `dashboard.html` in Chrome, Edge or Brave instead, or ask your Mind-Mate to make the change.

**I want to keep a copy of everything.**
Ask your Mind-Mate to export your folder, or simply copy the folder.

---

## What your Mind-Mate is, in one line

A companion that helps you learn by doing it yourself, remembers only what you can read, and keeps inviting you to begin things, with others, in the world.

*Mind-Mate {{VERSION}} · peer-produced by the NEXT community · text CC BY-SA 4.0, code Apache-2.0 · contribute at https://github.com/maxsenges/mind-mate*
