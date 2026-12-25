---
project: zen-bot
title: "Zen Bot"
order: 0
description: "Zen Bot is a Discord bot you run yourself. It builds and edits embeds with a live preview, saves them as templates, and tells you when a role is close to a target."
---

## What you need

- Node.js 20 or newer
- A Discord account that can add a bot to your server

## Set it up

### 1. Make the bot in Discord

1. Open the [Discord Developer Portal](https://discord.com/developers/applications) and create an application.
2. Add a bot user and copy its token. Treat the token like a password.
3. Copy the application ID.
4. Turn on **Server Members Intent** if you want role counts and role alerts.
5. Invite the bot with the `bot` and `applications.commands` scopes. It needs View Channel, Send Messages, Embed Links and Read Message History. Add Manage Roles only if you use the role limit in [role alerts](/docs/zen-bot/role-alerts/).

### 2. Get the code

```bash
git clone https://github.com/zekuuu/zen-bot.git
cd zen-bot
npm install
```

### 3. Add your keys

Copy `.env.example` to `.env` and fill it in.

```ini
DISCORD_TOKEN=
CLIENT_ID=
GUILD_ID=
DATABASE_PATH=
```

| Name | What to put |
|---|---|
| `DISCORD_TOKEN` | The bot token |
| `CLIENT_ID` | The application ID |
| `GUILD_ID` | Your server ID. Commands then show up quickly while you test. |
| `DATABASE_PATH` | Leave empty to use `data/bot.sqlite` |

Never commit `.env` or share it.

### 4. Start it

```bash
npm start
```

The bot sends its commands to Discord every time it starts. In your server, type `/ping` to check that it answers, then `/embed create` to make your first embed.

## What works while the bot is off

Messages it already posted stay up, and their link buttons keep working, because they are normal Discord links. Commands, the builder, role counts and role alerts need the bot to be running.

## Keep your data

Templates, sent messages and role alerts are in one SQLite file. Copy `data/bot.sqlite` to back it up. If you delete it or change `DATABASE_PATH`, the bot starts empty.
