---
project: farmchain
title: "FarmChain"
order: 0
description: "FarmChain was made for the ICP Hub Philippines iThink Hackathon, where our team was a finalist. It is a marketplace that records where farm goods come from, with small loans for farmers."
---

## How it is built

| Part | Built with | Where |
|---|---|---|
| Backend and smart contracts | Motoko | `backend/main.mo` |
| Screens | Next.js | `frontend/` |
| Hosting | Internet Computer (ICP) | `dfx.json` |

## Run it

You need the [DFX SDK](https://internetcomputer.org/docs/building-apps/getting-started/install) and pnpm. On Windows, run the `dfx` commands in WSL.

1. Get the code and start a local network.

   ```bash
   git clone https://github.com/waffensultan/ithink2025-icp-hackathon.git
   cd ithink2025-icp-hackathon
   dfx start --background
   dfx canister create backend
   dfx canister create frontend
   ```

2. Run `dfx canister id backend` and copy the ID. In `frontend`, make a file named `.env.local`:

   ```ini
   NEXT_PUBLIC_BACKEND_CANISTER_ID=your-backend-id
   DFX_NETWORK=local
   ```

3. Build the screens and deploy.

   ```bash
   cd frontend
   pnpm install
   pnpm run build
   cd ..
   dfx deploy
   dfx generate backend
   ```

4. Move the new `src/declarations` folder to `frontend/src/declarations`. The screens import it from there.

5. Start the screens.

   ```bash
   cd frontend
   pnpm run dev
   ```

## The team

Waffen Sultan (tech lead), Kurt McCarver (blockchain lead and design), Coleen Legaspi (design and research), Ostline Casao (pitch and documentation) and Zean Balboa (developer).
