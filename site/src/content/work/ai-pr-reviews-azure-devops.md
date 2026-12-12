---
title: "AI pull request reviews on Azure DevOps"
category: "enterprise"
status: "Live in production"
order: 1
role: "Designer, builder, and rollout owner"
summary: "I built the reviewer into Azure DevOps pipelines. Every finding had to pass a schema check. Each repository could then choose which severity levels blocked a merge."
stack: ["Python", "Azure DevOps APIs", "LLM API", "Build pipelines", "JSON Schema", "Branch policies"]
liveUrl: null
repoUrl: null
why: "Separating model output from merge policy made it possible to test a change in advisory mode, inspect its cost and disable it centrally if needed."
---

## The problem

Reviewers applied standards inconsistently across teams. Before a model could influence a merge, we needed a way to check its output, measure its cost and switch it off safely.

## How I evaluated the rollout

I piloted the reviewer in advisory mode and tracked findings by severity. I used those results to tune the prompts and severity rules before enabling merge checks one repository at a time.

I tracked adoption, cost and finding distribution in [a separate reporting system](/work/pr-review-management-reporting). Those measures describe how the system runs. Estimating accuracy would also require comparing findings against human judgements.

## The approach

I separated the model’s recommendations from the decision to block a merge. The reviewer returns structured JSON with a severity, file path, line range and rationale. The pipeline validates that structure and applies the repository’s branch policy.

## How it works

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant PR as Azure DevOps PR
    participant Pipe as Build Validation Pipeline
    participant Runner as Review Runner
    participant AI as AI Backend / Heuristic Fallback
    participant Metrics as Metrics Store

    Dev->>PR: Opens or updates pull request
    PR->>Pipe: Triggers build validation
    Pipe->>Runner: Provides source branch, target branch, PR metadata
    Runner->>Runner: Computes diff and loads standards
    Runner->>AI: Requests structured review
    AI-->>Runner: Returns JSON findings
    Runner->>Runner: Validates schema and severity rules
    Runner->>PR: Posts summary, inline comments, and status
    Runner->>Metrics: Publishes review usage and quality metrics
```

## What I built

- **Diff extractor and prompt assembler.** Pulls the unified diff from the PR, attaches the team's review standards, and constructs a deterministic prompt with explicit severity rubrics.
- **Schema-validated reviewer.** Each response goes through JSON Schema validation. The pipeline drops malformed findings. A correctly structured finding can still be wrong.
- **Heuristic fallback.** When credentials or quotas are unavailable, a deterministic linter-shaped fallback runs in place of the model so the pipeline behaves predictably.
- **Severity-aware posting.** Summary comment with overall risk, plus inline file comments for actionable findings. Critical and high findings can be wired to fail the build via branch policy; advisory findings always post but don't block.
- **Cost and usage telemetry.** Every run writes a metrics artifact: token counts, model used, finding distribution, repo and PR identifiers (sanitised). These roll up into a central store for management reporting.
- **Kill-switch and per-repo opt-in.** A central config can disable the reviewer org-wide in one commit, or scope it to a specific list of repositories.

## Rollout

Hundreds of repositories use this reviewer during build validation, with thousands of reviews per month. Each review produces a cost record, and the central configuration lets me disable the reviewer for one repository or the entire rollout.
