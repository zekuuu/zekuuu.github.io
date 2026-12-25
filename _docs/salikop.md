---
project: salikop
title: "Salikop"
order: 0
description: "Salikop puts campus organizations, memberships and events in one system, in place of paper sign-up sheets and scattered posts."
---

## What each person can do

| Role | Can do |
|---|---|
| Guest | Browse public events and organizations |
| Student | Register for events, see joined events, and edit a profile |
| Organization officer | Create events, manage members, review participants and check payments |
| Administrator | Manage users, organizations and events across the campus |

<figure>
  <img src="/assets/img/salikop/events.webp" width="1600" height="875" loading="lazy" alt="The Campus Events page in Salikop, with filters for date, category, organization, venue and type.">
  <figcaption>The list of events</figcaption>
</figure>

<figure>
  <img src="/assets/img/salikop/organizations.webp" width="1600" height="875" loading="lazy" alt="The Student Organizations page in Salikop, with tabs for academic, non-academic and religious groups.">
  <figcaption>The list of organizations</figcaption>
</figure>

## Run it

You need Node.js, PHP 8.3 or newer, Composer and MySQL.

```bash
git clone https://github.com/zekuuu/Centralized-Campus-Org-Event-Management.git
cd Centralized-Campus-Org-Event-Management
npm install
```

Copy `backend/.env.example` to `backend/.env` and add your database details. Then:

```bash
npm run setup
cd backend
php artisan migrate
cd ..
npm run dev
```

`npm run dev` starts the Next.js screens and the Laravel API together. The API is on port 8000.

## The team

Zean Kurt Balboa (lead developer), Kurt Oswill McCarver (lead frontend), Lawrence Rain Ibasco (database and documentation) and Raphael A. Reyes (testing and documentation).

It was made for DCIT 55, Advanced Database Management System, at Cavite State University. It is archived.
