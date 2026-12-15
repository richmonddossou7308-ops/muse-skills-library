---
id: "wikitree-record-annotation-audit"
title: "Locate a register entry with WikiTree Record Annotator"
summary: "Follow existing WikiTree-linked image frames to verify an entry and assess a suggested citation."
kind: "platform"
scope: {"platforms": ["WikiTree", "WikiTree+", "WikiTree Record Annotator"], "tasks": ["Riksarkivet", "Matricula Online"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-RECORD-ANNOTATION-AUDIT-01", "text": "Treat the frame as a locator for the entry."}]
handoff: ["source-citation", "evidence-proof-judgment"]
checked: "2026-12-09"
checked_basis: "Read on 2026-12-09"
capabilities: {"browse": ["historical register images and WikiTree profiles"], "local_script": [], "extensions": ["WikiTree Record Annotator"], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Research method", "group": "Family trees and research planning", "order": 36}
---

# Locate a register entry with WikiTree Record Annotator

## Find the marked register entry

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The WikiTree Record Annotator can read the open archive image locator and linked WikiTree profile identifiers. Apply the [privacy gate](../SKILL.md#privacy-gate) before you open a historical register image with the extension enabled.

On a Riksarkivet or Matricula Online image in a supported Chrome or Chromium browser, hover over an existing frame to see its linked profile, then open the profile from the frame [S1 @2026-12-09]. Treat the frame as a locator for the entry. Compare the name, event and date in the register with the profile before using the association. The extension's manifest identifies the archive and WikiTree pages it can access [S2 @2026-12-09].

## Check which person a frame identifies

An existing annotation can cover several regions of one image, including a name broken across lines. WikiTree+ stores the annotations, and the extension positions each frame by image coordinates [S1 @2026-12-09]. When two frames overlap, check the linked profile and read enough of the entry to distinguish the people by their recorded roles.

## Check a proposed citation

On the profile, an indicator beside **Sources** can open copyable citation suggestions for annotated records absent from its citations [S1 @2026-12-09]. Open the register image and record the precise locator and the statement it supports in your research notes.

## Sources

[Source bibliography and credits](../sources/wikitree-record-annotation-audit.md).
