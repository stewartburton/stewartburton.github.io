---
title: "Will It Fit"
category: "product"
status: "In development · iOS"
order: 13
role: "Independent developer"
summary: "An iOS app that uses LiDAR scans or entered dimensions to estimate whether an object will fit in a space and pass through the opening."
stack: ["Swift", "SwiftUI", "ARKit LiDAR", "SwiftData"]
liveUrl: null
repoUrl: null
why: "An object can fit inside a space yet fail to pass through its opening. I built separate checks for those two questions."
---

## What it is

I built a SwiftUI interface over a geometry library. Users can scan a space with a supported iPhone or enter measurements, then compare them with the dimensions of an object.

## How it works

```mermaid
flowchart LR
    LiDAR["ARKit LiDAR scan"] --> FitKit["FitKit\n(pure Swift math core)"]
    FitKit --> Voxels["Voxel containment + convex hulls"]
    FitKit --> Search["Orientation search + insertion-path BFS"]
    FitKit --> Pack["Multi-object packing engine"]
    Search --> Result["Fits / doesn't fit + how to angle it"]
    Pack --> Result
```

## What I optimised for

- **A separate calculation library.** FitKit isolates the geometry from the interface so I can test it with known dimensions.
- **Paths as well as volume.** I check possible orientations and how an object might pass through an opening.
- **Measurement limits.** A scan gives an estimate. Tight clearances need a physical check.

## Status

In development for iOS.
