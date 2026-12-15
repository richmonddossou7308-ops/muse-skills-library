---
name: mechanical-teardown
description: Reverse-engineers a physical product (power tool, appliance, consumer device, mechanism, vehicle part) as an engineering system — function structure, costed BOM, materials and processes, Boothroyd DFA index, should-cost, repairability, FMEA, design decisions worth copying, benchmark and redesign opportunities. Use when the user says tear down, teardown, reverse engineer, how is this made, what would this cost to make, why is this designed this way, or shares photos of a disassembled product. Respect IP and safety interlocks.
---

# Mechanical Teardown
Source: BaratiLab/mechanical-engineering-skills (MIT, 2026), text-only adaptation; report can be Markdown or HTML, no bundled script assumed.
A teardown explains why a product is built the way it is, what it costs to make, and what the next design should change.
Treat the product as a system: start from what it must do, use every part to explain a decision, back every number with an observation or a stated estimate.
## Workflow
1. Frame it: product make/model/price/year and purpose (benchmark, cost-down, repair design, learning, design-around).
2. Note annual volume; if unknown assume one and say so, because tooling amortisation depends on it.
3. Gather evidence in order of trust: user disassembly photos/masses/caliper readings; exploded diagrams and service manuals; regulatory internal photos and patents; published teardowns; engineering judgement labelled as estimate.
4. Never invent part counts that cannot be supported; hidden sections are marked not inspected.
5. Write 4-8 user needs as measurable metrics and how the design meets each.
6. Build a function tree (store/convert/transmit/control/protect) and map every part to a function; a part mapping to no function is a finding.
7. Build the BOM table: id, name, quantity, subassembly, kind (part/fastener/process), material, process, mass, cost basis.
8. Record DFA fields per part: handling, insertion type, and the three Boothroyd questions (moves, different material, separate for service).
9. Mark wear/failure parts with depth: how many parts must come off first to reach them.
10. Compute DFA index, elimination candidates, and cost Pareto; read results critically.
11. Judge: design signals, FMEA, benchmark, opportunities, verdict.
12. Report headline numbers and verdict in chat; full report as a document if asked.
## Interpretation
- DFA index under 10 percent is poor, 20-30 percent typical of good consumer products, over 40 percent excellent.
- Every part failing the minimum-part test is a consolidation candidate unless cost, tolerance or supply justifies it.
- A handful of parts usually make 80 percent of cost; focus cost discussion there.
- Every default or estimate is listed with provenance: measured, quoted, or estimated.
- Should-cost is for ranking and comparison, not a supplier quote.
## Judgement sections
- Design signals: 3-6 specific decisions worth copying, each with evidence and trade-off, for example clutch ramps molded into a ring-gear face.
- FMEA: severity/occurrence/detection 1-10, with an action for every high-priority row.
- Benchmark: 2-4 real or typical rivals on 4-6 measurable dimensions.
- Opportunities: specific change, impact, effort, saving per unit; vague improve-repairability is not an opportunity.
- Verdict: 3-4 sentences on where it wins, where it leaks, what the next design should do.
## Repairability lens
- Fasteners vs glue/snap-fits, standard vs proprietary screws, battery and wear-part access depth.
- Spare part availability, exploded diagrams, diagnostic codes, calibration after part swap.
- Vehicle parts: alternator, starter, water pump teardowns map bearings, brushes, seals and failure modes the same way.
## Safety and IP
- Warn before opening capacitors, lithium packs, mains-powered devices, springs under preload, airbag or fuel-system parts.
- Reverse engineering for analysis is fine; do not help copy trade dress or bypass safety interlocks.
- Patent claims explain intent; designing around them is analysis, copying protected design is not.
## Success criteria
- Function first, numbers with provenance, DFA and cost Pareto computed, specific opportunities, verdict tied to evidence.
## Cost model discipline
- Purchased parts: catalogue or quote basis stated, quantity breaks noted.
- Molded parts: material mass, cycle time, cavities, machine rate, tooling amortised over stated volume.
- Machined parts: stock, cycle time, setups, finishing; small batches carry setup cost per part visibly.
- Assembly cost from DFA times and a stated labour rate; test and packaging included or excluded explicitly.
- Sensitivity: show which two assumptions move total cost most, usually volume and one purchased module.
## Example framing
- Cordless drill: clamshell housing, planetary gearbox, slip clutch, motor, battery interface; design signals in gear and clutch integration.
- Vehicle alternator: rotor, stator, rectifier, regulator, bearings, brushes; wear parts and rebuildability drive the verdict.
- Water pump: impeller, seal, bearing, housing; seal failure path and coolant contamination explain most field failures.
## Reporting template
- Purpose and volume, function tree, BOM summary, DFA index, cost Pareto, design signals, FMEA highlights, opportunities, verdict.
