---
redirect_from: /docs/where-were-we/fix-a-problem/
project: where-were-we
title: "Fix a problem in Where Were We"
nav: "Fix a problem"
order: 2
description: "The messages you are most likely to see from Where Were We and its kb tool, and what to do about each one."
---

On this page, `kb` is short for `node` and [the path of the tool](/where-were-we/reference/#commands).

## Setup does not work

**"This knowledge base is not set up yet."** `SETUP.md` is still in the project. Say to your agent: "Read SETUP.md and do it from start to end."

**"Could not rename Knowledge-Base".** Another program has the folder open. Close Obsidian and your editor, then run setup again. Nothing was changed.

**"There is no optional folder".** A folder name is misspelled. The message lists the names you can use.

**"Unknown time zone".** Use a full name, such as `Europe/Paris`.

**"This knowledge base is already set up."** Setup runs only once. To get a newer version, [update it](/where-were-we/#update-it) instead.

**A hook error in Claude Code right after setup.** The open session still looks for the old folder name. Start a new session.

**`node` is not known, or it is older than 20.** Install [Node.js](https://nodejs.org) 20 or newer and open a new terminal.

## The agent does not use the memory

**It does not read the rules.** Say "Read AGENTS.md first". Gemini CLI needs [one setting](https://geminicli.com/cli/gemini-md/) to do it by itself.

**It forgets to write a log.** Only Claude Code gets a reminder. With another agent, ask for the log, or run `kb check` before you commit.

**No reminder in Claude Code.** Approve the hooks of the project when it asks, then start a new session.

## `kb check` says FAIL

| Message | What to do |
|---|---|
| "uncommitted work has a session log" | Files changed and nothing was logged. Run `kb log short-topic` and fill it in. |
| "every change is in a changelog" | Add the row that `kb log` printed to the top of the table in `08-Logs/Changelog.md` |
| "AGENTS.md and CLAUDE.md match" | Edit `AGENTS.md`, then run `kb sync-agents` |
| "old session logs are unchanged" | Put the old log back, and write the correction in a new one |
| "Links" is empty | Run `kb link` |
| "issue counts are current", "counted facts are current" | Run `kb refresh` |
| "choose one Status" | The log or decision still has all the choices. Keep one. |
| "that date is a Tuesday", "is in the future" | The time was made up. Use the one from `kb now`. |
| "missing" and a file name | A link goes to a page that does not exist. Correct the link. |
| "no secret files are tracked by Git" | See the warning below |

> If a secret file was pushed, replace the key first, at the service it belongs to. Taking the file out of the project does not help, because the history keeps it.
{: .warning}

A line that begins with NOTE is not a failure. It lists pages that are still empty, older than the work, or not linked with any other page.

## A command does not do what you expect

**"No session log or decision names" your file.** The file is older than the memory, or was changed without a log. Before you delete something that looks odd, find out why it is there.

**`kb why` finds too little.** It reads "Files Modified" in the logs. Write full paths there, such as `src/settings.js`.

**"already exists. Choose another name."** There is a log with that topic today. Use another topic.

**"is missing. Put it back."** The tool writes its lists between two marks in the page, and one was deleted. Get the page back from Git.

**"Unknown command".** Run `kb help` for the list.

## It still does not work

[Open an issue](https://github.com/zekuuu/where-were-we/issues) with the exact message and what `kb version` prints. Everyone can read it, so leave out your logs and anything private.
