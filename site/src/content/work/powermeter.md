---
title: "PowerMeter"
category: "product"
status: "Live · web + iOS/Android"
order: 5
role: "Independent developer"
summary: "A web and mobile app for South African prepaid electricity users. It records purchases, estimates monthly spending and lets users check meter readings extracted from photos."
stack: ["Cloudflare Workers", "D1", "React Native/Expo", "Firebase Auth", "RevenueCat", "Claude Vision"]
liveUrl: "https://powermeter.app/login"
repoUrl: null
why: "The value of a prepaid electricity purchase depends on the units credited. Recording both makes it easier to compare purchases over time."
---

## What it is

PowerMeter tracks prepaid electricity purchases and readings for South African households. It calculates cost per kWh and uses consumption history to estimate monthly spending.

## How it works

```mermaid
flowchart LR
    Web["Web app"] --> Worker["Cloudflare Worker"]
    Mobile["iOS / Android app (Expo)"] --> Worker
    Worker --> D1["D1 (tenants, vouchers, readings)"]
    Worker --> Scan["Server-side meter reading with Claude Vision"]
    Scan --> Review["User checks the proposed reading"]
    Mobile --> RevenueCat["RevenueCat (subscriptions)"]
```

## What I optimised for

- **Web and mobile.** The dashboard and mobile clients use the same backend for readings and voucher history.
- **Meter scanning.** The app resizes the photo and sends it to the backend for analysis with Claude Vision. The user can check the proposed reading before saving it.
- **Cost comparisons.** I show the units credited against the amount paid, alongside consumption trends.

## Status

Available on [the web](https://powermeter.app/login), iOS and [Android](https://play.google.com/store/apps/details?id=app.powermeter.mobile).
