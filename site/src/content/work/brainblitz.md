---
title: "Brainblitz"
category: "product"
status: "Personal project · smart TV"
order: 11
role: "Independent developer"
summary: "A two-player trivia game for a TV remote or keyboard, with audio cues, scoring streaks, achievements and a leaderboard."
stack: ["HTML5/CSS3", "Cloudflare Pages Functions", "Cloudflare KV", "ElevenLabs API"]
liveUrl: null
repoUrl: null
why: "A television game needs type that is legible across a room and controls that work with a remote."
---

## What it is

I made a two-player trivia game for an LG webOS TV and web browsers. It combines short rounds, speed scoring, streaks and a leaderboard.

## How it works

```mermaid
flowchart LR
    Remote["LG Magic Remote / keyboard"] --> Game["Single-file HTML5 game"]
    Game --> Pages["Cloudflare Pages Functions"]
    Pages --> KV["Cloudflare KV\n(scores, achievements)"]
    Pages --> ElevenLabs["ElevenLabs\n(voice, music, SFX)"]
```

## What I optimised for

- **TV navigation.** I designed the menus for a remote and keyboard, with large targets and visible focus.
- **Feedback.** Audio cues and South African expressions give the two-player rounds a distinctive rhythm.
- **Progress.** Server-side functions record scores and achievements.

## Status

Personal project for home use.
