---
project: kokconnect
title: "KokConnect"
order: 0
description: "KokConnect was made for Kuya Kok's: a menu, a bag, a delivery pin on a map, and a page that follows the order. It is archived and no longer live."
---

## What a customer goes through

1. Browse the menu, search it and sort it.
2. Add food to the bag.
3. Choose where to deliver on a map.
4. Check out.
5. Follow the order.

There are also pages to register and log in.

## Run it

```bash
git clone https://github.com/zekuuu/kokconnect.git
cd kokconnect
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Where things go

| You want to change | Look in |
|---|---|
| Pages | `src/app` |
| The menu | `src/components/menu-browser.tsx` |
| The bag and checkout | `cart-client.tsx` and `checkout-client.tsx` in `src/components` |
| The map | `src/components/map` |
| Food photos | `public/assets` |

The map uses Leaflet.
