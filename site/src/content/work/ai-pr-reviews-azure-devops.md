---
title: "OpenAI code review across Azure DevOps and GitHub"
category: "enterprise"
status: "Production rollout"
order: 1
role: "Review design, integration and rollout"
summary: "I independently designed, built and rolled out OpenAI-powered code review across both platforms. I translated company engineering standards into prompts and refined reusable review requirements in SKILL.md."
stack: ["OpenAI API", "Python", "Azure DevOps", "GitHub", "JSON Schema", "Branch policies", "GitHub Models"]
liveUrl: null
repoUrl: null
why: "A reviewer can flag a possible defect. The engineering team decides which findings justify a merge check and how to turn that check off."
---

## Designing a review engineers can act on

I wrote prompts that turn coding conventions and company engineering standards into criteria for reviewing a change. I refined reusable requirements in `SKILL.md`. For each finding, I wanted an engineer to see the affected lines, the risk and the reasoning behind the severity.

Flagship OpenAI models analyse the changes. I designed the review criteria across Azure DevOps and GitHub, then handled integration and enforcement separately for each platform.

## From model output to an Azure DevOps check

I built the integration in Python. The review runner combines the diff with the relevant standards and asks the model for structured findings. It validates each finding against JSON Schema, rejecting malformed output before it reaches the pull request.

The runner posts inline comments and a check result. Repository settings determine the severity threshold. Branch policy determines whether that check must pass before a merge. A finding can be valid JSON and still be wrong, so I inspected examples before tuning the prompts and thresholds.

## Starting in advisory mode

I collected feedback without blocking merges first. I then enabled required checks one repository at a time and added a central switch to disable enforcement. [Review dashboards](/work/pr-review-management-reporting/) let engineering leads compare usage, cost and severity trends as the rollout expanded.

## How it works

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Review sequence</span>From pull request to review findings</figcaption>
  <div class="sequence-map">
    <div class="seq-labels" aria-hidden="true">
      <strong>Developer</strong>
      <strong>Azure DevOps PR</strong>
      <strong>Build validation pipeline</strong>
      <strong>Review runner</strong>
      <strong>Model provider</strong>
      <strong>Metrics store</strong>
    </div>
    <ol role="list">
      <li class="seq-forward" style="--start:0;--end:1"><span class="seq-actors">Developer → Azure DevOps PR</span><span class="seq-action">Open or update a pull request</span><i aria-hidden="true"></i></li>
      <li class="seq-forward" style="--start:1;--end:2"><span class="seq-actors">Azure DevOps PR → Build validation pipeline</span><span class="seq-action">Trigger build validation</span><i aria-hidden="true"></i></li>
      <li class="seq-forward" style="--start:2;--end:3"><span class="seq-actors">Build validation pipeline → Review runner</span><span class="seq-action">Pass source branch, target branch and PR metadata</span><i aria-hidden="true"></i></li>
      <li class="seq-self" style="--start:3;--end:3"><span class="seq-actors">Review runner</span><span class="seq-action">Compute the diff and load coding standards</span><i aria-hidden="true"></i></li>
      <li class="seq-forward" style="--start:3;--end:4"><span class="seq-actors">Review runner → Model provider</span><span class="seq-action">Request a structured review</span><i aria-hidden="true"></i></li>
      <li class="seq-back" style="--start:3;--end:4"><span class="seq-actors">Model provider → Review runner</span><span class="seq-action">Return JSON findings</span><i aria-hidden="true"></i></li>
      <li class="seq-self" style="--start:3;--end:3"><span class="seq-actors">Review runner</span><span class="seq-action">Validate the response schema and apply severity rules</span><i aria-hidden="true"></i></li>
      <li class="seq-back" style="--start:1;--end:3"><span class="seq-actors">Review runner → Azure DevOps PR</span><span class="seq-action">Post the summary, inline comments and status</span><i aria-hidden="true"></i></li>
      <li class="seq-forward" style="--start:3;--end:5"><span class="seq-actors">Review runner → Metrics store</span><span class="seq-action">Record usage, cost and finding severity</span><i aria-hidden="true"></i></li>
    </ol>
  </div>
</figure>

## Provider choices and fallback

I integrated GitHub Models as an alternative provider. For quota limits I also provided a deterministic fallback. It applies a narrower set of rules and cannot assess the full context of a change.

## The separate GitHub Copilot workflow

I built [rollout tooling for GitHub Copilot](/work/ai-pr-reviews-github-copilot/) that proposes repository-specific review guidance through a pull request. Engineers review that guidance and repository owners decide how to configure GitHub rulesets. The reporting view spans platforms, while each platform retains its own enforcement controls.
