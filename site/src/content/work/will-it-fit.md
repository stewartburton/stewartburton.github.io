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

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Measurement and search</span>How the app checks a fit</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>LiDAR scan with ARKit</strong></div></li>
    <li><div class="map-node hub"><strong>FitKit</strong><span>Geometry calculations in Swift</span></div></li>
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>Voxel containment</strong><span>Use a convex hull to test the available space.</span></div></div>
      <div class="map-branch"><ol class="map-path" role="list">
        <li class="map-fork">
          <div class="map-branch"><div class="map-node"><strong>Orientation search</strong><span>Try different angles and insertion paths using breadth-first search.</span></div></div>
          <div class="map-branch"><div class="map-node"><strong>Packing engine</strong><span>Check several objects together.</span></div></div>
        </li>
        <li><div class="map-node hub"><strong>Fit result</strong><span>Show whether the object fits and how to angle it.</span></div></li>
      </ol></div>
    </li>
  </ol>
</figure>

## What I optimised for

- **A separate calculation library.** FitKit isolates the geometry from the interface so I can test it with known dimensions.
- **Paths as well as volume.** I check possible orientations and how an object might pass through an opening.
- **Measurement limits.** A scan gives an estimate. Tight clearances need a physical check.

## Status

In development for iOS.
