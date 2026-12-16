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

```mermaid
flowchart LR
    A["Question in VS Code"] --> B["TypeScript extension"]
    B --> C["Runbook search"]
    B --> D["Diagnostic checks"]
    C --> E["Evidence in Copilot Chat"]
    D --> E
    E --> F["Engineer reviews next step"]
```

## The engineer’s decision

A recent change can be a clue without being the cause. I designed a two-step workflow for operational actions. The extension first displays the proposed change. The engineer reviews it against the evidence and decides whether to confirm. The toolkit’s cleanup commands also default to a dry run and log execution.
