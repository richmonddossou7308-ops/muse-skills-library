---
id: "wikitree-plus-profile-search"
title: "Build and audit a WikiTree+ profile search"
summary: "Use WikiTree+ field searches and unconnected reports to build a historical profile worklist and check gaps in the indexed result."
kind: "platform"
scope: {"platforms": ["WikiTree", "WikiTree+"], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-PLUS-PROFILE-SEARCH-01", "text": "A WikiTree+ result describes indexed profile data and needs a check against the live profile."}]
handoff: ["evidence-proof-judgment"]
checked: "2026-12-09"
checked_basis: "Read on 2026-12-09"
capabilities: {"browse": ["WikiTree", "WikiTree+"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Research method", "group": "Family trees and research planning", "order": 34}
---

# Build and audit a WikiTree+ profile search

## Build the query from the relevant event fields

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A profile query sends the entered names, profile identifiers and event or locality terms to WikiTree+. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting case data.

A WikiTree+ result describes indexed profile data and needs a check against the live profile. If an unqualified surname and locality search finds candidates, examine which event field supplies the place. Build a query with the birth or death field that matches the question. Once the checkpoint is clear, submit the field-specific query to WikiTree+. The published Cornwall worklists show field-qualified birth and death locations [S1 @2026-12-09].

For births in Cornwall, the published worklist pairs `birthregion=Cornwall` with `birthcountry=England`. Pair a subdivision with its country if several places share the name. Use the event that the subdivision describes and check the wording on a sample of the underlying profiles [S1 @2026-12-09].

When both a birthplace and a place of death define the question, preserve their separate conditions in the same query. The Cornwall worklist combines birth conditions with a `deathcountry` condition and uses individual `not deathcountry` terms to separate broad United Kingdom wording from named constituent countries. Check how a blank or broad death location affects a candidate before interpreting the subset [S1 @2026-12-09].

## Identify the unconnected group to investigate

Open the unconnected report for the research locality and record its visible issue date or update notice and the linked tree token. The project guidance explains that a locality report can include a branch on the strength of a member’s reported birth or death there. Identify the event and person that supply the locality. Check candidate relationship links on live profiles and use [the proof workflow](evidence-proof-judgment.md) to evaluate an independently documented connection [S2 @2026-12-09] [S3 @2026-12-09].

For research scoped to the U.S. Black Heritage Project, use the `USBH` entry in the WikiTree+ unconnected-report index. Select the appropriate report in that folder and record its scope before using it as a worklist [S4 @2026-12-09].

## Inspect the group before refining a locality

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A branch search sends the report’s tree token and any entered event or locality terms to WikiTree+. Apply the [privacy gate](../SKILL.md#privacy-gate) before submitting case data.

Once the checkpoint is clear, open the report’s linked tree search using its current token. Start with the unqualified group and compare its birth and death fields before narrowing to an event or locality. Inspect blank or broad locations before treating a restricted result as the entire branch. Retrieve the token from the current report when returning to an older worklist [S2 @2026-12-09].

## Sources

[Source bibliography and credits](../sources/wikitree-plus-profile-search.md).
