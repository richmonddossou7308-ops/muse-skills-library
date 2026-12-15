---
id: "titanic-boarding-and-body-recovery"
title: "Verify Titanic boarding and body recovery"
summary: "Test whether a named person sailed on the Titanic and trace a body number to the recovery and disposition records."
kind: "records"
scope: {"platforms": [], "tasks": ["Titanic ticket cancellation", "Halifax fatality report"]}
privacy: "none"
gates: []
guardrails: [{"id": "TITANIC-BOARDING-AND-BODY-RECOVERY-01", "text": "A ticket documents an intention to travel."}]
handoff: ["uk-ireland-passenger-list-recovery", "burial-evidence-packet"]
checked: null
checked_basis: null
capabilities: {"browse": ["public collections and documentation"], "local_script": [], "extensions": [], "data_transfer": [], "contact": []}
router: {"section": "Records by country and region", "group": "Britain and Ireland", "order": 202}
---

# Verify Titanic boarding and body recovery

## Use the compiled profile to identify a candidate

Start with the candidate’s name and variant spellings. In Encyclopedia Titanica, check the relevant passenger or crew list or the People Explorer. Copy the class or crew role, ticket number and embarkation clues where given. The public People Explorer demo displays limited results. Carry its clues to voyage records and leave a demo miss unresolved [S1 @2026-12-09].

## Test whether the candidate boarded

A ticket documents an intention to travel. Look for an amended booking, a cancellation or evidence of boarding at the relevant port. Match the name, role and port across ticket and voyage evidence. The Nova Scotia Archives exhibit presents first- and second-class lists dated 10 April 1912. The Encyclopedia Titanica comparison identifies BT 27/780B with Southampton and discusses named passengers who were absent or who boarded elsewhere. Keep a person’s boarding status open if the evidence establishes only the booking [S2 @2026-12-09] [S3 @2026-12-09].

## Follow the recovery number in the Halifax records

Use a body number as a recovery identifier. Match it in the Nova Scotia Archives List of Bodies and open the linked Fatality Report where one survives. The files are in the Halifax and Dartmouth Medical Examiner records, RG 41, Series C, volumes 75, 76 and 76A. Copy the name as listed, identification basis and disposition as separate observations. Distinguish burial at sea, burial ashore and forwarding to a claimant. Some entries have a body number and disposition without a linked report [S4 @2026-12-09] [S5 @2026-12-09].

## Assign each date to its event

The voyage chronology dates the iceberg collision to 14 April 1912 and the sinking to 15 April 1912 [S6]. Compare the event named by each account before entering a date. Keep the date reported for the person, the body recovery date and the later report or publication date in separate fields.

## Sources

[Source bibliography and credits](../sources/titanic-boarding-and-body-recovery.md).
