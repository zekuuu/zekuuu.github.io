---
project: zen-bot
title: "Zen Bot commands"
nav: "Commands"
order: 1
description: "Every command, grouped by what you want to do, and the permission each group needs."
---

## Build and send embeds

| Command | What it does |
|---|---|
| `/embed create [name]` | Opens the builder with a live preview |
| `/embed save name:<name>` | Saves your latest draft as a template |
| `/embed list` | Lists the templates |
| `/embed preview name:<name>` | Shows a template without pinging anyone |
| `/embed send name:<name> channel:#channel` | Posts a template and remembers the message |
| `/embed duplicate from:<name> to:<name>` | Copies a template |
| `/embed info name:<name>` | Shows details. Also takes `message_id:<id>`. |
| `/embed delete name:<name>` | Asks first, then deletes the template |

## Change something you already posted

| Command | What it does |
|---|---|
| `/embed edit type:Template name:<name>` | Edits the template |
| `/embed edit type:Posted Message message_id:<id>` | Edits one message the bot sent |

Saving a template does not change messages you already sent from it. Edit each of those by its message ID.

## Watch a role

| Command | What it does |
|---|---|
| `/rolecount role:@Role` | Counts the people who have a role. Bots are not counted. |
| `/notify create` | Starts an alert for a role. [Role alerts](/docs/zen-bot/role-alerts/) has the details. |
| `/notifytest [id]` | Sends a sample alert and changes nothing |

## Check the server and the bot

| Command | What it does |
|---|---|
| `/checksync` | Lists channels whose permissions differ from their category, and which roles or users cause it |
| `/ping`, `/uptime` | Shows if the bot is healthy |
| `/help`, `/about` | Shows help |

`/checksync` and `/rolecount` need Manage Channels, Manage Server or Administrator. For `/checksync`, the bot must also be able to see the channels you want checked.

## Text above an embed

The builder has a **Content** section for normal message text. Use its selectors to add a role, a user or a channel without typing IDs. When the message is sent, only the roles and users you picked can be pinged. `@everyone` and `@here` never ping.

## Images

Give images as permanent web addresses. Links to files uploaded in Discord can expire, so the bot does not save them quietly as if they would last.

New drafts start with the color `#6E27E6` and the footer "Zentra Team". Change both in the builder if this is not for Zentra.
