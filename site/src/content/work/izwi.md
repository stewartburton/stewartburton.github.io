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

```mermaid
flowchart LR
    Corpus["Bundled word collection"] --> Provider["BundledContentProvider"]
    Provider --> App["React Native app (expo-router)"]
    Provider --> WidgetiOS["iOS widget (Swift/SwiftUI)"]
    Provider --> WidgetAndroid["Android widget"]
```

## What I optimised for

- **Widget-first delivery.** I built the app around a daily entry that fits on a phone’s home screen.
- **Platform integration.** The React Native app shares content with iOS and Android widgets.
- **Content updates.** A content provider separates the bundled collection from the interface that displays it.

## Status

Available on the [App Store](https://apps.apple.com/za/app/izwi/id6761016017) and [Google Play](https://play.google.com/store/apps/details?id=app.izwi).
