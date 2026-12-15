---
id: "wikitree-fan-chart-sourcing-audit"
title: "Triage WikiTree pedigree sources in the Fan Chart"
summary: "Use WikiTree Tree Apps to triage source and style flags across a historical pedigree and select the profiles whose sources need inspection."
kind: "platform"
scope: {"platforms": ["WikiTree", "BioCheck"], "tasks": ["Bio Check status", "pedigree source flags"]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "WIKITREE-FAN-CHART-SOURCING-AUDIT-01", "text": "Treat every chart status as a prompt to inspect a profile or source"}]
handoff: ["evidence-proof-judgment", "dna-comparison-controls"]
checked: "2026-12-09"
checked_basis: "read 2026-12-09"
capabilities: {"browse": ["published guides and historic records"], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": []}
router: {"section": "Research method", "group": "Family trees and research planning", "order": 38}
---

# Triage WikiTree pedigree sources in the Fan Chart

## Load the historical chart and choose what to flag

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The WikiTree Tree Apps chart query sends the deceased focus profile’s ID to WikiTree and retrieves accessible profile details, relationships and biographies. Check the people and data in scope under the [privacy gate](../SKILL.md#privacy-gate) before loading a chart.

Open the deceased focus profile in the Tree Apps Fan Chart. In chart settings, enable Highlights and choose the Bio Check option for missing sources or style issues. Record which option produced your worklist [S2] [S3]. According to the August 2023 preview, the older standalone chart opened in that demonstration lacked these Tree Apps controls [S1†].

## Read the Bio Check status legend

Use the Bio Check status colour mode and read its legend. First see whether the sector actually contains a profile. Separate an empty sector, an occupied sector whose Bio Check status is unknown, and an occupied sector with a source or style flag. A pass records that the app found sources under its checks. Treat every chart status as a prompt to inspect a profile or source [S3 @2026-12-09].

## Inspect an eligible flagged profile

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Opening the person pop-up’s Bio Check link sends the selected deceased ancestor’s profile ID to the WikiTree-hosted BioCheck app for a biography check. Apply the [privacy gate](../SKILL.md#privacy-gate) before opening that link.

Open the Bio Check link for the flagged deceased ancestor after clearing its checkpoint. The chart’s published person pop-up links to an automatically started check of that individual [S3]. According to the August 2023 preview, the check could identify the specific style issue [S1†]. Use the biography and the evidence cited there to decide which issue belongs on the worklist.

## Use badges as filters on the displayed pedigree

Choose a category, sticker or Bio Check badge to locate profiles to inspect. Use a DNA confirmed badge as a cue to read the recorded parental status of that ancestor. The code checks the corresponding father or mother status on the child’s profile. Evaluate the link using [the actual comparison and documentary evidence](dna-comparison-controls.md) [S3 @2026-12-09].

## Use inheritance highlights to choose links to inspect

According to the May 2025 walkthrough, Highlights offers Y-DNA, mitochondrial DNA and X-chromosome paths individually or together [S4†]. The published chart code offers a combined inheritance option separately from the DNA confirmed option [S3]. Before using a highlighted path to plan a test, verify each relevant parent link and record which comparisons are actually available.

## Sources

[Source bibliography and credits](../sources/wikitree-fan-chart-sourcing-audit.md).
