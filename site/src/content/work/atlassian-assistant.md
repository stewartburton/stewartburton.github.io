---
title: "AI tools for Confluence documentation and Jira tasks"
category: "enterprise"
status: "AI assistant"
order: 6
role: "Design and implementation"
summary: "I built tools for the company’s existing Confluence and Jira setup. Engineers can find and create Confluence documentation, search Jira issues and create or update Jira tasks. The tools support natural language and slash commands, with workflows in Codex, VS Code and the terminal."
stack: ["Python", "TypeScript", "Language models", "Codex", "VS Code", "Command-line tools"]
anonymised: true
liveUrl: null
repoUrl: null
why: "Engineers can check for related work before opening another ticket and create a Confluence page to document what they learned. For changes that require approval, they can compare the saved result with the draft they approved."
---

<figure class="case-flow" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Human approval</span>From draft to verified change</figcaption>
  <ol role="list">
    <li><strong>Check for related work</strong><span>Search with the user’s permissions. Before creating a Jira task, check for similar tickets.</span></li>
    <li><strong>Review the page or task</strong><span>Show the new Confluence page or proposed Jira change. Ask the user to approve the exact content and destination.</span></li>
    <li><strong>Apply one approved change</strong><span>Accept a short-lived confirmation once, even with concurrent requests.</span></li>
    <li><strong>Read the result back</strong><span>Compare the saved record or attachment with the approved change.</span></li>
  </ol>
</figure>

## Finding and creating documentation

Engineers can look up a guide or create a new Confluence page. I built the authenticated command-line tool to work within the caller’s existing permissions.

## Drafting Jira tasks

A natural-language search returns relevant Jira issues. Before creating a new Jira task, the tools check for similar tickets to help prevent duplicates. When drafting a task, they suggest two estimates for the engineer to review, one in story points and one in work hours.

## Keeping the user in control

For changes that require approval, I built a preview of the exact content and destination. The tool binds the confirmation to that change, then reads back the saved record or attachment to verify the result.

## What I changed for concurrent uploads

I reproduced a concurrency issue in attachment uploads. I made each confirmation short-lived and claimed it atomically so the same approval could not be used twice. For uploads, I bound approval to a digest of the file and used names designed to avoid collisions.

Separate approvals can still authorise independent changes. I used version checks for edits.

## What I checked

I tested independent confirmations, attempts to reuse a confirmation and cases where the saved result could not be verified. In that last case, the user needs to know the outcome is uncertain.
