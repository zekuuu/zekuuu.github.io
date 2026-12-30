---
redirect_from: /docs/clario/install/
project: clario
title: "Install Clario on Windows"
nav: "Install"
order: 1
description: "Download the setup, get past the Windows warning, and open Clario for the first time."
---
{%- assign p = site.data.projects | where: 'slug', page.project | first -%}{%- include release.html p=p -%}

## Before you start

You need a 64-bit Windows computer. {% if release_mb %}The setup is about {{ release_mb }} MB. {% endif %}If your computer does not have Microsoft WebView2, the setup needs the internet once to add it.

## Install it

1. Download [{{ release_file }}]({{ release_url }}).
2. Open the file. Windows may say **Windows protected your PC**, because the setup is not code-signed yet. Click **More info**, then **Run anyway**.
3. Choose **Only me** or **All Windows users**. Windows may ask for permission.
4. Pick the folder and the shortcuts you want, then finish.

The first start can take up to a minute while Clario starts the part that reads your files. A startup screen stays open while it does.

## Check the download first

Every release comes with a `.sha256` file. To be sure your download was not changed, run this in PowerShell and compare the result with the text in that file.

```powershell
Get-FileHash .\{{ release_file }} -Algorithm SHA256
```

The files are on the [release page]({{ release_page }}).

## Install it without clicking

For setting up several computers, the installer has a silent mode. It uses the normal folder for the choice you make.

```bat
{{ release_file }} /S /CurrentUser
{{ release_file }} /S /AllUsers
```

## Remove it

Open **Uninstall** from the Start menu, or `uninstall.exe` in the folder where Clario is installed. Your saved sessions stay unless you tick the option to delete them. That option appears only when Clario was installed for one user.
