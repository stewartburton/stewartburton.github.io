---
title: "ShotKit"
category: "product"
status: "Live web app"
order: 6
role: "Independent developer"
summary: "A planning tool that translates a shot description into an editable DJI mission and exports a KMZ file for review."
stack: ["Cloudflare Workers", "D1", "Claude API", "Google Maps JS API", "Expo (iPad)"]
liveUrl: "https://shotkit.stewartb.workers.dev"
repoUrl: null
why: "A suggested camera path is only a starting point. A pilot still needs to check local rules, conditions and equipment limits."
---

## What it is

ShotKit turns a camera direction into a proposed mission. I built a planning interface that combines a map, terrain data, estimated battery use and export tools.

## How it works

```mermaid
flowchart LR
A["Shot description"] --> B["Proposed path"]
    B --> C["Map and planning estimates"]
    C --> D["Pilot review"]
    D --> E["KMZ export"]
```

## What I optimised for

- **Intent and geometry.** A description gives the starting point for a path that the pilot can edit.
- **Planning estimates.** The interface surfaces terrain, airspace information and estimated battery requirements. These checks cannot certify a flight.
- **Export.** The planner converts the reviewed mission to a KMZ file.

## Status

The web planner is available online. I also worked on an iPad client.
