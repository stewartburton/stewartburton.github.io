---
title: "Kafka deployment assistant"
category: "enterprise"
status: "Configuration review tooling"
order: 7
role: "Workflow design and implementation"
summary: "I built a Kafka assistant that checks requests for missing details, duplicate topics and environment mismatches before preparing a proposed configuration change."
stack: ["Python", "Kafka", "GitOps", "YAML", "Wiki templates", "Vault references"]
liveUrl: null
repoUrl: null
why: "Reviewers can see the proposed diff and any validation findings together."
---

## The problem

A request for a new Kafka topic or connector starts with a developer describing what they need. The reviewer needs a specific configuration change that can be compared with existing definitions.

## My approach

I gave the request a template. My tool reads it, checks required fields and secret references, and looks for duplicate topics and inconsistent environment values. It then prepares a YAML diff for review.

## How it works

```mermaid
flowchart LR
    A["Structured request"] --> B["Validate fields and references"]
    B --> C["Compare existing definitions"]
    C --> D["Proposed YAML diff"]
    D --> E["Engineer review"]
```

## Review boundary

The engineer checks the proposed change before it goes into a pull request. Deployment remains a separate GitOps step. The checks cover known input errors, while questions about the intended configuration stay with the reviewer.
