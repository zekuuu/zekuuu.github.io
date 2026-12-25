---
project: zen-bot
title: "Role alerts"
nav: "Role alerts"
order: 2
description: "Get a message when a role is 20, 10 and 5 people away from a target, and when it is full."
---

## Create an alert

```text
/notify create role:@Members target:100 channel:#updates ping:@You
```

With a target of 100, the bot posts at 80, 90, 95 and 100 people. The distances are always 20, 10, 5 and 0. With a target of 500, that is 480, 490, 495 and 500.

> **The target is also a limit.** If a new member gets the role and the count goes over the target, the bot removes that role from the new member and posts a note about it. Do not set an alert on a role that people must keep.
{: .warning}

## Manage alerts

| Command | What it does |
|---|---|
| `/notify list` | Lists every alert |
| `/notify view id:<id>` | Shows one alert and the current count |
| `/notify edit id:<id>` | Changes the role, target, channel or ping. Progress stays. |
| `/notify disable id:<id>` | Pauses it. Use `enable` to start again. |
| `/notify reset id:<id>` | Clears the progress so every step can be sent again |
| `/notify delete id:<id>` | Removes it |

## Good to know

- Each step is sent once, even after a restart. If people leave and the count drops, nothing repeats until you use `reset`.
- The bot waits five seconds after someone joins, so other bots can finish giving roles.
- It checks only when someone joins. If you give a role to an existing member, use `/rolecount` to see the new number.
- Bots are never counted.

## The count is wrong or nothing is sent

1. Turn on **Server Members Intent** in the Discord Developer Portal and restart the bot.
2. Run `/notifytest` to check that it can post in the channel.
3. To let it remove a role, give it Manage Roles and place its own role above that one.
