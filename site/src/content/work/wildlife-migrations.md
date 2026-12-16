---
title: "Wildlife Migration Tracker"
category: "product"
status: "Archived web project"
order: 9
role: "Independent developer"
summary: "A web project exploring wildlife migration through maps, species profiles and seasonal routes."
stack: ["React", "Mapbox GL JS", "Cloudflare Workers", "D1", "Cloudflare Pages"]
liveUrl: null
repoUrl: null
why: "Species profiles give people a way to explore a route, its seasonal pattern and relevant context together."
---

## What it is

I built a wildlife migration explorer around species profiles, route data and a map view. The project explored how to present movement over time.

## How it works

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Archived project</span>Exploring migration routes</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>Species and route data</strong></div></li>
    <li><div class="map-node hub"><strong>React interface</strong></div></li>
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>Map view</strong></div></div>
      <div class="map-branch"><div class="map-node"><strong>Species profiles</strong></div></div>
    </li>
  </ol>
</figure>

## What I optimised for

- **Exploration.** I designed filters and profiles to help people follow one species at a time.
- **Context.** I tested contextual tour and gear recommendations alongside species information.
- **Checks.** The project includes Playwright tests for search, species pages and accessibility.

## Status

Archived project. This case study describes the implementation.
