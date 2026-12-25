---
project: dalisay
title: "Dalisay"
order: 0
description: "Dalisay is an automated faculty load and room scheduler. It keeps rooms, class sections, teaching loads and room requests in one place, so two classes do not end up in one room."
---

## What each person can do

| Role | Can do |
|---|---|
| Admin | Manage users, departments, courses, sections, rooms and load limits. Approve room requests, and read reports and the audit log. |
| Instructor | Browse rooms, send, cancel or release a room request, and see their schedule and load |
| Student | See their own class schedule |

Accounts are made by an admin. There is no public sign-up.

## How it is built

| Part | Folder | Built with |
|---|---|---|
| Screens | `app/` | Next.js |
| API | `backend/` | Laravel 13, with addresses that start with `/api/v1` |
| Data | `backend/database` | MySQL |

People sign in with email and password and get a Sanctum token. Every address on the API also checks the role.

## Before you run it

The repository does not have everything a new copy needs:

- Sending and approving a room request call two stored procedures, `sp_submit_room_request` and `sp_approve_request`. They are not in the code.
- The page for buildings reads a `buildings` table that no migration creates.
- "Forgot password" does not send an email.

You can read the code and run most screens, but room requests will fail until those procedures exist.

The [system documentation](https://github.com/kurtmccarver/Automated-Faculty-Load-Room-Scheduler/blob/main/SYSTEM_DOCUMENTATION.md) covers each table, route and flow.
