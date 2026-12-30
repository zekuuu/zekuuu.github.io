---
redirect_from: /docs/nextjs-laravel-template/
project: nextjs-laravel-template
title: "Next.js + Laravel template"
order: 0
description: "A Next.js client and a Laravel API in one repository, started with one command. Sanctum is installed, and the login logic is left for you."
---

## What you need

Node.js with npm, PHP 8.4.1 or newer, and Composer. Next.js needs Node.js 20.9 or newer.

## Start a project

Click **Use this template** on GitHub and clone your new repository. Then, from its main folder:

```bash
npm install

cd client
npm install
cp .env.example .env.local

cd ../server
composer install
cp .env.example .env
php artisan key:generate

cd ..
npm run dev
```

The last command starts both parts.

| Part | Address | Folder |
|---|---|---|
| Next.js | `http://localhost:3000` | `client/` |
| Laravel | `http://localhost:8000` | `server/` |

To check the API, open `http://localhost:8000/api/v1/health`.

## Choose a database

None is chosen for you, and the template has no tables yet. In `server/.env`:

- **MySQL or PostgreSQL:** set `DB_CONNECTION` to `mysql` or `pgsql` and fill in the other `DB_` lines.
- **SQLite:** set `DB_CONNECTION` to `sqlite`, delete the line `DB_DATABASE=`, and make an empty file named `database.sqlite` in `server/database`.

Run `php artisan migrate` in `server/` to check the connection. "Nothing to migrate" means it works.

## Routes that are ready

```text
GET   /api/v1/health
GET   /api/v1/user
POST  /api/v1/register
POST  /api/v1/login
POST  /api/v1/logout
```

The register, login and logout routes are placeholders. [Add login](/nextjs-laravel-template/add-login/) fills them in. The [reference](/nextjs-laravel-template/reference/) shows what each one answers today.

## Where things go

| You want to change | Look in |
|---|---|
| Pages | `client/src/app` |
| How the client calls the API | `client/src/lib/api.ts` |
| API routes | `server/routes/api.php` |
| The shape of every answer | `server/app/Http/Responses/ApiResponse.php` |

## Put it online

The client can go on Vercel. Laravel needs a host that runs PHP, such as Laravel Forge, Render, Railway or Fly.io. Change every localhost value to your real addresses, and set `NEXT_PUBLIC_API_URL` with `/api/v1` at the end. Turn off `APP_DEBUG`, and set the other values in the [reference](/nextjs-laravel-template/reference/#settings-of-the-server).
