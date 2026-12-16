---
title: "Hadeda Havoc"
category: "product"
status: "Live · iOS + Android"
order: 2
role: "Independent developer"
summary: "A one-tap arcade game set across seven South African stops. Players guide a hadeda past obstacles and collect snacks along the way."
stack: ["Expo", "React Native", "EAS Build", "Playwright (e2e)", "Cloudflare Workers"]
liveUrl: "https://hadeda-havoc.stewartb.workers.dev"
repoUrl: null
why: "I used Expo and EAS Build for the original iOS launch from a Windows development machine. The game is now available on iOS and Android."
---

## What it is

Hadeda Havoc is a one-tap arcade game with seven South African stops. Players fly through gaps, dodge obstacles and collect snacks, from Cape Town Dawn to Karoo Night Mail.

## How it works

```mermaid
flowchart LR
A["Tap to flap"] --> B["Flight and collisions"]
    B --> C["Obstacles and pickups"]
    C --> D["Score and progress"]
```

## What I optimised for

- **One-touch play.** Timing the flap controls the bird’s path through the obstacles.
- **A recognisable setting.** Local scenery, minibus taxis and a hadeda call carry the theme through the tour.
- **Mobile delivery.** I used React Native and Expo for the client and EAS Build for the original iOS release.

## Status

Available on the [App Store](https://apps.apple.com/za/app/hadeda-havoc/id6777222298) and [Google Play](https://play.google.com/store/apps/details?id=com.stewartburton.hadeda). On iOS, Cape Town Dawn is free to replay. One purchase unlocks the full tour.
