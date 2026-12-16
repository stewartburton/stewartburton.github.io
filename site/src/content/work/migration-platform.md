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

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Azure DevOps → GitHub</span>Planning and checking a migration</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>Inventory</strong><span>List source repositories and related resources.</span></div></li>
    <li><div class="map-node"><strong>Plan and dry run</strong><span>Preview the batch before making changes.</span></div></li>
    <li><div class="map-node decision"><strong>Select repositories</strong><span>Confirm which repositories to include.</span></div></li>
    <li><div class="map-node hub"><strong>Run the migration</strong><span>Move the selected repositories to GitHub.</span></div></li>
    <li><div class="map-node"><strong>Verify the destination</strong><span>Compare the branch names and check the history before cutover.</span></div></li>
  </ol>
</figure>

## Verification

The repository includes verification tooling. I would check the destination branches, history, permissions and pipeline behaviour before cutover. Policies and build steps that differ between platforms need an explicit review.
