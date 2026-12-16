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

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Quiz architecture</span>Local and online quiz data</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node hub"><strong>Expo and React Native app</strong></div></li>
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>AsyncStorage</strong><span>Version-aware local cache</span></div></div>
      <div class="map-branch"><ol class="map-path" role="list">
        <li><div class="map-node"><strong>Cloudflare Worker (Hono)</strong></div></li>
        <li class="map-fork">
          <div class="map-branch"><div class="map-node"><strong>D1</strong><span>Questions, scores and achievements</span></div></div>
          <div class="map-branch"><div class="map-node"><strong>Upstash Redis</strong><span>Leaderboard rankings</span></div></div>
        </li>
      </ol></div>
    </li>
  </ol>
</figure>

## What I optimised for

- **Offline rounds.** The app caches questions so a game can continue without an active connection.
- **Online scores.** A separate backend handles challenges and leaderboard submissions.
- **Player identity.** I used Firebase Authentication and a Cloudflare Workers API for account-based features.

## Status

Available on the [App Store](https://apps.apple.com/za/app/frenchie-trivia/id6760307444) and [Google Play](https://play.google.com/store/apps/details?id=com.frenchietrivia.app).
