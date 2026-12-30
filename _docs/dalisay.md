---
redirect_from: /docs/dalisay/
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

## What does not work

- **Sending and approving a room request.** Both need a stored procedure in the database, `sp_submit_room_request` and `sp_approve_request`. The code calls them, but they are not in the repository.
- **The schedule page of the admin.** It fails as soon as there is a booking to show. The same schedule appears under reports.
- **Forgot password.** It does not send an email. An admin can set a new password.
- **Departments, courses and sections.** The API can manage them, but there are no screens for it.

Everything else in the table above answered when it was tried with the sample data. [Run it](/dalisay/run-it/) has the steps.

The [system documentation](https://github.com/kurtmccarver/Automated-Faculty-Load-Room-Scheduler/blob/main/SYSTEM_DOCUMENTATION.md) covers each table, route and flow.
