---
redirect_from: /docs/clario/fix-a-problem/
project: clario
title: "Fix a problem in Clario"
nav: "Fix a problem"
order: 6
description: "What the messages in Clario mean, what to try, and what to send when you ask for help."
---

## Clario does not start

**"This is taking longer than usual".** Wait. Your antivirus may be checking Clario, which can happen after installing or updating. Clario opens by itself when it is ready.

**"Clario could not start properly. Another program may be getting in the way."** Close Clario and open it again. If it happens again, restart the computer and open Clario first.

**"Clario stopped responding".** Close it and open it again. Your saved sessions are kept.

**The setup or the app was blocked.** An antivirus may stop a program that is not code-signed yet. [Check the download](/clario/install/#check-the-download-first) before you allow it. Do not turn the antivirus off.

## A file is not accepted

| Message | What to do |
|---|---|
| Only .xlsx, .xls, and .csv files are accepted | Save the sheet as one of these types |
| Files cannot be empty or larger than 50 MB | Split the file, or remove sheets and pictures you do not need |
| Files with macros are not supported | Save it as a normal `.xlsx` |
| Does not look like a valid file | The file has a password, or the name and the content are of different types. Open it in Excel, remove the password, and save it again. |
| The file may be corrupted | Open it in Excel, save a new copy, and add that one |
| This sheet has too many rows, or is too large | Delete the empty rows and columns after your data, or split the sheet |
| This file has too many sheets | Keep 50 sheets or fewer |

## The check stops

**"Confirm the header row and first data row".** Open **Row setup** and confirm every source.

**"Invalid number value" or "Invalid currency value".** One cell in a number field cannot be read. The message has the file and row. [Numbers it can read](/clario/rules/#numbers-it-can-read) shows the formats.

**"The preview is out of date".** You changed the sheet or a row number. Click **Refresh preview**, then confirm again.

## The results look wrong

| You see | Likely reason |
|---|---|
| Almost every row is different | Rows are paired in the wrong way. Pair by item number. |
| "No matching row was found" | The item is only in one file, or its number is written in another way |
| Totals are blank or old | The file was not calculated. Open it in Excel, save it, and add it again. |
| Many small differences in text | Use **Similar text (ignore spacing and punctuation)** |

## Updates

If no update is offered, open **Settings & updates** and click **Check now**. The check needs the internet. Test versions are offered only while **Get early versions** is on.

**"The update did not finish".** Your current version still works. Open **Settings & updates** and try again.

## Ask for help

Read [how to report a problem](/help/get-help/), and add these:

- the version, shown at the top of **Settings & updates**
- your Windows version, and whether you installed for **Only me** or **All Windows users**
- what you did, and the exact message
- the log, `backend.log`, in the folder `logs`. In **Settings & updates**, click **Open folder** beside **Your data folder** to find it.

> Do not send real spreadsheets. Make a small file with invented data that shows the same problem, and read the log before you send it.
{: .warning}
