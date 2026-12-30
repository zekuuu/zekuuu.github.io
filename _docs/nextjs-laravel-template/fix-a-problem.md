---
redirect_from: /docs/nextjs-laravel-template/fix-a-problem/
project: nextjs-laravel-template
title: "Fix a problem in the Laravel template"
nav: "Fix a problem"
order: 3
description: "The errors you are most likely to meet with the Next.js and Laravel template, and what to change."
---

## Installing

**"Your lock file does not contain a compatible set of packages".** Your PHP is older than 8.4.1, which the packages in `composer.lock` need. Check it with `php -v` and install a newer PHP. If you must stay on PHP 8.3, run `composer update` in `server/`. It picks older packages and changes the lock file.

**"Failed to open vendor/autoload.php".** The packages are not installed. Run `composer install` in `server/` and read its message.

**"No application encryption key has been specified".** Run `php artisan key:generate` in `server/`.

## The database

**"Database connection [] not configured".** `DB_CONNECTION` in `server/.env` is empty. [Choose a database](/nextjs-laravel-template/#choose-a-database).

**"Unable to open database file".** With SQLite, delete the line `DB_DATABASE=` from `server/.env`, and make an empty file named `database.sqlite` in `server/database`.

**"Nothing to migrate".** This is right. The template has no tables yet. [Add login](/nextjs-laravel-template/add-login/) makes the first one.

## The client cannot reach the API

1. Open `http://localhost:8000/api/v1/health`. If it does not answer, the server is not running.
2. If the browser console says CORS, the address of the client is not in `CORS_ALLOWED_ORIGINS`. The port counts too: 3000 and 3001 are different.
3. Restart the part whose `.env` you changed.

## Login

| You get | Why |
|---|---|
| 501 | The route is still a placeholder |
| 419, "CSRF token mismatch" | The client did not ask for `/sanctum/csrf-cookie` first, or it does not send cookies |
| 401 after a good login | The page is open at `127.0.0.1` and the cookie is for `localhost`, or the client is not in `SANCTUM_STATEFUL_DOMAINS` |
| 429 | Too many tries in one minute |

**It works locally but not online.** A cookie is shared only inside one domain, such as `app.example.com` and `api.example.com`. If the client stays on a `vercel.app` address and the API is somewhere else, give both your own domain.
