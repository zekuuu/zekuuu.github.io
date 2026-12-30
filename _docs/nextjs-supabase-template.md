---
redirect_from: /docs/nextjs-supabase-template/
project: nextjs-supabase-template
title: "Next.js + Supabase template"
order: 0
description: "A clean start for one Next.js app that uses Supabase for login, data and files. The folders and clients are ready. The login screens and your rules are left for you to write."
---

## What you need

Node.js 20.9 or newer, with npm, and a Supabase account.

## Start a project

On GitHub, click **Use this template**. Your new repository starts with its own history. You can also copy it from the terminal:

```bash
npx degit zekuuu/nextjs-supabase-template my-app
cd my-app
npm install
cp .env.example .env.local
```

## Connect Supabase

Create a project in Supabase, then put its values in `.env.local`.

```ini
NEXT_PUBLIC_APP_NAME="My app"
NEXT_PUBLIC_SUPABASE_URL=
NEXT_PUBLIC_SUPABASE_ANON_KEY=
SUPABASE_SERVICE_ROLE_KEY=
```

The first three are visible to anyone who opens your site. That is fine for the anon key only when Row Level Security is on. The service role key skips those rules, so use it only on the server and never commit it.

Then start the app and open [http://localhost:3000](http://localhost:3000).

```bash
npm run dev
```

## Where things go

| You want to change | Look in |
|---|---|
| Pages | `src/app` |
| Login and register pages | `src/app/(auth)` |
| Pages for signed-in people | `src/app/(protected)` |
| Supabase in the browser | `src/lib/supabase/client.ts` |
| Supabase on the server | `src/lib/supabase/server.ts` |
| Checks before a page loads | `src/proxy.ts` |
| Tables and sample data | `supabase/` |

Next.js 16 renamed Middleware to Proxy, which is why the file is `proxy.ts`. Do not use it as the only check. Check permissions again where you read or change data.

## Types from your database

1. Sign in with `npx supabase login`. The Supabase CLI is already installed with the template.
2. In `package.json`, replace `YOUR_PROJECT_ID` with your project ID.
3. Run `npm run types:supabase`. The types go to `src/types/database.types.ts`.

For a local Supabase, use `npm run supabase:init` and then `npm run supabase:start`.

## What is not included

There is no finished login. The pages are empty, and the ones for signed-in people are open to everyone until you add a check. [Add login](/nextjs-supabase-template/add-login/) does both.

## Put it online

Vercel works without extra setup. Add the same variables there, and add your live address to the redirect URLs in Supabase Auth.
