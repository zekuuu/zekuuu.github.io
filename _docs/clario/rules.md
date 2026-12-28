---
project: clario
title: "Rules and field types"
nav: "Rules and fields"
order: 3
description: "What each rule, field type and strictness setting does in Clario, with the cases that can surprise you."
---

## Rule types

| Rule | You choose | It reports |
|---|---|---|
| Compare two fields | The trusted field, the field to check, how rows are paired and how strict it is | Different values, and rows that have no partner in the other file |
| Formula check | Two fields, an operation and the result field, all from one source | A result that is not what the two values make. It can add, subtract, multiply or divide. |
| Required field check | One field | Rows where it is blank |
| Duplicate check | One field | Every row whose value appears more than once |

You can turn a rule off without deleting it. A rule that is off is saved but skipped.

## Field types

The type decides how Clario reads a column.

| Type | How it is read |
|---|---|
| Text | Repeated spaces and line breaks become one space. Capitals are ignored unless you turn off **Ignore case**. |
| Number, Currency | As a number. See the formats below. |
| Date | As text. `2026-01-05` and `Jan 5, 2026` are different. |
| Boolean | `true`, `yes`, `y`, `1` and `checked` are true. Any other text is false. |
| Raw value | Exactly as it is in the file |

## Numbers it can read

| In the cell | Read as |
|---|---|
| `1,250.50` | 1250.50 |
| `(500)` | -500 |
| `12%` | 0.12 |
| `PHP 100`, `₱100`, `$100`, `USD 100` | 100 |

`1.250,50` and `100 pcs` are not numbers. If a selected row has one in a number field, the check stops and names the file and row. Correct the cell, or change the field to text.

> Clario removes the currency sign and does not convert. `USD 100` and `PHP 100` count as equal, so do not compare prices in different currencies.
{: .warning}

## How strict it is

| Setting | What passes |
|---|---|
| Exact | Only the same value |
| Exact text, ignore case | The same text, with any capitals or extra spaces |
| Similar text | The same letters and numbers, with any capitals, spaces or punctuation |
| Numeric tolerance | Numbers within the gap you type |
| Currency tolerance | Amounts within the gap you type |

A tolerance rule needs a gap. When Clario suggests rules, it uses 0.01 for currency fields.

## Severity

You set each rule to high, medium or low. It changes the order and the filter in the results, not what the rule finds. High comes first.

## Cases that can surprise you

- **Rows are paired in order.** This is the default of a new rule. If one file has an extra row, every row after it is compared with the wrong one. Pair by item number when both files have one.
- **An item number appears twice.** The first one is paired with the first one in the other file, the second with the second.
- **Two blank cells in a duplicate check.** They count as the same value and are reported. Leave out rows where the field is blank.
- **A formula without rounding.** 3 divided by 7 has many decimals. Use a tolerance for results that were rounded in the sheet.
