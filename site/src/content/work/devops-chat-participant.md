---
title: "Production incident triage in VS Code"
category: "enterprise"
status: "VS Code extension"
order: 5
role: "Extension design and implementation"
summary: "I built a TypeScript extension for GitHub Copilot Chat that gathers service health, pod events, logs and runbooks in VS Code. Engineers can inspect the evidence before confirming a proposed change."
stack: ["TypeScript", "VS Code Extension API", "GitHub Copilot Chat", "FastAPI client", "Container platform CLI"]
liveUrl: null
repoUrl: null
why: "The engineer can inspect relevant evidence and review a proposed change in the same place."
---

## Investigating an alert

On support shifts I used [my local Python toolkit](/work/devops-support-toolkit/) to compare alerts with service health, recent changes and log entries. I wanted to follow the same investigation in the editor without giving a chat response authority to change a running system.

## Separating investigation from action

I built a TypeScript chat participant that routes a question to a diagnostic check or a runbook search. The FastAPI interface exposes checks from the toolkit. An engineer can compare deployment and sync status with pod events and related log entries, then look up the relevant runbook.

## How it works

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Incident triage</span>From a question to an engineering decision</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>Ask a question in VS Code</strong></div></li>
    <li><div class="map-node hub"><strong>TypeScript extension</strong><span>Routes the question from Copilot Chat</span></div></li>
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>Search runbooks</strong><span>Find the relevant procedure.</span></div></div>
      <div class="map-branch"><div class="map-node"><strong>Run diagnostics</strong><span>Check service health, pod events and logs.</span></div></div>
    </li>
    <li><div class="map-node"><strong>Show the evidence in Copilot Chat</strong></div></li>
    <li><div class="map-node decision"><strong>Engineer reviews the next step</strong><span>Any proposed change needs confirmation.</span></div></li>
  </ol>
</figure>

## The engineer’s decision

A recent change can be a clue without being the cause. I designed a two-step workflow for operational actions. The extension first displays the proposed change. The engineer reviews it against the evidence and decides whether to confirm. The toolkit’s cleanup commands also default to a dry run and log execution.
