---
title: "Azure DevOps → GitHub migration platform"
category: "open-source"
status: "Open source"
order: 9
role: "Developer"
summary: "I built an open-source Python CLI for planning and running Azure DevOps to GitHub migrations, with inventory, dry runs and batch processing."
stack: ["Python", "Azure DevOps APIs", "GitHub APIs", "PowerShell", "GitHub Actions"]
liveUrl: null
repoUrl: "https://github.com/stewartburton/azuredevops-github-migration"
why: "A migration plan makes it easier to review scope and verify the result before switching teams to a new repository."
---

## The problem

Moving repository contents is only part of a migration. Operators need to know which repositories are in scope, how to handle work items and how to check the result.

## What I built

The CLI inventories repositories and related resources. Operators can prepare a batch plan, review a dry run and choose when to freeze or unfreeze a source repository.

## How it works

```mermaid
flowchart LR
    A["Inventory"] --> B["Plan and dry run"]
    B --> C["Select repositories"]
    C --> D["Run migration"]
    D --> E["Verify destination"]
```

## Verification

The repository includes verification tooling. I would check the destination branches, history, permissions and pipeline behaviour before cutover. Policies and build steps that differ between platforms need an explicit review.
