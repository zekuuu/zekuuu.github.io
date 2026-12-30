---
redirect_from: /docs/where-were-we/
project: where-were-we
title: "Where Were We"
order: 0
description: "A template that gives your project one memory for all your AI agents. Rules, decisions and logs live as plain Markdown in your repository, so the next session knows what the last one did, even in a different agent."
---
{%- assign p = site.data.projects | where: 'slug', page.project | first -%}{%- include release.html p=p -%}

> {% if release_version %}This is version {{ release_version }}. {% endif %}The folders, the commands and the format of the logs stay the same until version 2.0.

## What it does

An AI agent keeps its own notes, and another agent cannot read them. This template puts the memory in the project instead. Every agent reads the same rules and decisions before it works, and writes down what it did after.

- **Ask where you left off.** One command shows the last requests, the latest decisions and what is still open.
- **Ask why a file is the way it is.** Another command shows the decisions and requests behind it.
- **Follow the links.** Decisions, logs and pages link to each other. A search shows the pages about a subject and what each one is linked with.
- **Find old pages.** A check lists pages that are older than the files they describe, missing logs and broken links.

It is Markdown and one script. Nothing runs in the background, there is no database, and the script sends nothing over the internet. You can read the pages in [Obsidian](https://obsidian.md), on GitHub or in any text editor.

## What you need

- [Git](https://git-scm.com)
- [Node.js](https://nodejs.org) 20 or newer
- An AI agent that can run commands, such as Claude Code, Codex or Grok Build, which was called Cursor

Obsidian is optional.

## Set it up

> Keep the repository of your project private. The logs quote what you ask your agents, word for word.
{: .warning}

Open your project in your agent, new or existing, and paste this:

```text
Set up https://github.com/zekuuu/where-were-we here. Follow its SETUP.md, keep my files.
```

1. Your agent gets the template and reads the files you already have. It asks what the project is if it cannot tell.
2. You confirm the name, the folders and the settings once.
3. If you gave it a full document, or the project already has code, it fills in the pages those cover. From only an idea, it leaves the pages empty.
4. It logs the setup, checks it, and removes the setup file.

Then start a new session, so the agent loads the finished rules.

To begin with a new repository instead, [create one from the template](https://github.com/new?template_name=where-were-we&template_owner=zekuuu), choose **Private**, open it in your agent and say "Read SETUP.md and do it from start to end."

## Use it every day

Work as you always do. The agent reads the memory first, asks what is unclear, does the work, and writes a log.

| You want to | Say to your agent |
|---|---|
| Go on where you stopped | "Where were we?" |
| Know why something is there | "Why is this file like this?" |
| Keep a decision | "Drop dark mode, and record why" |
| Fill in empty pages | "Fill in the pages from this", with your document |
| Move to another agent | Open the project there and ask "Where were we?" |

You can also run [the commands](/where-were-we/reference/#commands) yourself.

## Which agents it works with

| Agent | Reads the rules | Reminders |
|---|---|---|
| Claude Code | By itself | Yes |
| GitHub Copilot | By itself | No |
| Codex, Grok Build (was Cursor), Devin Desktop (was Windsurf) and others that read `AGENTS.md` | By itself | No |
| Gemini CLI | After [one setting](https://geminicli.com/cli/gemini-md/) | No |
| Any other agent that can open your files | Say "Read AGENTS.md first" | No |

A reminder shows Claude Code where you left off when a session starts, and sends it back once if it changed files without a log. The other agents have only the written rules to follow.

## What it does not do

- It does not make an agent smarter, and it does not start or connect agents.
- It uses more tokens, because the agent reads the rules and writes logs.
- It records requests, decisions and reasons, not every step.
- It cannot tell that a page is wrong, only that a file named on it changed later.
- For a small script that you will not come back to, it is too much.

## Update it

Your project does not change when the template does. To bring in a newer version, say this to your agent:

```text
Update this knowledge base from its template. Follow "Updating from the template"
in the 07-AI-Agents README, and keep my pages, logs and rules.
```

What changed is in the [changelog](https://github.com/zekuuu/where-were-we/blob/main/CHANGELOG.md).

## Use the template freely

You can reuse the template in public or private projects under MIT No Attribution (MIT-0). Credit is optional. Setup removes the template license so you can choose a license for your project.

The logo, showcase videos and other files in `template-assets/` have separate [terms and credits](https://github.com/zekuuu/where-were-we/blob/main/template-assets/NOTICE.md). Setup leaves those files out of your project.
