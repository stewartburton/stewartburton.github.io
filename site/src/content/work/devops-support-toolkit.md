---
title: "DevOps support toolkit"
category: "enterprise"
status: "Used locally on support shifts"
order: 4
role: "Toolkit design and implementation"
summary: "I built a Python toolkit and used it locally during support shifts to compare Dynatrace alerts with Elasticsearch logs, deployment state and service health."
stack: ["Python", "FastAPI", "PowerShell", "Container platform CLI", "GitOps APIs", "Search APIs"]
liveUrl: null
repoUrl: null
why: "A repeatable set of checks lets me compare the alert with logs and deployment state while I investigate."
---

## The problem

During a support shift I often needed to connect an alert to recent changes, service health and log entries. The evidence was spread across different tools.

## The approach

I built a command-line toolkit and used it locally for several months while on support. It brought Dynatrace alerts and Elasticsearch log searches into the same investigation. I wrote the checks once and returned structured results through both a command line and a FastAPI interface. The [VS Code assistant](/work/devops-chat-participant/) could use the same diagnostic checks.

## How it works

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Support toolkit</span>Two interfaces, one set of checks</figcaption>
  <ol class="map-path" role="list">
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>Local command line</strong><span>Used on support shifts</span></div></div>
      <div class="map-branch"><div class="map-node"><strong>FastAPI</strong><span>Available to the editor extension</span></div></div>
    </li>
    <li><div class="map-node hub"><strong>Python diagnostics</strong></div></li>
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>System state</strong><span>Service health and deployment status</span></div></div>
      <div class="map-branch"><div class="map-node"><strong>Alerts and logs</strong><span>Dynatrace alerts and Elasticsearch queries</span></div></div>
      <div class="map-branch"><div class="map-node"><strong>Runbooks</strong><span>Relevant support procedures</span></div></div>
    </li>
    <li><div class="map-node decision"><strong>Engineer decides what to investigate next</strong></div></li>
  </ol>
</figure>

## How I used it

I could start from an alert, look for related log entries and check the deployment state. The toolkit suggested follow-up checks, and I chose what to investigate next.

I made dry runs the default for cleanup commands. Execution requires explicit confirmation and creates an audit record. Those controls were separate from the read-only diagnostic workflow.
