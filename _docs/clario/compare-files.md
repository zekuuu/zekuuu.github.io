---
redirect_from: /docs/clario/compare-files/
project: clario
title: "Compare spreadsheets"
nav: "Compare files"
order: 2
description: "One full comparison, from your files to a PDF, with the choices that matter at each step."
---

The example here is an approved request checked against a supplier's quotation. Any two lists that share an item name or an item number work the same way.

## 1. Add your files

Click **Start validation** on the first page, then choose your files, up to 10 in one session. Clario suggests a session name, and you can change it. If one workbook has two useful sheets, you can add it as two sources in the comparison builder.

## 2. Confirm the rows

Clario guesses which row has the column names and where the items begin. Look at the preview before you accept it, because many quotations start with a logo, an address and a title.

- If the guess is wrong, click the correct row in the preview, then **Set selected as header** or **Set selected as first data**.
- Click **Confirm setup** for each file. When every source says **Confirmed**, continue.

<figure>
  <img src="/assets/img/clario/row-setup.webp" width="1600" height="900" alt="The row setup page. The header row is marked in blue and the first data row in yellow.">
  <figcaption>Row 5 has the column names. Row 6 names a section, so the first item is on row 7.</figcaption>
</figure>

## 3. Match the columns

In the **Comparison builder**, name each field you want to check and point it at its column in each file. The column letter is what counts, so it does not matter if one file says "Qty" and the other "Quantity".

In **Rows**, click any subtotals, grand totals or signatures to exclude them. In this example, that leaves 22 inventory rows and 23 supplier rows.

## 4. Add rules

For each rule, choose how Clario pairs the rows and how closely the values must match. **Build suggested rules** can make the first ones from your fields.

| Match rows by | Use it when |
|---|---|
| By item number field | Both files share a code or item number. This is the safest choice. |
| By exact text field | Item names are written the same in both files |
| By row order | Both files list the same items in the same order |

| How closely values must match | What passes |
|---|---|
| Exact | Only the same value |
| Same text, ignore capital letters | The same text, with any capitals or extra spaces |
| Similar text (ignore spacing and punctuation) | Text that differs only in capitals, spaces or punctuation, so "500 g," matches "500g" |
| Allow a small number difference | Numbers within the gap you allow |
| Allow a small amount difference | Amounts within the gap you allow |

[Rules and field types](/clario/rules/) explains every setting.

Clario does not guess at misspelled words. "Bond paper" and "Band paper" will be listed as different.

## 5. Read the results

Results are grouped by rule and marked high, medium or low. Each one shows both values, with the different words or numbers marked in yellow, and the row in each file. Search for an item, or show one severity at a time. If something looks wrong because of your setup, change the rule and click **Re-run validation**.

## 6. Save the report

Click **Export report**, then **Create PDF report**, for a PDF with the summary and every discrepancy. The [session](/clario/sessions-and-reports/) is saved too, so you can open it later.

## If something does not work

**A number is rejected.** It may use a comma for decimals or have text in the cell. Write it as `1,250.50` and save the file.

**Totals show as blank or old.** Open the file in Excel, let it calculate, save it, and add it again.

**Almost every row is different.** The rows are probably paired the wrong way. Check the pairing first, before the strictness.

There is more in [Fix a problem](/clario/fix-a-problem/).
