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

```mermaid
flowchart LR
A["Species and route data"] --> B["React interface"]
    B --> C["Map view"]
    B --> D["Species profiles"]
```

## What I optimised for

- **Exploration.** I designed filters and profiles to help people follow one species at a time.
- **Context.** I tested contextual tour and gear recommendations alongside species information.
- **Checks.** The project includes Playwright tests for search, species pages and accessibility.

## Status

Archived project. This case study describes the implementation.
