---
title: "GitHub Copilot review rollout"
category: "enterprise"
status: "Rollout tooling"
order: 2
role: "Tool design and implementation"
summary: "I built a separate GitHub Copilot rollout tool that uses repository history to draft review instructions. Engineers can inspect and amend the guidance in a pull request."
stack: ["Python", "GitHub APIs", "GitHub Copilot", "Rulesets", "GitHub Actions"]
liveUrl: null
repoUrl: null
why: "A team can inspect the proposed instructions, change them and approve them in its usual review process."
---

## The problem

I independently designed, built and rolled out OpenAI-powered code review across Azure DevOps and GitHub. Rolling out GitHub Copilot review posed a separate problem. A shared standard needs local context, and repository owners need a way to review what the assistant will be asked to do.

## The approach

I used repository structure, configuration and previous review comments to draft Copilot instructions. I added a second model pass to critique the draft before the tool opens a pull request. The engineer reviewing the change decides what belongs in the repository.

## How it works

```mermaid
flowchart TD
    A["Repository List"] --> B["Collect Repo Data"]
    B --> C["Build Generation Prompt"]
    C --> D["Generate Copilot Instructions"]
    D --> E["Second AI Review Pass"]
    E --> F["Open instructions PR"]
    F --> G["Human review and merge"]
    G --> H["Notify Team"]
    H --> I["Configure ruleset"]
    I --> J["Track Adoption"]

    B --> B1["File Tree"]
    B --> B2["Recent PRs"]
    B --> B3["Review Comments"]
    B --> B4["Config Files"]
```

## What I built

- A collector for the files and review history used to draft instructions.
- A generator that proposes instructions and opens a pull request for human review.
- A way to prepare review rules separately and track pending, merged and skipped repositories.

## How it differs from the Azure DevOps reviewer

This tool prepares guidance for GitHub Copilot. GitHub Models is a separate provider option for the [Azure DevOps reviewer](/work/ai-pr-reviews-azure-devops/). Enabling Copilot review is a separate decision for the repository owner.

The rollout tracker feeds [engineering reporting](/work/pr-review-management-reporting/). The dashboards show activity across both platforms. GitHub rulesets and Azure DevOps branch policies remain separate.
