---
title: "Engineering analytics and AI review reporting"
category: "enterprise"
status: "Engineering analytics"
order: 8
role: "Grafana deployment, dashboard and data pipeline design"
summary: "I deployed and configured Grafana on OpenShift and built dashboards for AI code review. A separate weekly collector writes to PostgreSQL. I corrected inflated counts in the review runner and in historical reporting without changing the original records."
stack: ["PostgreSQL", "Grafana", "Python", "OpenShift", "Azure DevOps", "GitHub"]
anonymised: true
liveUrl: null
repoUrl: null
why: "The team can investigate changes in review activity, severity and cost without treating repeated comments as new findings. The original records remain available for audit."
---

<figure class="case-flow" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Data quality</span>Counting distinct review findings</figcaption>
  <ol role="list">
    <li><strong>Prevent repeat comments</strong><span>Suppress repeated findings in the review runner before collection.</span></li>
    <li><strong>Collect overlapping periods</strong><span>Revisit recent runs each week and update matching PostgreSQL records.</span></li>
    <li><strong>Correct historical counts</strong><span>Use a SQL view to count distinct findings and retain the raw history.</span></li>
    <li><strong>Query the results</strong><span>Grafana runs in a pod on OpenShift with read-only access to PostgreSQL reporting data. A separate sync updates dashboard definitions.</span></li>
  </ol>
</figure>

## Why the numbers were inflated

A review could repeat a finding on a later run. Counting each comment made the dashboard overstate how many distinct findings engineers needed to investigate. I changed the review runner to suppress repeats before collection. For existing records, I built a SQL view that deduplicates findings without rewriting the audit trail.

## Designing the collection pipeline

I designed and built a weekly Python collector with an overlapping lookback period. It inserts new runs into PostgreSQL and updates matching runs, so collecting the same period again does not create extra run records. I kept those writes separate from the read-only queries that feed the dashboards.

## Updating dashboards

I configured Grafana to run in a pod on OpenShift. The Grafana Operator reconciles dashboard and data source definitions, so I could apply changes with a sync instead of editing panels by hand. The sync updates configuration independently of the weekly collection of review data.

## Interpreting the dashboards

Engineering leads can compare review activity across Azure DevOps and GitHub and inspect Azure DevOps token usage, cost and severity. The two platforms retain their own merge policies.

I kept incidents and response sessions separate. They measure different events, and a trend in either one cannot establish the effect of AI review.
