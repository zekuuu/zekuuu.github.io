---
redirect_from: /docs/nextjs-supabase-template/fix-a-problem/
project: nextjs-supabase-template
title: "Fix a problem in the Supabase template"
nav: "Fix a problem"
order: 3
description: "The errors you are most likely to meet with the Next.js and Supabase template, and what to change."
---

## The app does not start

**"Your project's URL and API key are required to create a Supabase client".** `.env.local` is missing or empty. Copy `.env.example` to `.env.local`, fill in the address and the anon key, and restart the app.

**An error about the Node.js version.** Next.js 16 needs Node.js 20.9 or newer. Check yours with `node -v`.

**`cp` is not known.** Older Windows terminals do not have it. Use PowerShell, or copy the file by hand.

## Login does not work

**The login page is blank.** The template leaves it empty. [Add login](/nextjs-supabase-template/add-login/) fills it in.

**People see `/dashboard` without signing in.** The folder name does not protect it. Add the check from [Protect a page](/nextjs-supabase-template/add-login/#4-protect-a-page).

**An email link opens the wrong site.** Add your address, with `/auth/callback`, to the redirect URLs in Supabase Auth. Your live site and `localhost` each need their own.

## A table is empty but has rows

Row Level Security is on and no rule lets this person read it. The answer is then an empty list, not an error. Add a policy for that table in Supabase. Do not turn the security off to make it work.

## The types are wrong

**`npm run types:supabase` fails.** Put your project ID in the command in `package.json`, and sign in once with `npx supabase login`.

**The types file is now empty.** The command writes to the file even when it fails. Get it back from git, fix the cause, and run it again.

## It works on my computer but not online

- Add the same settings to your host. `.env.local` is not uploaded.
- Build again after you add them.
- Run `npm run build` on your computer. It shows the same errors as the host.
