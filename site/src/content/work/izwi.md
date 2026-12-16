---
title: "Izwi"
category: "product"
status: "Live · iOS + Android"
order: 7
role: "Independent developer"
summary: "A daily South African word or phrase on the home screen, with pronunciation, context and favourites in the app."
stack: ["Expo/React Native", "Swift/SwiftUI (iOS widget)", "Android widget", "TypeScript"]
liveUrl: "https://apps.apple.com/za/app/izwi/id6761016017"
repoUrl: null
why: "A home-screen widget makes it possible to discover a word without remembering to open a dictionary app."
---

## What it is

Izwi introduces a South African word or phrase through a home-screen widget. The app adds context, pronunciation and a way to keep favourites.

## How it works

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Local data</span>One word collection, three views</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>Bundled word collection</strong></div></li>
    <li><div class="map-node hub"><strong>BundledContentProvider</strong></div></li>
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>React Native app</strong><span>Expo Router</span></div></div>
      <div class="map-branch"><div class="map-node"><strong>iOS widget</strong><span>Swift and SwiftUI</span></div></div>
      <div class="map-branch"><div class="map-node"><strong>Android widget</strong></div></div>
    </li>
  </ol>
</figure>

## What I optimised for

- **Widget-first delivery.** I built the app around a daily entry that fits on a phone’s home screen.
- **Platform integration.** The React Native app shares content with iOS and Android widgets.
- **Content updates.** A content provider separates the bundled collection from the interface that displays it.

## Status

Available on the [App Store](https://apps.apple.com/za/app/izwi/id6761016017) and [Google Play](https://play.google.com/store/apps/details?id=app.izwi).
