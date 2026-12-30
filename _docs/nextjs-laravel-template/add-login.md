---
redirect_from: /docs/nextjs-laravel-template/add-login/
project: nextjs-laravel-template
title: "Add login with Sanctum"
nav: "Add login"
order: 1
description: "Fill in the login placeholders of the template: a users table, register, login and logout in Laravel, and a login page in Next.js."
---

## Before you start

[Start a project](/nextjs-laravel-template/#start-a-project) and [choose a database](/nextjs-laravel-template/#choose-a-database) first. This guide uses login with a cookie, which fits a website and its own API. The browser keeps the cookie, so your code never handles a token.

The example `.env` already has the right local values for `SANCTUM_STATEFUL_DOMAINS`, `SESSION_DOMAIN` and `CORS_ALLOWED_ORIGINS`.

## 1. Make the users table

The template has a `User` model but no table for it. In `server/`:

```bash
php artisan make:migration create_users_table
```

Open the new file in `server/database/migrations` and replace what is in it:

```php
<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('users', function (Blueprint $table) {
            $table->id();
            $table->string('name');
            $table->string('email')->unique();
            $table->timestamp('email_verified_at')->nullable();
            $table->string('password');
            $table->rememberToken();
            $table->timestamps();
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('users');
    }
};
```

Then make the table:

```bash
php artisan migrate
```

## 2. Write the logic

Replace `server/app/Http/Controllers/Api/AuthController.php`:

```php
<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Http\Responses\ApiResponse;
use App\Models\User;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Auth;

class AuthController extends Controller
{
    public function register(Request $request): JsonResponse
    {
        $user = User::create($request->validate([
            'name' => ['required', 'string', 'max:255'],
            'email' => ['required', 'email', 'max:255', 'unique:users'],
            'password' => ['required', 'string', 'min:8', 'confirmed'],
        ]));

        Auth::login($user);
        $request->session()->regenerate();

        return ApiResponse::success(['user' => $user], 201);
    }

    public function login(Request $request): JsonResponse
    {
        $details = $request->validate([
            'email' => ['required', 'email'],
            'password' => ['required', 'string'],
        ]);

        if (! Auth::attempt($details)) {
            return ApiResponse::message('Wrong email or password.', 422);
        }

        $request->session()->regenerate();

        return ApiResponse::success(['user' => $request->user()]);
    }

    public function logout(Request $request): JsonResponse
    {
        Auth::guard('web')->logout();
        $request->session()->invalidate();
        $request->session()->regenerateToken();

        return ApiResponse::message('Signed out.');
    }
}
```

## 3. Limit the guesses

In `server/routes/api.php`, allow five tries a minute:

```php
Route::post('/register', [AuthController::class, 'register'])
    ->middleware('throttle:5,1');
Route::post('/login', [AuthController::class, 'login'])
    ->middleware('throttle:5,1');
```

## 4. Send the cookie

In `client/src/lib/api.ts`, change these two parts:

```ts
export const api = axios.create({
  baseURL: API_URL,
  withCredentials: true,
  withXSRFToken: true,
  headers: {
    Accept: "application/json",
    "Content-Type": "application/json",
  },
});

export async function getCsrfCookie() {
  return axios.get(`${BACKEND_URL}/sanctum/csrf-cookie`, {
    withCredentials: true,
  });
}
```

## 5. Fill in the login page

Replace `client/src/app/(auth)/login/page.tsx`:

```tsx
"use client";

import { useRouter } from "next/navigation";
import { useState, type FormEvent } from "react";
import { api, getCsrfCookie } from "@/lib/api";

export default function Page() {
  const router = useRouter();
  const [error, setError] = useState("");

  async function signIn(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    const form = new FormData(event.currentTarget);

    try {
      await getCsrfCookie();
      await api.post("/login", {
        email: form.get("email"),
        password: form.get("password"),
      });
      router.push("/dashboard");
    } catch {
      setError("Could not sign in. Check your email and password.");
    }
  }

  return (
    <form onSubmit={signIn}>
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
      <button>Sign in</button>
      {error && <p role="alert">{error}</p>}
    </form>
  );
}
```

## 6. Show who is signed in

Replace `client/src/app/(protected)/dashboard/page.tsx`:

```tsx
"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { api } from "@/lib/api";

export default function Page() {
  const router = useRouter();
  const [name, setName] = useState("");

  useEffect(() => {
    api
      .get("/user")
      .then((answer) => setName(answer.data.data.user.name))
      .catch(() => router.replace("/login"));
  }, [router]);

  async function signOut() {
    await api.post("/logout");
    router.replace("/login");
  }

  if (!name) return null;

  return (
    <main>
      <h1>Hello, {name}</h1>
      <button onClick={signOut}>Sign out</button>
    </main>
  );
}
```

This check only decides what the page shows. The API is what protects the data, so put `->middleware('auth:sanctum')` on every private route.

## Try it

1. Make a user. In `server/`, run `php artisan tinker` and type:

   ```php
   App\Models\User::create(['name' => 'Ana', 'email' => 'your_email', 'password' => 'your_password']);
   ```

2. Open `http://localhost:3000/dashboard`. You are sent to the login page.
3. Sign in. You see the name.
4. Reload, then sign out.

Use `localhost` in the address, not `127.0.0.1`. The cookie belongs to `localhost` only.

## What is left

The register page of the client is still empty. It works like the login page: ask for `name`, `email`, `password` and `password_confirmation`, and send them to `/register`.
