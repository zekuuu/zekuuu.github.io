---
project: cliniq
title: "CLINIQ"
order: 0
description: "CLINIQ replaces the paper records of a school clinic. It was made for Mendez Christian Academy, where one nurse and one computer look after about 900 students."
---

> CLINIQ is still in development and is not in use at the school yet. The screenshots and the sample data are made up. Never put real student records in the public repository.
{: .warning}

## What it does

| Part | What the clinic can do |
|---|---|
| Students and staff | Keep health records, find duplicates, and import the yearly lists |
| Visits | Log a visit with symptoms and a first-aid checklist |
| Incidents | Save the important facts of an emergency first, and complete the record later |
| Excuse letters | Write, review and print an A4 letter |
| Follow-ups | See who needs to come back, and when |
| Inventory | Track medicine, stock and expiry dates. Stock goes down when medicine is given. |
| Reports | Prepare four monthly reports for the principal |
| Backup and audit log | Check that backups work, and see who changed what |

<figure>
  <img src="/assets/img/cliniq/dashboard.webp" width="1600" height="1064" alt="The CLINIQ dashboard with sample data. It shows pending excuse letters, unfinished incidents, follow-ups, and counts of students, visits and incidents.">
  <figcaption>The nurse's dashboard with sample data. What needs attention comes first.</figcaption>
</figure>

## Who uses it

| Role | Person | Access |
|---|---|---|
| Staff | The school clinician | Runs the clinic and changes records |
| Admin | The principal | Reads reports and manages accounts |

## How it runs

The whole system runs on the clinic's own computer, at `http://localhost`. It is not on the internet or the school network. This keeps health records in the clinic and needs no new hardware.

The screens are React and TypeScript. The backend is Laravel with MariaDB, through XAMPP. The screens can also run alone on sample data, which is the fastest way to [try it](/docs/cliniq/run-it/).

<figure>
  <img src="/assets/img/cliniq/inventory.webp" width="1600" height="1148" loading="lazy" alt="The CLINIQ inventory with sample medicines. Expired, out of stock and nearly expired items are labeled.">
  <figcaption>The inventory marks what is expired, low or out of stock.</figcaption>
</figure>

## Read more

The repository has a full knowledge base with [requirements, design and decisions](https://github.com/zekuuu/cliniq/tree/main/CLINIQ-Knowledge-Base). For a number, such as how many tables or tests there are, use the [Facts sheet](https://github.com/zekuuu/cliniq/blob/main/CLINIQ-Knowledge-Base/00-Project-Core/Facts-Sheet.md). It is made from the code.

CLINIQ is a Software Engineering II project at Cavite State University, built with teammates.
