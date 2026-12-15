---
id: "wikitree-cemetery-category-audit"
title: "Reconcile a WikiTree cemetery category with Find a Grave"
summary: "Compare WikiTree+ cemetery reports, distinguish cemetery and memorial identifiers, and document verified cemetery links and category gaps."
kind: "platform"
scope: {"platforms": ["WikiTree", "WikiTree+", "Find a Grave"], "tasks": []}
privacy: "none"
gates: []
guardrails: [{"id": "WIKITREE-CEMETERY-CATEGORY-AUDIT-01", "text": "A cemetery category and a memorial link cover different sets of profiles."}]
handoff: ["burial-evidence-packet"]
checked: "2026-12-09"
checked_basis: "Read on 2026-12-09"
capabilities: {"browse": ["cemetery reports, categories and burial evidence"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Research method", "group": "Family trees and research planning", "order": 30}
---

# Reconcile a WikiTree cemetery category with Find a Grave

## Choose the report for the starting evidence

A cemetery category and a memorial link cover different sets of profiles. In WikiTree+, start with WikiTree Cemeteries when your starting point is a category. Use FindAGrave Cemeteries when your starting point is a cemetery named in a profile’s memorial link. Choose the locality and check any Others grouping when the place is absent from the named list [S1 @2026-12-09] [S2 @2026-12-09].

## Read partial and complete coverage in context

In the FindAGrave Cemeteries report, inspect No Category in the relevant Partial Cemeteries report for linked memorials whose indexed profile row has no cemetery category. Record the cemetery ID and individual memorial ID separately. Read Complete Cemeteries as agreement within the report’s indexed set. Use independent burial sources when deciding who was buried in the cemetery [S3 @2026-12-09] [S4 @2026-12-09].

## Identify which association needs checking

On the category side, use Empty, Unlinked or Multiple Categories entries to locate differing category coverage. On the Find a Grave side, use a Missing or Unlinked entry to look for an equivalent existing cemetery category. A No Findagrave Memorial Defined row identifies a missing profile link in the category report. Compare the category and memorial evidence separately and retain unresolved alternatives when two grounds or two links could refer to the profile [S1 @2026-12-09] [S2 @2026-12-09] [S6 @2026-12-09].

## Verify the cemetery name and locality

Record the cemetery’s documented name and actual locality. Use a cemetery publication or other independent evidence when a memorial label gives a different place. Compare alternate names and check whether state and local project conventions use a town, county or parish, especially for grounds outside incorporated limits [S5 @2026-12-09].

## Check the existing category details

When a possible category is present, inspect its CategoryInfoBox Cemetery or displayed fields. Compare the documented cemetery name and alternate names, the locality and the parent grouping. In the project guidance, parent identifies the lowest grouping category, location identifies the cemetery’s actual locality and coordinate holds decimal coordinates when known. Record the discrepancy and the evidence needed to resolve it [S5 @2026-12-09].

## Check the cemetery link against the cemetery identifier

Compare the category’s Find a Grave link with the number in the verified cemetery URL. The project’s `findagraveID` field uses that cemetery number. Its `spacepage` field names the separate cemetery Space Page. Follow the links already displayed and check that they reach the same cemetery. For proof of a person’s burial, follow the [burial evidence workflow](burial-evidence-packet.md) [S3 @2026-12-09] [S5 @2026-12-09].

## Compare reports from the same scope

Record the report date, report side and locality separately from the evidence you read on a profile or memorial. When a later report is available, compare the same locality and report side. Use the report’s change indications to locate rows to recheck. Confirm any changed category or link in the current record before interpreting the change [S1 @2026-12-09] [S2 @2026-12-09].

## Sources

[Source bibliography and credits](../sources/wikitree-cemetery-category-audit.md).
