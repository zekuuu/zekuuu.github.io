---
project: cliniq
title: "Run CLINIQ on your computer"
nav: "Run it"
order: 1
description: "Try every screen with sample data in a few minutes, then add the real backend if you need it."
---

## With sample data

You need Git and Node.js 22.22.2 or a later 22, 24.15 or a later 24, or 26 and up. You do not need PHP or a database.

```powershell
git clone https://github.com/zekuuu/cliniq.git
cd cliniq\frontend
npm ci
npm run dev
```

Open the address it prints, usually [http://localhost:5173](http://localhost:5173). The sample accounts are listed in the [sample data guide](https://github.com/zekuuu/cliniq/blob/main/frontend/src/lib/mock-db/README.md).

Press **Ctrl+C** to stop. Next time, `npm run dev` from the main folder is enough.

## With the real backend

This takes longer and is written for Windows with XAMPP. The [full setup guide](https://github.com/zekuuu/cliniq/blob/main/setup-step.md) has every command. In short:

1. Install XAMPP 8.5.12 and Composer, and add PHP and MySQL to your `PATH`.
2. Give the database a password, and make it listen only on your own computer.
3. Create the databases and two accounts: one for the app and one that may change tables.
4. In `backend`, run `composer install` and copy `.env.example` to `.env`.
5. Run `php artisan key:generate` once, then the migrations.
6. Add the demo school and connect the screens to the backend.

Use Command Prompt for these steps, not PowerShell. Some commands need it.

> Run `php artisan key:generate` only once. A new key breaks every authenticator app that was set up with the old one.
{: .warning}

## Run the tests

```bash
cd frontend
npm test
```

```bash
cd backend
composer check
```

`composer check` needs the `cliniq_testing` database.

## Common problems

**PowerShell does not know `node` or `git`.** Finish installing it, then close and open PowerShell again.

**Composer says `zip` or `intl` is missing.** It is using another PHP. Put `C:\xampp\php` first in your `PATH`, and turn on both extensions in `php.ini`.

**`git pull` fails.** You may have changed a file such as `package.json`. Undo the change, then pull.
