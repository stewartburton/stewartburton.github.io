---
title: "Documentation portfolio reporting"
category: "enterprise"
status: "Read-only reporting"
order: 8.2
role: "End-to-end design and implementation"
summary: "I built a company-wide documentation reporting system for thousands of repositories. It reviewed each repository individually. Each maturity rating followed the same rules and relied on evidence tied to a specific source revision. Incomplete, unavailable and deferred reviews stayed visible."
stack: ["Read-only inventory", "Revision checks", "Deterministic rules", "Static reporting"]
anonymised: true
liveUrl: null
repoUrl: null
why: "A team can see where the documentation needs attention and where there is too little evidence to judge it. A team association alone does not establish ownership."
---

<figure class="case-flow" aria-labelledby="flow-title">
  <figcaption id="flow-title"><span>Read-only reporting</span>Which reviews can we rely on?</figcaption>
  <ol role="list">
    <li><strong>Inventory the work</strong><span>Collect the items in scope without changing their source records.</span></li>
    <li><strong>Check the revision</strong><span>Validate which source revision each review actually covers.</span></li>
    <li><strong>Apply consistent rules</strong><span>Use the same evidence requirements to assess documentation maturity.</span></li>
    <li><strong>Generate a static report</strong><span>Keep incomplete, stale and unavailable reviews visible.</span></li>
  </ol>
</figure>

## Keeping gaps in view

A report based only on completed reviews can hide the areas that most need attention. I built the inventory first, then checked which items had usable review evidence. An incomplete review, an unavailable review and a review of an older revision remain distinguishable.

## Making the assessment reproducible

I tied each review to the revision it assessed. I used deterministic rules to assess maturity from validated evidence and generated a static report. The reporting workflow reads the source records without changing them.

## Separating association from ownership

I kept team associations distinct from confirmed ownership. That lets a reviewer follow up with a likely contact without presenting an inference as an assignment.

The [documentation assistant](/work/source-grounded-documentation/) handles the separate task of checking and updating individual guides.
