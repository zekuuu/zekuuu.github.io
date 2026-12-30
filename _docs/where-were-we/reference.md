---
redirect_from: /docs/where-were-we/reference/
project: where-were-we
title: "Commands, folders and settings"
nav: "Reference"
order: 1
description: "Every command of the kb tool, every folder and every setting of Where Were We, in one place to look things up."
---

## Commands

The tool is one file, and there is nothing to install. Run it from the main folder of your project. If your project is called My App:

```bash
node My-App-Knowledge-Base/07-AI-Agents/tools/kb.mjs where
```

On this page, `kb` is short for `node` and that path.

| Command | What it does |
|---|---|
| `kb where` | Shows the last three requests, the latest decisions, open items and old pages |
| `kb why path` | Shows the decisions and requests behind a file or folder |
| `kb find words` | Searches the pages and shows what each result is linked with |
| `kb links page` | Shows what a page links to, and what links back to it |
| `kb link` | Links new session logs to their decisions and pages. `kb link old` adds links to older logs. |
| `kb now` | Prints the real date and time, for logs |
| `kb log short-topic` | Makes a new session log |
| `kb adr Short title` | Makes the next decision record |
| `kb adrs` | Rebuilds the list of decisions |
| `kb facts` | Counts the facts again |
| `kb issues` | Counts the open items again |
| `kb refresh` | Runs `adrs`, `facts`, `issues` and `link` together |
| `kb sync-agents` | Copies `AGENTS.md` over `CLAUDE.md` |
| `kb check` | Checks everything and changes nothing |
| `kb version` | Shows the template version your project came from |
| `kb finish` | The last step of setup. It removes the setup file. |

`kb check` ends with an error when something fails, so you can use it in a Git hook or in CI.

> `kb sync-agents` replaces all of `CLAUDE.md`. Put your own rules in `AGENTS.md`, or they are lost.
{: .warning}

## Files

| Path | What it holds |
|---|---|
| `AGENTS.md` | The rules every agent follows |
| `CLAUDE.md` | The same rules, for Claude Code |
| `.claude/settings.json` | The reminders, and a list of common secret files Claude Code may not read |
| `.claude/skills/` | Six written procedures |
| `My-App-Knowledge-Base/` | The memory. Open this folder in Obsidian. |

## Folders you always get

| Folder | For |
|---|---|
| `00-Project-Core` | What the project is, and its facts |
| `01-Requirements` | What it must do |
| `02-Architecture` | How it is put together |
| `03-Design` | How it looks, and its screens |
| `04-Development` | How the work is done |
| `05-Testing` | How it is checked |
| `06-Decisions` | One record for each decision |
| `07-AI-Agents` | Your preferences, templates and the `kb` tool |
| `08-Logs` | Session logs, changelog and open items |
| `09-References` | The sources the project follows |

## Folders you can add

Setup recommends the ones that fit and numbers them from 10.

| For | Folders |
|---|---|
| Building | Security and Privacy, Deployment |
| Business | Brand, Products and Pricing, Clients, Operations, Marketing, Legal and Compliance, Finance |
| Knowledge | Project Documents, Planning, Research, Meetings, Content, User Guides and Support, Data and Analytics |

## Skills

| Skill | Use it to |
|---|---|
| `kb-fill-pages` | Fill in empty pages from a document or existing code |
| `kb-decision` | Record, change or reverse a decision |
| `kb-sync-docs` | Bring the pages back in line with the work |
| `kb-issues-audit` | Check which open items are really still open |
| `kb-feedback` | Turn a review or meeting into sorted work |
| `kb-handoff` | Write a prompt for another agent or a later session |

## Settings

They are in `07-AI-Agents/kb.config.json`.

| Name | What it is |
|---|---|
| `timezone` | The time zone of every timestamp, such as `Europe/Paris`. It starts as `Asia/Manila`. |
| `timezoneLabel` | The short name after the time. It starts as `PHT`. |
| `facts` | Things to count, each with a command. The commands run on your computer, so add only ones you trust. |
| `retired` | Words that must not appear as current any more |

## Watch a folder for old pages

A page is old when a file it names changed more than a day after its "Last checked" date. To watch whole folders, add a line under that date:

```markdown
**Covers:** `src/auth/`, `src/session/`
```

This needs a Git repository.
