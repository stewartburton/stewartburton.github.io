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

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Meter readings</span>From a meter photo to a checked reading</figcaption>
  <ol class="map-path" role="list">
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>Web app</strong></div></div>
      <div class="map-branch"><div class="map-node"><strong>Mobile app</strong><span>iOS and Android · Expo</span></div></div>
    </li>
    <li><div class="map-node hub"><strong>Cloudflare Worker</strong><span>Shared backend for both clients</span></div></li>
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>D1</strong><span>Tenant records, vouchers and readings</span></div></div>
      <div class="map-branch"><ol class="map-path" role="list">
        <li><div class="map-node"><strong>Claude Vision</strong><span>Read the meter photo on the server.</span></div></li>
        <li><div class="map-node decision"><strong>User checks the reading</strong></div></li>
      </ol></div>
    </li>
  </ol><div class="map-group">
    <strong>Separate subscription path</strong>
    <ol class="map-path" role="list">
      <li><div class="map-node"><strong>Mobile app</strong></div></li>
      <li><div class="map-node"><strong>RevenueCat</strong><span>Manages mobile subscriptions</span></div></li>
    </ol>
  </div>
</figure>

## What I optimised for

- **Web and mobile.** The dashboard and mobile clients use the same backend for readings and voucher history.
- **Meter scanning.** The app resizes the photo and sends it to the backend for analysis with Claude Vision. The user can check the proposed reading before saving it.
- **Cost comparisons.** I show the units credited against the amount paid, alongside consumption trends.

## Status

Available on [the web](https://powermeter.app/login), iOS and [Android](https://play.google.com/store/apps/details?id=app.powermeter.mobile).
