---
redirect_from: /docs/clario/updates-and-data/
project: clario
title: "Updates and your data"
nav: "Updates and data"
order: 5
description: "Where Clario keeps your sessions, how it updates, and what stays when you uninstall."
---

## Where sessions are kept

Everything is in one folder that belongs to your Windows account, even when Clario is installed for all users.

```text
%LOCALAPPDATA%\Clario\data
```

It holds your sessions, the working copies of your files, the PDFs and the logs. To back it up, close Clario and copy the whole folder.

## Update Clario

Clario updates itself. It looks for a new version when it opens and every 6 hours while it is open, downloads it in the background and checks its signature. An update keeps your folder, shortcuts and sessions.

| When the update is ready | What happens |
|---|---|
| You are on the first page, and installed it for **Only me** | Clario restarts by itself after 30 seconds. Click **Later** to wait until the next start. |
| You are working on something | It waits until you click **Restart now** |
| You installed it for **All Windows users** | It waits for your click, then Windows asks for permission |

The restart usually takes about a minute, and Clario then says whether the update worked. If the setup fails, Clario goes back to the version you had.

> **Restart now** loses fields and rules that you have not run yet. Run the check first. Saved sessions and reports are kept.
{: .warning}

The choices are in **Settings & updates**, in the sidebar:

- **Update automatically** is on. Turn it off to stop the checks and downloads. **Check now** still works.
- **Get early versions** is off. Turn it on to be offered test versions that are not final.

Versions 0.1.1 and 0.1.2 do not update by themselves. Open **Settings & updates** there and check for updates. That one time, the setup window opens.

## Coming from an early version

Versions from before the installer kept their data in `.clario` in your user folder. The first time you open the new version, it offers to copy that data, move it or start fresh. The old folder is removed only if you choose **Move here**.

## What uninstalling keeps

| You installed for | What happens to sessions |
|---|---|
| Only me | They stay, unless you tick the option to delete them |
| All Windows users | They always stay, for every account |
