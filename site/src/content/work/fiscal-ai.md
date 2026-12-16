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

```mermaid
flowchart LR
A["Example documents"] --> B["Extraction and classification"]
    B --> C["Draft for review"]
    C --> D["Accountant checks the result"]
```

## What I optimised for

- **Reviewable drafts.** The design lets a person compare a suggested response with the underlying information.
- **Model choice.** I integrated Anthropic’s Claude API to extract information from documents and prepare drafts for review.
- **Scope.** The prototype focuses on preparation and review. The accountant remains responsible for submission.

## Status

Prototype for document preparation and review.
