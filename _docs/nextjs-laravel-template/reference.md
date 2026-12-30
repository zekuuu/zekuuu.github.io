---
redirect_from: /docs/nextjs-laravel-template/reference/
project: nextjs-laravel-template
title: "Commands, settings and API"
nav: "Reference"
order: 2
description: "Every command, setting, route and answer of the Next.js and Laravel template, in one place to look things up."
---

## Commands

Run these from the main folder.

| Command | What it does |
|---|---|
| `npm run dev` | Starts the client and the server together |
| `npm run client` | Starts only Next.js |
| `npm run server` | Starts only Laravel |

Run these in `client/`.

| Command | What it does |
|---|---|
| `npm run build` | Makes the version for real use |
| `npm start` | Runs what `build` made |
| `npm run lint` | Looks for mistakes in the code |

Run these in `server/`.

| Command | What it does |
|---|---|
| `php artisan route:list` | Lists every address of the API |
| `php artisan migrate` | Makes the tables you wrote. The template has none. |
| `php artisan test` | Runs the tests |

## Settings of the client

They go in `client/.env.local`. Everyone who opens the site can read them.

| Name | Local value |
|---|---|
| `NEXT_PUBLIC_APP_NAME` | The name of your app |
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000/api/v1` |
| `NEXT_PUBLIC_BACKEND_URL` | `http://localhost:8000`, for addresses outside the API |

## Settings of the server

They go in `server/.env`. Never commit this file.

| Name | Local value | Online |
|---|---|---|
| `APP_KEY` | Made by `php artisan key:generate` | Its own key. If it changes, everyone is signed out. |
| `APP_ENV` | `local` | `production` |
| `APP_DEBUG` | `true` | `false` |
| `APP_URL` | `http://localhost:8000` | The address of the API |
| `CORS_ALLOWED_ORIGINS` | `http://localhost:3000` | The address of the client. Separate several with commas. |
| `SANCTUM_STATEFUL_DOMAINS` | `localhost:3000,127.0.0.1:3000` | The client, without `https://` |
| `SESSION_DOMAIN` | `localhost` | The domain that both share |
| `SESSION_SECURE_COOKIE` | `false` | `true` |

> Set `APP_DEBUG` to `false` online. While it is on, an error shows strangers the inside of your server.
{: .warning}

## Routes

| Method | Address | Answer today |
|---|---|---|
| GET | `/api/v1/health` | 200, the server works |
| GET | `/api/v1/user` | The signed-in user, or 401 |
| POST | `/api/v1/register` | 501, a placeholder |
| POST | `/api/v1/login` | 501, a placeholder |
| POST | `/api/v1/logout` | 401 when nobody is signed in, otherwise 501 |
| GET | `/sanctum/csrf-cookie` | Sets the cookie that a login needs |
| GET | `/up` | Laravel's own health page |

## The shape of an answer

An answer with data:

```json
{ "success": true, "data": { "status": "ok" } }
```

An answer with only a message:

```json
{ "success": false, "message": "Login endpoint placeholder." }
```

Use `ApiResponse::success()` and `ApiResponse::message()` in your controllers to keep it this way. Laravel makes its own answers for some errors, such as a missing field. Those have `message`, and `errors` for each field, but no `success`.

## Change the version of the API

The `v1` is in three places: `server/routes/api.php`, `NEXT_PUBLIC_API_URL` in `client/.env.local`, and the fallback in `client/src/lib/api.ts`. Change them together.

## Change it to your own

- the names in `package.json`, `client/package.json` and `server/composer.json`
- `APP_NAME`, `NEXT_PUBLIC_APP_NAME`, and the title in `client/src/app/layout.tsx`
- `LICENSE`. The template is MIT, so keep its notice with the parts you use.
