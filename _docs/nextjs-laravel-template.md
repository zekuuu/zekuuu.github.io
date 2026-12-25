---
project: nextjs-laravel-template
title: "Next.js + Laravel template"
order: 0
description: "A Next.js client and a Laravel API in one repository, started with one command. Sanctum is installed, and the login logic is left for you."
---

## What you need

Node.js with npm, PHP 8.3 or newer, and Composer.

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

None is chosen for you. In `server/.env`, set `DB_CONNECTION` to `mysql`, `pgsql` or `sqlite` and fill in the rest, then run `php artisan migrate` in `server/`.

## Routes that are ready

```text
GET   /api/v1/health
GET   /api/v1/user
POST  /api/v1/register
POST  /api/v1/login
POST  /api/v1/logout
```

The register, login and logout routes are placeholders. Write their logic in `server/app/Http/Controllers/Api/AuthController.php`.

## Where things go

| You want to change | Look in |
|---|---|
| Pages | `client/src/app` |
| How the client calls the API | `client/src/lib/api.ts` |
| API routes | `server/routes/api.php` |
| The shape of every answer | `server/app/Http/Responses/ApiResponse.php` |

## Add login with Sanctum

For login with cookies, the client asks for `/sanctum/csrf-cookie` before it signs in. The template does not do this yet. When you add it:

- set `SANCTUM_STATEFUL_DOMAINS=localhost:3000,127.0.0.1:3000`
- set `SESSION_DOMAIN=localhost`
- allow `http://localhost:3000` in the CORS settings
- turn on `withCredentials` in Axios

## Put it online

The client can go on Vercel. Laravel needs a host that runs PHP, such as Laravel Forge, Render, Railway or Fly.io. Change every localhost value to your real addresses, and set `NEXT_PUBLIC_API_URL` with `/api/v1` at the end.
