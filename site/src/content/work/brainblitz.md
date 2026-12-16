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

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Game architecture</span>From remote control to game services</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>LG Magic Remote or keyboard</strong></div></li>
    <li><div class="map-node hub"><strong>Single-file HTML5 game</strong></div></li>
    <li><div class="map-node"><strong>Cloudflare Pages Functions</strong></div></li>
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>Cloudflare KV</strong><span>Scores and achievements</span></div></div>
      <div class="map-branch"><div class="map-node"><strong>ElevenLabs</strong><span>Voice, music and sound effects</span></div></div>
    </li>
  </ol>
</figure>

## What I optimised for

- **TV navigation.** I designed the menus for a remote and keyboard, with large targets and visible focus.
- **Feedback.** Audio cues and South African expressions give the two-player rounds a distinctive rhythm.
- **Progress.** Server-side functions record scores and achievements.

## Status

Personal project for home use.
