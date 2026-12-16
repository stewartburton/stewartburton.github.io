---
title: "FiscalAI"
category: "product"
status: "Development project"
order: 3
role: "Independent developer"
summary: "A prototype for organising tax documents and drafting work for an accountant to review."
stack: ["Next.js", "Drizzle", "Neon Postgres", "Cloudflare Pages/Workers", "Claude API"]
liveUrl: null
repoUrl: null
why: "The design separates extracting information from deciding what belongs in a client communication or filing."
---

## What it is

I explored how an accounting team could review documents, identify missing information and prepare draft responses.

## How it works

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Prototype</span>Preparing documents for review</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>Example documents</strong></div></li>
    <li><div class="map-node hub"><strong>Extract and classify information</strong></div></li>
    <li><div class="map-node"><strong>Prepare a draft</strong></div></li>
    <li><div class="map-node decision"><strong>Accountant checks the result</strong></div></li>
  </ol>
</figure>

## What I optimised for

- **Reviewable drafts.** The design lets a person compare a suggested response with the underlying information.
- **Model choice.** I integrated Anthropic’s Claude API to extract information from documents and prepare drafts for review.
- **Scope.** The prototype focuses on preparation and review. The accountant remains responsible for submission.

## Status

Prototype for document preparation and review.
