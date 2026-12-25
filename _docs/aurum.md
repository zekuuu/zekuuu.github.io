---
project: aurum
title: "Aurum"
order: 0
description: "Aurum is a hackathon prototype of a credit bureau that runs on the Casper test network. AI agents score a wallet, and smart contracts keep the result where other apps can check it."
---

> This is a test network prototype. The scoring model learned from made-up wallets, and the loan offers are sample data. Do not use its scores for real lending.
{: .warning}

## How it works

1. Someone asks for a score for a wallet.
2. A group of agents reads its history and rates it from 0 to 1000, with a tier from A to D.
3. One agent signs the result and writes it to the contracts on Casper.
4. Another app pays a small fee to read it, through x402 payments.
5. A monitoring agent looks again every 60 seconds and can take the score back.

| Agent | Job |
|---|---|
| Credit | Makes the score and explains what raised or lowered it |
| Risk | Estimates the chance of default over 30, 60 and 90 days |
| Fraud | Looks for new accounts and payments that go in circles |
| Attestation | Signs the result and writes it to the chain |
| Monitoring | Watches active scores and revokes them when needed |
| Lending | Matches a tier to sample loan offers |

## The contracts

| Contract | Keeps |
|---|---|
| CreditRegistry | Credit results: issue, update, revoke and read |
| ComplianceRegistry | Identity check results |
| OraclePaywall | Paid questions from other apps |
| ReputationRegistry | Long-term behavior, apart from credit |

Each agent has its own key and can do only its own job. The one that issues a score cannot revoke it. If one key leaks, the damage is smaller.

## Where things are

| Folder | What it holds |
|---|---|
| `contracts/` | The Rust contracts, made with Odra |
| `api/` | The agents and a FastAPI server |
| `web/` | The Next.js demo |
| `scripts/` | Build, test and deploy scripts |
| `docs/dev2/` | Setup, environment and deployment notes |

## Run the parts

Fill in `.env` files from `.env.example` in the main folder and in `api/`. You need a Casper test wallet, a CSPR.cloud key and a Supabase project.

```bash
# API, from api/
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
./start_api.sh
```

```bash
# Demo, from web/
pnpm install
pnpm dev
```

The API answers at `http://localhost:8000/health`, and its routes are listed at `/docs`. To build the contracts, follow the [deployment notes](https://github.com/kuwarte/aurum/blob/main/docs/dev2/DEPLOYMENT.md). On Windows you need WSL.

## My part

I wrote the smart contracts, the deployment scripts and their documentation, and connected the demo to the API.
