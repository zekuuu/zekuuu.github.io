---
project: namethat
title: "NameThat"
order: 0
description: "NameThat is a small app on Base. You post a picture, other people suggest names for it, and everyone votes."
---

## What you can do

- Post a picture that needs a name
- Suggest names and vote for one
- See the winner of each post
- Climb the leaderboard
- Link a wallet and see your profile

## Run it

The app is in the `namethat` folder of the repository.

```bash
git clone https://github.com/kurtmccarver/name-that.git
cd name-that/namethat
npm install
npm run dev
```

It needs a few services before every page works. Put their keys in an `.env` file.

| Service | Used for |
|---|---|
| PostgreSQL, in `DATABASE_URL` | Posts, names and votes, through Prisma |
| Cloudinary | Uploaded pictures |
| Redis | Notifications |
| OnchainKit | Wallet and Base features |

The [project README](https://github.com/kurtmccarver/name-that/blob/main/namethat/README.md) lists the names of the OnchainKit and Redis keys. To open it inside a Base or Farcaster app, you also need the account association keys. This command makes them:

```bash
npx create-onchain --manifest
```

It was a team project from 2025 and is archived.
