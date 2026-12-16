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

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Configuration review</span>From a Kafka request to a proposed change</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>Structured request</strong><span>Describe the topic or connector in the request template.</span></div></li>
    <li><div class="map-node"><strong>Validate the request</strong><span>Check required fields, environment and secret references.</span></div></li>
    <li><div class="map-node"><strong>Compare definitions</strong><span>Look for a matching topic or a configuration conflict.</span></div></li>
    <li><div class="map-node hub"><strong>Proposed YAML diff</strong><span>Show the change alongside the validation findings.</span></div></li>
    <li><div class="map-node decision"><strong>Engineer reviews the proposal</strong><span>Deployment is a separate GitOps step.</span></div></li>
  </ol>
</figure>

## Review boundary

The engineer checks the proposed change before it goes into a pull request. Deployment remains a separate GitOps step. The checks cover known input errors, while questions about the intended configuration stay with the reviewer.
