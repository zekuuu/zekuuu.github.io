---
redirect_from: /docs/nextjs-supabase-template/add-login/
project: nextjs-supabase-template
title: "Add login with Supabase"
nav: "Add login"
order: 1
description: "Turn the empty login page of the template into a working one: sign in, a page only signed-in people see, and sign out."
---

## Before you start

[Start a project](/nextjs-supabase-template/#start-a-project) and connect it to Supabase first. In the Supabase dashboard, open **Authentication** and add one user with an email and a password, so you have an account to try.

## 1. Keep the session fresh

The template's `src/proxy.ts` lets every request pass. Replace it, so the login of a visitor is renewed before it ends:

```ts
import { createServerClient } from "@supabase/ssr";
import { NextResponse, type NextRequest } from "next/server";

export async function proxy(request: NextRequest) {
  let response = NextResponse.next({ request });

  const supabase = createServerClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL!,
    process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!,
    {
      cookies: {
        getAll: () => request.cookies.getAll(),
        setAll(cookies) {
          cookies.forEach(({ name, value }) => request.cookies.set(name, value));
          response = NextResponse.next({ request });
          cookies.forEach(({ name, value, options }) =>
            response.cookies.set(name, value, options),
          );
        },
      },
    },
  );

  // Renews the session cookie when it is about to end.
  await supabase.auth.getUser();
  return response;
}

export const config = {
  matcher: ["/((?!api|_next/static|_next/image|favicon.ico).*)"],
};
```

## 2. Write the two actions

Make a new file, `src/app/(auth)/auth/actions.ts`:

```ts
"use server";

import { redirect } from "next/navigation";
import { createClient } from "@/lib/supabase/server";

export type FormState = { error: string };

export async function signIn(_: FormState, form: FormData): Promise<FormState> {
  const supabase = await createClient();
  const { error } = await supabase.auth.signInWithPassword({
    email: String(form.get("email")),
    password: String(form.get("password")),
  });

  if (error) return { error: "Wrong email or password." };
  redirect("/dashboard");
}

export async function signOut() {
  const supabase = await createClient();
  await supabase.auth.signOut();
  redirect("/auth/login");
}
```

## 3. Fill in the login page

Replace `src/app/(auth)/auth/login/page.tsx`:

```tsx
"use client";

import { useActionState } from "react";
import { signIn } from "../actions";

export default function Page() {
  const [state, action, waiting] = useActionState(signIn, { error: "" });

  return (
    <form action={action}>
      <label>
        Email
        <input name="email" type="email" autoComplete="email" required />
      </label>
      <label>
        Password
        <input
          name="password"
          type="password"
          autoComplete="current-password"
          required
        />
      </label>
      <button disabled={waiting}>Sign in</button>
      {state.error && <p role="alert">{state.error}</p>}
    </form>
  );
}
```

## 4. Protect a page

Replace `src/app/(protected)/dashboard/page.tsx`. The folder name `(protected)` protects nothing by itself, so every private page needs this check:

```tsx
import { redirect } from "next/navigation";
import { signOut } from "@/app/(auth)/auth/actions";
import { createClient } from "@/lib/supabase/server";

export default async function Page() {
  const supabase = await createClient();
  const { data } = await supabase.auth.getUser();
  if (!data.user) redirect("/auth/login");

  return (
    <main>
      <h1>Hello, {data.user.email}</h1>
      <form action={signOut}>
        <button>Sign out</button>
      </form>
    </main>
  );
}
```

## Try it

1. Open `http://localhost:3000/dashboard`. You are sent to the login page.
2. Sign in with a wrong password. You see "Wrong email or password."
3. Sign in with the right one. You see your email.
4. Reload the page, then sign out.

## Before real people use it

- Turn on Row Level Security for every table. The login page does not protect your data, the rules in the database do.
- The register page is still empty. If only you add users, turn off new sign-ups in Supabase.
- For email links, such as "confirm your email", the route `/auth/callback` is ready. Add its address to the redirect URLs in Supabase Auth.
