---
project: beavr
title: "Beavr"
order: 0
description: "Beavr connects people with nearby electricians, plumbers, painters and caregivers. You send a request, pick someone, and follow the job until it is done."
---

## What works and what is a demo

It was built for a hackathon, INTERCICSKWELA V2.0, so some parts only look real.

| Part | State |
|---|---|
| Screens for customers and specialists | Built |
| Specialist sign-up in four steps | Built |
| Ratings from both sides | Built |
| Map of the specialist on the way | The map is real, the movement is simulated |
| Payments and wallet | Simulated |
| Finding people by distance | Uses sample distances |
| Login | Screens only, ready for Supabase Auth |

## How a job moves

| Customer | Specialist |
|---|---|
| Describes the problem and adds photos | Sees the job, place and distance |
| Chooses someone | Sets a price and accepts |
| Follows them on the map | Goes there and arrives |
| Waits while they work | Starts, then slides to complete |
| Pays, gets a receipt and rates | Rates the customer |

## Run it

```bash
git clone https://github.com/kurtmccarver/Beavr.git
cd Beavr
npm install
```

Make a file named `.env.local` with your Supabase values:

```ini
NEXT_PUBLIC_SUPABASE_URL=
NEXT_PUBLIC_SUPABASE_PUBLISHABLE_DEFAULT_KEY=
SUPABASE_SERVICE_ROLE_KEY=
```

Then run `npm run dev` and open [http://localhost:3000](http://localhost:3000). Never commit the service role key.

I worked on the frontend. The project is archived.
