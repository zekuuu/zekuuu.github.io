---
project: clario
title: "Fix a problem in Clario"
nav: "Fix a problem"
order: 6
description: "What the messages in Clario mean, what to try, and what to send when you ask for help."
---

## Clario does not start

**"Clario's local service didn't start".** Click **Try again**. If it happens again, close Clario and open it once more. The first start after installing can take up to a minute.

**"Port 8766 may be in use".** Another program is using the connection Clario needs inside your computer. Close Clario, restart the computer, and open Clario first.

**The setup or the app was blocked.** An antivirus may stop a program that is not code-signed yet. [Check the download](/docs/clario/install/#check-the-download-first) before you allow it. Do not turn the antivirus off.

## A file is not accepted

| Message | What to do |
|---|---|
| Only .xlsx, .xls, and .csv files are accepted | Save the sheet as one of these types |
| Files must be between 1 byte and 50 MB | Split the file, or remove sheets and pictures you do not need |
| Macro-enabled workbooks are not supported | Save it as a normal `.xlsx` |
| Does not look like a valid file | The file has a password, or the name and the content are of different types. Open it in Excel, remove the password, and save it again. |
| The file may be corrupted | Open it in Excel, save a new copy, and add that one |
| Exceeds Clario's row, column or cell limit | Delete the empty rows and columns after your data, or split the sheet |
| The workbook contains too many worksheets | Keep 50 sheets or fewer |

## The check stops

**"Confirm the header row and first data row".** Open **Row setup** and confirm every source.

**"Invalid number value" or "Invalid currency value".** One cell in a number field cannot be read. The message has the file and row. [Numbers it can read](/docs/clario/rules/#numbers-it-can-read) shows the formats.

**"Preview is stale".** You changed the sheet or a row number. Click **Refresh preview**, then confirm again.

## The results look wrong

| You see | Likely reason |
|---|---|
| Almost every row is different | Rows are paired in the wrong way. Pair by item number. |
| "No matching row was found" | The item is only in one file, or its number is written in another way |
| Totals are blank or old | The file was not calculated. Open it in Excel, save it, and add it again. |
| Many small differences in text | Use **Similar text** |

## Updates

If no update is offered, look at **Include preview releases** in **Settings & updates**. While it is off, only stable releases are checked. The check needs the internet.

## Ask for help

Read [how to report a problem](/help/get-help/), and add these:

- the version, shown at the top of **Settings & updates**
- your Windows version, and whether you installed for **Only me** or **All Windows users**
- what you did, and the exact message
- the log, `backend.log`, in the folder `logs`. In **Settings & updates**, click **Open folder** beside **Local data folder** to find it.

> Do not send real spreadsheets. Make a small file with invented data that shows the same problem, and read the log before you send it.
{: .warning}
