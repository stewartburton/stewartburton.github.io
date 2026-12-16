---
title: "Fettle"
category: "product"
status: "Live · iOS + Android"
order: 1
role: "Independent developer"
summary: "I built an iOS and Android inventory app with separate AI routes for single tools, groups of tools, receipts and questions about the owner’s inventory. I benchmarked recognition, latency and cost before choosing a route."
stack: ["Cloudflare Workers", "OpenAI", "Anthropic", "Hono", "D1", "R2", "Expo/React Native"]
liveUrl: "https://fettle.tools"
repoUrl: null
why: "A model can draw a tighter box around the wrong tool. I scored recognition separately from crop quality so that cost and speed could be weighed against the risk of missing an item."
---

## Choosing the right model for each task

I shipped the mobile clients and the backend API. The selected scan mode determines which model receives an image. A question about the collection follows a separate path grounded in the owner’s inventory.

- **One tool.** OpenAI handles identification first. A timeout, error or unusable answer can trigger an Anthropic retry within the original time budget.
- **Multiple tools.** I kept the existing Anthropic model after comparing recognition, crop quality, response time and estimated cost.
- **Receipts.** I paired an Anthropic model with receipt-specific instructions. I tested the product family, amount, manufacturer and date separately because a correct total can hide a wrong item.

## How it works

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Vision and retrieval</span>How Fettle routes each request</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>iOS or Android app</strong><span>Take a photo or ask about the inventory.</span></div></li>
    <li><div class="map-node hub"><strong>Cloudflare Worker</strong><span>Hono routes scans by mode and questions to the inventory.</span></div></li>
    <li class="map-fork">
      <div class="map-branch"><ol class="map-path" role="list">
        <li><div class="map-node"><strong>One tool</strong><span>OpenAI analyses the photo.</span></div></li>
        <li><div class="map-node"><strong>Conditional retry</strong><span>Anthropic can retry within the original time limit.</span></div></li>
      </ol></div>
      <div class="map-branch"><div class="map-node"><strong>Multiple tools or a receipt</strong><span>Anthropic uses instructions for the selected task.</span></div></div>
      <div class="map-branch"><ol class="map-path" role="list">
        <li><div class="map-node"><strong>Ask your toolbox</strong><span>Use the owner’s inventory in D1.</span></div></li>
        <li><div class="map-node"><strong>Grounded answer</strong><span>Refer to the tools the owner has recorded.</span></div></li>
      </ol></div>
    </li>
  </ol><div class="map-notes"><strong>Storage</strong><ul role="list"><li>D1 · tools, batteries and loans</li><li>R2 · photos and receipts</li></ul></div>
</figure>

## Why I kept the more expensive multi-tool model

I ran 13 fully labelled cases twice. I counted a match only when the model identified the tool family and assigned it to the right source photo. Across 92 reference observations, the existing model matched all 92 in 104 detections. The candidate matched 76 in 84 detections.

The candidate drew tighter crops and returned fewer extra detections. Across the wider 30 scans per model, its estimated cost per scan was about 7% lower. I kept the original because a user can discard an extra suggestion during review, while a missing tool can go unnoticed.

## Testing answers against the inventory

An answer could name the right tool but link to a different one. I moved brand counts into code, gave the model typed inventory fields and short record references, then checked the answer and its linked records separately.

I ran the same 28 questions twice against one inventory for each version. The number of answers passing all applicable factual and link checks rose from 52 out of 56 to 56 out of 56. That result describes this test set. It leaves other inventories and question types to test.

## Status

Available on the [App Store](https://apps.apple.com/za/app/fettle-tool-inventory/id6788440954) and [Google Play](https://play.google.com/store/apps/details?id=tools.fettle.app).
