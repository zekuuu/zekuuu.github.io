---
project: lf-hub
title: "LF Hub"
order: 0
description: "LF Hub is a lost and found for a campus. People post what they picked up, and owners search the list to get their things back."
---

## What it does

- Post a found item with details and photos
- Search by keyword, category or place
- Sign up and log in
- Contact the person who found the item

## Run it

You need Node.js and a Supabase project.

```bash
git clone https://github.com/zekuuu/Lost-N-Found.git
cd Lost-N-Found
npm install
```

Make a file named `.env.local`:

```ini
NEXT_PUBLIC_SUPABASE_URL=your_supabase_project_url
NEXT_PUBLIC_SUPABASE_ANON_KEY=your_supabase_anon_key
```

Then run `npm run dev` and open [http://localhost:3000](http://localhost:3000). It is not hosted anywhere.

## The team

Zean Kurt G. Balboa, Mark Andrei Dela Paz, Ray Ardee Gaano and Raphael Reyes. It was the final requirement for Web Systems and Technologies (ITEC 50B) at Cavite State University, 2024 to 2025.
