---
id: "wikitree-cross-site-identifier-links"
title: "Check and add links from Wikidata and FamilySearch to WikiTree"
summary: "Choose the correct Wikidata identifier or FamilySearch web-link field for a verified WikiTree match and check the saved destination."
kind: "platform"
scope: {"platforms": ["WikiTree", "Wikidata", "FamilySearch"], "tasks": ["profile backlinks", "external identifier properties", "FamilySearch web references"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-CROSS-SITE-IDENTIFIER-LINKS-01", "text": "A reciprocal link does not add an independent source for a relationship."}]
handoff: ["evidence-proof-judgment", "familysearch-practical-record-workflows"]
checked: "2026-12-09"
checked_basis: "Read 2026-12-09"
capabilities: {"browse": ["public profile endpoints, identifier catalogue and platform help"], "local_script": [], "extensions": [], "data_transfer": ["link"], "contact": []}
router: {"section": "Research method", "group": "Family trees and research planning", "order": 31}
---

# Check and add links from Wikidata and FamilySearch to WikiTree

## Choose and check the Wikidata property

**Privacy gate:** <!-- privacy-gate: link --> Wikidata and its public readers receive the link between the item and the deceased person’s WikiTree identifier or the historical category or Space page. Follow the [privacy gate](../SKILL.md#privacy-gate) before proceeding.

According to the presenters, look up the matching Wikidata item and choose the WikiTree statement type for the subject [S1† @2026-12-09], [S2† @2026-12-09]. Review existing values to avoid adding a duplicate. Choose property P2949, **WikiTree person ID**, for a person or P7607, **WikiTree category or space**, for a matching category or Space page [S4 @2026-12-09], [S5 @2026-12-09]. After clearing the checkpoint, add the Wikidata statement using the verified identifier as its value, then reopen the saved link and check the destination [S6 @2026-12-09].

## Attach and check a FamilySearch web reference

**Privacy gate:** <!-- privacy-gate: link --> FamilySearch and the viewers of that tree receive the deceased person’s WikiTree URL, the two profiles’ association and any text entered with the link. Follow the [privacy gate](../SKILL.md#privacy-gate) before proceeding.

According to the presenters, add the backlink in FamilySearch separately, using a web link on the person’s Sources tab [S2† @2026-12-09], [S3† @2026-12-09]. The FamilySearch web instructions specify **Web Page URL**, citation, description, attachment reason and Save [S7 @2026-12-09]. After clearing the checkpoint, attach the WikiTree web reference as a compiled tree reference. Reopen the saved item and check that it leads to the intended WikiTree profile. Cite the underlying record separately for any factual claim. A reciprocal link does not add an independent source for a relationship.

## Sources

[Source bibliography and credits](../sources/wikitree-cross-site-identifier-links.md).
