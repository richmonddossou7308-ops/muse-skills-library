---
id: "wikitree-profile-revision-audit"
title: "Audit when a WikiTree profile gained a claim or citation"
summary: "Use WikiTree profile history to date a profile’s creation and distinguish imported text from later source-backed edits."
kind: "platform"
scope: {"platforms": ["WikiTree"], "tasks": ["Profile Change History", "profile creation entry", "biography revisions"]}
privacy: "none"
gates: []
guardrails: [{"id": "WIKITREE-PROFILE-REVISION-AUDIT-01", "text": "Date the edit separately from the event it describes."}]
handoff: ["source-citation", "gedcom-research-export"]
checked: "2026-12-09"
checked_basis: "Read 2026-12-09"
capabilities: {"browse": ["public WikiTree profile history"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Research method", "group": "Family trees and research planning", "order": 35}
---

# Audit when a WikiTree profile gained a claim or citation

## Find the earliest visible change

According to the presenters, open a visible WikiTree profile’s change history and look for the entry that records its creation [S2† @2026-12-09], [S3† @2026-12-09]. The Roots Users Group demonstration shows the audit control and the name of the contributor on an edit [S4 @2026-12-09]. Record the creation date and contributor where the creation entry is visible. If the history starts later, label that date earliest visible change.

## Compare the edit that adds the claim

According to the presenter, use the profile history to check whether a source or template was present before an event or was added during it [S1† @2026-12-09]. The Roots Users Group demonstration shows how to open an individual edit and compare Previous Info with Changed Info [S4 @2026-12-09]. Record the first visible edit that adds the exact claim, citation or template and the preceding version that lacks it. Date the edit separately from the event it describes.

## Separate an imported biography from later citations

According to the presenters, an earlier WikiTree revision showed a GEDCOM-generated biography and a GEDCOM source line, while later revisions added citations [S1†]. Compare the earlier and later versions in the audit history [S4]. Identify the first visible citation for the exact claim. Read the underlying source before treating the edited biography as documented.

## Sources

[Source bibliography and credits](../sources/wikitree-profile-revision-audit.md).
