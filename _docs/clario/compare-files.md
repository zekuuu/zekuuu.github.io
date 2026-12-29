---
project: clario
title: "Compare spreadsheets"
nav: "Compare files"
order: 2
description: "One full comparison, from your files to a PDF, with the choices that matter at each step."
---

The example here is an approved request checked against a supplier's quotation. Any two lists that share an item name or an item number work the same way.

## 1. Add your files

Click **Start validation** on the first page, then choose your files, up to 10 in one session. If one workbook has two useful sheets, you can add it as two sources.

## 2. Confirm the rows

Clario guesses which row has the column names and where the items begin. Look at the preview before you accept it, because many quotations start with a logo, an address and a title.

- If the guess is wrong, choose the correct row in the preview and set it as the header.
- Untick rows that are not items, such as subtotals and signatures.
- When every source says **Confirmed**, continue.

<figure>
  <img src="/assets/img/clario/row-setup.webp" width="1600" height="833" alt="The row setup page. The header row is marked in blue and the first data row in yellow.">
  <figcaption>The header row is blue. The first row of data is yellow.</figcaption>
</figure>

## 3. Match the columns

In the **Comparison builder**, name each field you want to check and point it at its column in each file. The column letter is what counts, so it does not matter if one file says "Qty" and the other "Quantity".

## 4. Add rules

For each rule, choose how Clario pairs the rows and how strict it is.

| Pair rows by | Use it when |
|---|---|
| Item number | Both files share a code or item number. This is the safest choice. |
| Exact text | Item names are written the same in both files |
| Several fields | One column alone is not unique |
| Row order | Both files list the same items in the same order |

| Strictness | What passes |
|---|---|
| Exact | Only the same characters |
| Exact text, ignore case | The same text, with any capitals or extra spaces |
| Similar text | Text that differs only in capitals, spaces or punctuation, so "500 g," matches "500g" |
| Numeric tolerance | Numbers within the gap you allow |
| Currency tolerance | Amounts within the gap you allow |

[Rules and field types](/docs/clario/rules/) explains every setting.

Clario does not guess at misspelled words. "Bond paper" and "Band paper" will be listed as different.

## 5. Read the results

Results are grouped by rule and marked high, medium or low. Each one shows both values and where they are. Search for an item, or show one severity at a time. If something looks wrong because of your setup, change the rule and run it again.

## 6. Save the report

Click **Export report** for a PDF with the summary and every difference. The [session](/docs/clario/sessions-and-reports/) is saved too, so you can open it later.

## If something does not work

**A number is rejected.** It may use a comma for decimals or have text in the cell. Write it as `1,250.50` and save the file.

**Totals show as blank or old.** Open the file in Excel, let it calculate, save it, and add it again.

**Almost every row is different.** The rows are probably paired the wrong way. Check the pairing first, before the strictness.

There is more in [Fix a problem](/docs/clario/fix-a-problem/).
