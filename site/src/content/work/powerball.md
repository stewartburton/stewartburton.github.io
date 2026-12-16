---
title: "Powerball ML"
category: "product"
status: "Personal project · local dashboard"
order: 10
role: "Independent developer"
summary: "A local dashboard for exploring historical South African lottery results, prize sharing and the limits of backtesting."
stack: ["Next.js", "Prisma", "PostgreSQL", "Python/FastAPI", "Dirichlet models", "Ollama"]
liveUrl: null
repoUrl: null
why: "Testing a model on historical data taught me how easily assumptions about shared prizes can change a result."
---

## What it is

I built a local statistics dashboard to explore historical draws and prize divisions. The project separates the probability of a draw from the way a prize is divided among winners.

## How it works

<figure class="flow-diagram" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Analysis</span>Exploring historical results</figcaption>
  <ol class="map-path" role="list">
    <li><div class="map-node"><strong>Historical results</strong></div></li>
    <li><div class="map-node hub"><strong>Analyse the results</strong></div></li>
    <li class="map-fork">
      <div class="map-branch"><div class="map-node"><strong>Backtest</strong></div></div>
      <div class="map-branch"><div class="map-node"><strong>Dashboard</strong></div></div>
    </li>
  </ol>
</figure>

## What I optimised for

- **Historical analysis.** I separated recorded results from model estimates so I could compare the two.
- **Backtesting.** The dashboard let me explore the effects of assumptions about shared payouts. A retrospective result cannot establish a future advantage.

## Status

Personal statistics project for local use.
