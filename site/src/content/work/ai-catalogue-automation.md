---
title: "Casino game catalogue health checks"
category: "enterprise"
status: "Working proof of concept"
order: 3
role: "Designer and builder"
summary: "I built a prototype that checked the catalogue status of thousands of casino games, saving hours of manual checks. An API sweep covered the catalogue, with deeper browser and visual checks on selected games. A separate Playwright workflow used local vision to describe and summarise on-screen game content."
stack: ["Playwright", "Local computer vision", "API checks"]
anonymised: true
liveUrl: null
repoUrl: null
why: "An API can report a game as available even when its page fails to load. The health report helped the team decide which games needed a closer look. The separate export let them review descriptions without reopening each game."
---

<figure class="catalogue-flow" aria-labelledby="catalogue-flow-title">
  <figcaption id="catalogue-flow-title"><span>Working prototype</span>Two catalogue workflows</figcaption>
  <div class="catalogue-lanes">
    <div>
      <strong id="details-title">Catalogue details</strong>
      <ol role="list" aria-labelledby="details-title">
        <li><strong>Playwright</strong><span>Open game pages and read the available text.</span></li>
        <li><strong>Page text first</strong><span>Use local vision to describe and summarise details visible only on screen.</span></li>
        <li><strong>Structured export</strong><span>Save progress so the export can resume.</span></li>
      </ol>
    </div>
    <div>
      <strong id="health-title">Catalogue health</strong>
      <ol role="list" aria-labelledby="health-title">
        <li><strong>High-volume API checks</strong><span>Check catalogue status for thousands of casino games.</span></li>
        <li><strong>Browser render checks</strong><span>Use vision to check browser screenshots of selected games for expected content.</span></li>
        <li><strong>Health report</strong><span>Assemble the evidence quickly on existing hardware.</span></li>
      </ol>
    </div>
  </div>
</figure>

## Extracting catalogue details

I used Playwright to open game pages and extract the available text. When the text left out visual details, a local vision model described and summarised what it saw on screen. I saved progress as the export ran so it could resume from the last checkpoint after an interruption.

## Checking catalogue health

I used a broad API sweep to check which games the catalogue listed as available. For selected games, I also opened the page in a browser and used a vision model to check screenshots for the expected content. I combined those results with other signals to assess whether the page had loaded.

The prototype assembled the health report quickly on the hardware we already had. Automating the checks saved hours of manual work.
