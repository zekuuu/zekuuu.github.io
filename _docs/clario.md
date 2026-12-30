---
redirect_from: /docs/clario/
project: clario
title: "Clario"
order: 0
description: "Clario compares up to 10 spreadsheets in one session on your own Windows computer and lists every row that does not match. Use it to check supplier quotations against an approved request, or any list against another."
---
{%- assign p = site.data.projects | where: 'slug', page.project | first -%}{%- include release.html p=p -%}

> {% if release_pre %}Clario {{ release_version }} is a pre-release. {% elsif release_version %}The newest version is {{ release_version }}. {% endif %}It works on Windows only, and the setup file is not code-signed yet, so Windows shows a warning when you open it. [Installing Clario](/clario/install/) explains what to click.

## What it checks

You decide what "the same" means by adding rules. There are four kinds.

| Rule | What it finds |
|---|---|
| Compare values | A description, quantity, unit or price that differs between two files |
| Formula check | A total that is not what the numbers beside it make |
| Required field | A blank cell in a column that must be filled |
| Duplicate check | The same item listed twice |

## How a check goes

1. **Upload files.** Pick up to 10 spreadsheets. Clario works on a copy and never changes your originals.
2. **Row setup.** Confirm which row holds the column names and where the data starts.
3. **Comparison builder.** Say which columns go together and add your rules. Each comparison rule checks one file against another, so with three or more files, add a rule for every pair you want checked.
4. **Validation results.** Read the discrepancies. Each one shows both values with the different words marked, and the row in each file.
5. **Export report.** Save a PDF with the summary and every difference.

The [step by step guide](/clario/compare-files/) walks through one comparison.

<figure>
  <img src="/assets/img/clario/validation-results.webp" width="1600" height="900" alt="The results page in Clario. It counts 25 discrepancies and lists each one with its rule, severity, rows and both values. The words that differ are marked in yellow.">
  <figcaption>Clario found 25 discrepancies across 45 rows in two fictional spreadsheets. Each line shows the expected and actual values, with the difference in yellow.</figcaption>
</figure>

## Which files work

| What | Limit |
|---|---|
| File types | `.xlsx`, `.xls` and `.csv` |
| Files | 10 in one session |
| Size | 50 MB for one file, 105 MB for all files together |
| Sheet | 200,000 rows, 500 columns or 2 million cells |
| Workbook | 50 sheets, without macros |
| CSV | Separated by commas, semicolons or tabs, saved as UTF-8 or Windows-1252 |
| Numbers | Comma for thousands and a period for decimals, as in `1,250.50` |

If a sheet has formulas, open it in Excel, let it calculate, and save it before you compare. Clario reads the saved results and does not calculate them again.

## Where your data stays

Your spreadsheets are read and stored on your computer. Clario goes online only to look for new versions and download them, and you can turn that off. [Updates and your data](/clario/updates-and-data/) has the folder and what uninstalling keeps.
