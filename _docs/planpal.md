---
project: planpal
title: "PlanPal"
order: 0
description: "PlanPal helps a group see where its money goes. An organization makes a vault, splits it for events or committees, and members see what was paid and spent."
---

> PlanPal is a prototype. It does not hold or move real money, and every name in it is made up. Do not use it for real funds.
{: .warning}

## Who can do what

| Role | Pay | Spend | Vote |
|---|---|---|---|
| Admin | Yes | Yes | Yes |
| Moderator | Yes | Yes | Yes |
| Member | Yes | No | Yes |
| Contributor | Yes | No | No |

## The main ideas

- **Vault:** the main money of the group
- **Sub-vault:** a part set aside for one committee, event or project
- **Vote:** members agree before money is spent
- **Refund:** money that was not used can go back after a set time

## Run it

```bash
git clone https://github.com/kurtmccarver/plan-pal.git
cd plan-pal
npm install
npm run dev
```

The pages use sample data from the `data` folder.

I built the onboarding and sign-up pages.
