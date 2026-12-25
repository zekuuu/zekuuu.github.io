---
project: clario
title: "Build Clario from source"
nav: "Build from source"
order: 4
description: "Run Clario in development on Windows, run its tests, and make your own installer."
---

## What you need

- Windows
- Python 3.12 to 3.14
- Node.js 20 to 24
- The Rust toolchain, for Tauri
- Visual Studio C++ build tools, only for making the installer

## Run it

```powershell
git clone https://github.com/zekuuu/clario.git
cd clario

cd backend
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.txt

cd ..\frontend
npm ci

cd ..
.\run-dev.ps1
```

The script starts the backend on `127.0.0.1:8766`, waits until it answers, then opens the app.

To work on the screens in a browser, start the backend, run `npm run dev` in `frontend`, and open `http://127.0.0.1:1420`. Use that port: the backend refuses requests from others.

## How the parts fit

| Part | Built with | Job |
|---|---|---|
| Window | Tauri | Opens the app and starts and stops the backend |
| Screens | React, TypeScript, Vite | Everything you click |
| Backend | FastAPI | Reads files, runs the rules, makes the PDF |
| Storage | SQLite and a data folder | Sessions, reports and working copies |

The backend listens only on your own computer. The rules never run in the React code, so results come from one place.

## Run the tests

```powershell
cd backend
.venv\Scripts\python -m pytest

cd ..\frontend
npx playwright install chromium
npm run typecheck
npm run e2e
```

You need the Playwright line only once.

## Make an installer

```powershell
.\build-desktop.ps1
```

The setup file ends up in `releases\<version>\`.

## The backend cannot be reached

Open `http://127.0.0.1:8766/health`. It should answer `{"status":"ok"}`. If it does not, another program may be using port 8766. The log is in `backend/logs/dev-backend.log`.

To send a change, read [CONTRIBUTING.md](https://github.com/zekuuu/clario/blob/main/CONTRIBUTING.md) first. Report security problems privately, as [SECURITY.md](https://github.com/zekuuu/clario/blob/main/SECURITY.md) explains.
