---
title: "Frenchie Trivia"
category: "product"
status: "Live · iOS + Android"
order: 8
role: "Independent developer"
summary: "A French Bulldog trivia app for iOS and Android, with daily challenges, ranked play, achievements and leaderboards."
stack: ["Expo/React Native", "Cloudflare Workers", "Hono", "Firebase Auth", "Upstash Redis"]
liveUrl: "https://frenchietrivia.com"
repoUrl: null
why: "An offline round and a ranked score have different requirements. The player should be able to keep playing when a connection drops."
---

## What it is

Frenchie Trivia is a mobile quiz game about French Bulldogs. It combines short rounds and daily challenges with ranked play and achievements.

## How it works

```mermaid
flowchart LR
    App["Expo/React Native app"] --> Cache["AsyncStorage cache\n(version-aware)"]
    App --> Worker["Cloudflare Worker (Hono)"]
    Worker --> D1["D1 (questions, scores, achievements)"]
    Worker --> Redis["Upstash Redis\n(leaderboard rankings)"]
```

## What I optimised for

- **Offline rounds.** The app caches questions so a game can continue without an active connection.
- **Online scores.** A separate backend handles challenges and leaderboard submissions.
- **Player identity.** I used Firebase Authentication and a Cloudflare Workers API for account-based features.

## Status

Available on the [App Store](https://apps.apple.com/za/app/frenchie-trivia/id6760307444) and [Google Play](https://play.google.com/store/apps/details?id=com.frenchietrivia.app).
