---
project: clario
title: "Updates and your data"
nav: "Updates and data"
order: 3
description: "Where Clario keeps your sessions, how it updates, and what stays when you uninstall."
---

## Where sessions are kept

Everything is in one folder that belongs to your Windows account, even when Clario is installed for all users.

```text
%LOCALAPPDATA%\Clario\data
```

It holds your sessions, the working copies of your files, the PDFs and the logs. To back it up, close Clario and copy the whole folder.

## Update Clario

Open **Settings & updates** in the sidebar and check for a new version. Two options are off until you turn them on: checking at startup, and including preview releases.

Nothing downloads or installs by itself. Clario checks the signature of an update before it installs it, and an update keeps your folder, shortcuts and sessions.

## Coming from an early version

Versions from before the installer kept their data in `.clario` in your user folder. The first time you open the new version, it offers to copy that data, move it or start fresh. The old folder is removed only if you choose **Move here**.

## What uninstalling keeps

| You installed for | What happens to sessions |
|---|---|
| Only me | They stay, unless you tick the option to delete them |
| All Windows users | They always stay, for every account |
