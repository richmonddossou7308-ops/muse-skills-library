---
id: "wikitree-suggestions-profile-audit"
title: "Audit WikiTree profile suggestions as a worklist"
summary: "Compare WikiTree+ suggestions within their report scope, verify the competing evidence and diagnose a stale or merged memorial link."
kind: "platform"
scope: {"platforms": ["WikiTree", "WikiTree+", "Find a Grave"], "tasks": ["Data Doctors", "suggestion status"]}
privacy: "none"
gates: []
guardrails: [{"id": "WIKITREE-SUGGESTIONS-PROFILE-AUDIT-01", "text": "Resolve the specific discrepancy in your research notes before acting on the suggestion."}]
handoff: ["burial-evidence-packet", "evidence-proof-judgment"]
checked: "2026-12-09"
checked_basis: "read 2026-12-09"
capabilities: {"browse": ["public suggestions reports, public historical profiles and original records"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Research method", "group": "Family trees and research planning", "order": 37}
---

# Audit WikiTree profile suggestions as a worklist

## Identify the report and its population

Copy the named population, the issue number and your observation date from the WikiTree+ report. Its headings distinguish reports for all profiles, an orphans challenge and a geographic population such as Ireland [S2] [S3] [S4]. According to the September 2023 explanation, grouped suggestion counts were prepared for particular reports [S1†]. Compare counts only after matching the population, issue and report generation.

## Check the profile and report on separate dates

If a recent change seems to be missing, compare the affected field on the available historical profile with the corresponding report row. According to the December 2022 and September 2023 explanations, the report lists and search data followed a database import, with the creation time varying by report [S5†] [S1†]. The public report describes removal of processed rows with a database update [S2]. Record when each view was observed and recheck after a fresh generation before judging a mismatch.

## Verify the field the report flags

Resolve the specific discrepancy in your research notes before acting on the suggestion. Read the issue description and difficulty. Open the issue-specific Help or worked example where the report provides one [S2] [S7]. According to the walkthrough, investigate each flag before changing a profile [S6†]. For a birth-date discrepancy, preserve the two values and identify the original record that can discriminate between them. The 575 report is a flag for different birth dates [S7]. Use [the proof workflow](evidence-proof-judgment.md) to judge the competing evidence.

## Trace a merged memorial link as a lead

For a report flag about a merged Find a Grave memorial, record the cited Memorial ID and follow the available public link. If you can identify a surviving ID, compare the destination memorial’s person, dates and cemetery with the profile and [burial evidence](burial-evidence-packet.md). Preserve both IDs in your research notes when available [S3] [S9]. According to the December 2025 demonstration, an unresolved memorial reference turned out to involve a merge [S8†]. Leave the link’s destination unresolved if the original or replacement memorial cannot be identified.

## Sources

[Source bibliography and credits](../sources/wikitree-suggestions-profile-audit.md).
