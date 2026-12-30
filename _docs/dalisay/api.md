---
redirect_from: /docs/dalisay/api/
project: dalisay
title: "The Dalisay API"
nav: "API"
order: 2
description: "The addresses of the Dalisay API for each role, how to sign in to it, and the shape of its answers."
---

Every address begins with `/api/v1`. On your own computer the first part is `http://localhost:8000`.

## Sign in

Send the email and password to `/login`. The answer has a token in `data.token`. Send it with every other request:

```text
Accept: application/json
Authorization: Bearer your_token
```

`POST /auth/logout` ends that token.

## The shape of an answer

```json
{ "success": true, "message": "Rooms fetched.", "data": [] }
```

A long list also has `meta`, with the total and the page. When something is wrong, `success` is `false` and `errors` can say which field.

| Code | Meaning |
|---|---|
| 401 | Not signed in, or a wrong email or password |
| 403 | The account is turned off, or the role may not do this |
| 404 | It does not exist |
| 422 | A field is missing or not allowed |

## Everyone who is signed in

| Method | Address | For |
|---|---|---|
| GET | `/auth/me` | Who you are |
| GET, PATCH | `/profile` | See and change your profile |
| POST | `/change-password` | Change your password |
| GET | `/notifications` | Your notifications |
| PATCH | `/notifications/{id}/read`, `/notifications/read-all` | Mark one or all as read |

## Admin

These begin with `/admin`.

| Address | Can |
|---|---|
| `/dashboard` | Read the totals |
| `/users` | List, add, change, turn off and on, reset a password |
| `/departments` | List, add, change, delete |
| `/courses` | List and add |
| `/sections` | List, add, change, delete, and manage their students |
| `/rooms`, `/room-types`, `/buildings` | Manage rooms, and list types and buildings |
| `/requests` | List, approve and reject room requests |
| `/schedule` | List the schedule, and release a booking |
| `/faculty-load` | List, add and change load limits |
| `/reports` | Read the schedule and load reports |
| `/audit-log` | Read who changed what |

## Instructor

| Address | Can |
|---|---|
| `/instructor/dashboard` | Read the overview |
| `/instructor/rooms` | Look for a room |
| `/instructor/schedule` | See their schedule |
| `/instructor/faculty-load` | See their load |
| `/requests` | List, send, cancel and release their room requests |

## Student

| Address | Can |
|---|---|
| `/student/dashboard` | Read the overview |
| `/student/schedule` | See their class schedule |

Some of these are listed but fail. See [what does not work](/dalisay/#what-does-not-work).
