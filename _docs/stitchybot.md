---
project: stitchybot
title: "StitchyBot"
order: 0
description: "A starter for Discord bots made with Aoi.js in 2022. It stays up for reference. For a new bot, use something current."
---

> This was written for Node.js 17 and Aoi.js 5.1. Both are old, and I no longer update it. For a bot you can run today, see [Zen Bot](/docs/zen-bot/).

## What is in it

`index.js` is the main file. The template has handlers for commands, variables, statuses and callbacks, and Lavalink for music.

## Run it

1. Copy the code and install its packages.
2. Set `TOKEN` to your bot token. On Replit, add it under Secrets.
3. Run `node index.js`.

## Turn on the command handler

It starts switched off. In `index.js`, remove the `/*` and `*/` around it. Commands are read from `./commands/`. To use another folder, change the path here:

```js
loader.load(bot.cmd, './commands/')
```
