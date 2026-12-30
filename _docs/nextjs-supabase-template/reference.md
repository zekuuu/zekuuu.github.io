---
redirect_from: /docs/nextjs-supabase-template/reference/
project: nextjs-supabase-template
title: "Commands, settings and files"
nav: "Reference"
order: 2
description: "Every command, setting and ready-made part of the Next.js and Supabase template, in one place to look things up."
---

## What you need

Node.js 20.9 or newer, with npm. A Supabase project, on their website or on your own computer. For Supabase on your computer you also need Docker.

## Commands

| Command | What it does |
|---|---|
| `npm run dev` | Starts the app at `http://localhost:3000` and reloads when you save |
| `npm run build` | Makes the version for real use. It stops if a type is wrong. |
| `npm start` | Runs what `build` made |
| `npm run lint` | Looks for mistakes in the code |
| `npm run types:supabase` | Writes the types of your tables |
| `npm run supabase:init` | Makes the settings for a local Supabase |
| `npm run supabase:start` | Starts the local Supabase |

## Settings

They go in `.env.local`. Git ignores that file.

| Name | Who can see it | What it is |
|---|---|---|
| `NEXT_PUBLIC_APP_NAME` | Everyone | The name of your app |
| `NEXT_PUBLIC_SUPABASE_URL` | Everyone | The address of your Supabase project |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Everyone | The public key. Your Row Level Security rules decide what it can do. |
| `SUPABASE_SERVICE_ROLE_KEY` | Only the server | Skips every rule. The template does not use it yet. |

Everything that begins with `NEXT_PUBLIC_` is written into the pages when you build. After you change one, restart the app, or build it again.

> Never put `NEXT_PUBLIC_` in front of the service role key. Anyone who opens your site could then read and change all your data.
{: .warning}

## Pages

| Address | File in `src/app` | State |
|---|---|---|
| `/` | `page.tsx` | Placeholder |
| `/auth/login` | `(auth)/auth/login/page.tsx` | Empty |
| `/auth/register` | `(auth)/auth/register/page.tsx` | Empty |
| `/auth/callback` | `(auth)/auth/callback/route.ts` | Works. It turns the code from an email link into a session. |
| `/dashboard` | `(protected)/dashboard/page.tsx` | Empty, and open to everyone |
| `/settings` | `(protected)/settings/page.tsx` | Empty, and open to everyone |

A folder name in brackets, such as `(auth)`, groups files. It is not part of the address.

## Parts you can use

| Part | File | What it is for |
|---|---|---|
| `createClient` | `src/lib/supabase/client.ts` | Supabase in the browser |
| `createClient` | `src/lib/supabase/server.ts` | Supabase on the server. Write `await createClient()`. |
| `useAuth` | `src/hooks/useAuth.ts` | `user`, `isAuthenticated` and `isLoading` in a client component |
| `cn` | `src/lib/utils.ts` | Joins class names, and the last Tailwind class wins |
| `APP_NAME` | `src/constants/index.ts` | The name from your settings |

## Change it to your own

- the name in `package.json`, in `NEXT_PUBLIC_APP_NAME`, and in the title in `src/app/layout.tsx`
- `src/app/favicon.ico`
- `LICENSE`. The template is MIT, so keep its notice with the parts you use.
