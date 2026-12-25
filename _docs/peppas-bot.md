---
project: peppas-bot
title: "Peppa’s Shoppe bot"
order: 0
description: "A Discord bot made for one server, Peppa's Shoppe. It helped with tickets, vouches, server logs and the messages the shop sent most."
---

> It was built for that server only, and I no longer update it. To run a bot of your own, use [Zen Bot](/docs/zen-bot/).

## What it did

| Part | Where in `commands/` |
|---|---|
| Ticket helper, with settings to turn it on and off | `setup/ticketHelper` |
| Vouches from buyers | `setup/vouchSystem` |
| Server logs | `setup/serverLogs` |
| Ready-made shop messages, such as prices, rules and payment | `setup/singleCommands` |
| Deleting many messages and changing the prefix | `admin` |

## Read the code

It uses Aoi.js 6. The bot starts in `index.js`, and `handler/` has the events, statuses and variables. It reads its token from `src/.env`, as `TOKEN`.

If you copy anything from it, remove the owner commands in `commands/owner` first. They can run code on the computer that hosts the bot.
