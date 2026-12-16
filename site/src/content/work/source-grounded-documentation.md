---
title: "Source-grounded documentation assistant"
category: "enterprise"
status: "Reusable AI skill"
order: 8.1
role: "Design, implementation and delivery"
summary: "I built and shipped an AI skill that checks documentation against source code and tests, writes for different readers and revisits the evidence when the code changes."
stack: ["AI skills", "Source analysis", "Test evidence", "Technical writing", "Diagrams"]
anonymised: true
liveUrl: null
repoUrl: null
why: "When code changes, the skill shows which claims and diagrams need another look. Reviewers can trace them to the implementation and update the documentation without starting from scratch."
---

<figure class="case-flow" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Documentation skill</span>From code to maintained guidance</figcaption>
  <ol role="list">
    <li><strong>Assess the existing guide</strong><span>Identify the reader, the task and the claims that need checking.</span></li>
    <li><strong>Trace the behaviour</strong><span>Follow the code and tests through successful and unsuccessful outcomes.</span></li>
    <li><strong>Write for the reader</strong><span>Tie the explanation and diagram to the supporting evidence.</span></li>
    <li><strong>Revisit changed behaviour</strong><span>Check the guidance against the relevant source revision.</span></li>
  </ol>
</figure>

## A distinction that changes the instructions

A system can accept a request before it finishes the work. A guide that treats acceptance as completion can leave an operator checking the wrong signal. I designed the skill to trace what confirms the final result and account for meaningful failure paths.

## Designing a reusable skill

I built and shipped a skill for assessing, writing and maintaining documentation. It connects statements and diagram steps to source code and tests. The same evidence can support an operator’s verification steps and a developer’s explanation of the implementation.

## Keeping the evidence current

I made the review sensitive to source revisions. When the implementation changes, the skill can revisit the affected claims and diagrams. I also built [a read-only report for tracking documentation reviews](/work/documentation-portfolio-reporting/).
