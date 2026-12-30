---
redirect_from: /docs/dalisay/run-it/
project: dalisay
title: "Run Dalisay"
nav: "Run it"
order: 1
description: "Get the API, the database and the screens of Dalisay working on your own computer, with sample data."
---

## What you need

- PHP 8.4 and Composer
- MySQL or MariaDB. The setup stops with an error on SQLite, which is the default in the example settings.
- Node.js 20.9 or newer, with npm

## 1. Start the API

Make an empty database named `dalisay` in MySQL. Then:

```bash
git clone https://github.com/kurtmccarver/Automated-Faculty-Load-Room-Scheduler.git
cd Automated-Faculty-Load-Room-Scheduler/backend
composer install
cp .env.example .env
php artisan key:generate
```

In `backend/.env`, replace the `DB_` lines with yours:

```ini
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=dalisay
DB_USERNAME=
DB_PASSWORD=
```

Make the tables with sample data, and start it:

```bash
php artisan migrate --seed
php artisan serve
```

## 2. Start the screens

In a second terminal, go to the folder `app` and make a file named `.env.local`:

```ini
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api/v1
```

Then:

```bash
npm install
npm run dev
```

Open `http://localhost:3000`. Use this port, because the API accepts requests only from there.

## 3. Sign in

The sample data has an admin, an instructor and a student. Their emails and passwords are in `backend/database/seeders/PresentationDemoSeeder.php`.

> Everyone can read those passwords in the public code. Never use the sample data on a server that other people can reach.
{: .warning}

## If something does not work

| You see | Do this |
|---|---|
| "Your lock file does not contain a compatible set of packages" | Your PHP is older than 8.4. Install a newer one. |
| "error in view vw_master_schedule" | The database is SQLite. Use MySQL or MariaDB and start with an empty database. |
| The login page loads but signing in fails | Check the address in `app/.env.local`, then restart the screens |
| A CORS message in the browser console | The screens are not at `http://localhost:3000` |
| "Failed to submit room request" | A part of the database is missing. See [what does not work](/dalisay/#what-does-not-work). |

The commands in the main folder do not work, because its file is named `packages.json` and npm looks for `package.json`. Start the two parts by themselves, as above.
