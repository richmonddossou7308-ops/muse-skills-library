---
name: dfm-review
description: Design-for-manufacturing and assembly review of a part or assembly (CAD, STEP, drawing, or description) for CNC machining, sheet metal, injection molding, casting, and 3D printing — flags rule violations, cost drivers, and process mismatches, and proposes specific geometry changes. Use when the user asks if a part is manufacturable, how to make it cheaper, which process to use, or for a DFM/DFA review.
---

# DFM / DFA Review
Source: BaratiLab/mechanical-engineering-skills (MIT, 2026), text-only adaptation.
## Workflow
1. Context first: process (or choose one), annual volume, material, critical functions, target cost if known.
2. If the process is not given, recommend one from volume, geometry, material and tolerance needs before reviewing details.
3. Get geometry facts: bounding box, minimum wall, hole diameters and depths, internal corner radii, undercuts, draft, number of setup directions.
4. From a drawing or images, read facts off and list what could not be measured.
5. Apply the rules for that process; every violation gets Feature, Rule, Measured, Limit, Impact, Fix.
6. Rank the top three cost drivers.
7. For assemblies, run the DFA part-count analysis.
8. Output verdict, violations sorted by impact, cost drivers, redesign suggestions with numbers.
## Process rules to check (typical screening values, state them)
- CNC machining: internal corner radius at least tool radius; deep pockets limited by tool length/diameter; avoid thin walls that chatter; standard hole sizes; setups minimized.
- Sheet metal: bend radius at least material thickness for many alloys; hole-to-bend distance; minimum flange length; grain direction for tight bends; relief cuts at corners.
- Injection molding: uniform wall thickness, draft 1-2 degrees minimum on textured walls, ribs thinner than wall, gate and ejector locations, no sharp internal corners, undercuts need side actions.
- Casting: draft, uniform sections, fillets, machining allowance on functional faces, porosity risk in thick isolated bosses.
- FDM printing: overhangs beyond about 45 degrees need support, minimum wall about 2 perimeters, hole shrinkage compensation, layer orientation vs load direction.
- Tolerances: each tight tolerance must earn its cost; default process capability stated before flagging.
## Cost drivers
- Setups and orientations; tight tolerances; deep pockets or small tools.
- Secondary operations: deburr, coating, inserts, pressing, inspection.
- Scrap rate drivers: thin walls, warpage, cosmetic requirements.
- Tooling complexity: side actions, lifters, multi-cavity decisions vs volume.
- Material removal volume and stock size for machined parts.
## DFA analysis
- Count parts; mark each theoretically necessary or not with the Boothroyd questions.
- Does it move relative to others? Must it be a different material? Must it be separate for assembly or service?
- DFA index = 3 x N_min / total assembly time estimate (seconds); higher is better.
- Suggest consolidations, snap-fits instead of fasteners, self-locating features, one-direction assembly.
- Fasteners: standardize sizes and drive types across the assembly.
## Principles
- Every suggestion must keep the function; if a change trades off function, say so explicitly.
- Give numbers, for example increase R0.5 to R3 so a 6 mm end mill can reach, not general advice.
- Volume changes the answer: at 10 parts CNC beats molding even with ugly geometry; at 100k parts tooling dominates.
- Automotive/garage link: a bracket made locally by welding plate may beat a cast design on cost and repairability at low volume.
## Success criteria
- Verdict is one of manufacturable as-is, with changes, or wrong process; violations quantified; top cost drivers ranked; fixes preserve function.
## Process selection quick logic
- 1-10 parts, complex metal geometry: CNC machining or fabrication; avoid tooling.
- 100-1000 parts, polymer: consider vacuum casting, printing, or soft tooling before steel molds.
- 10k+ polymer parts: injection molding usually wins if geometry suits draft and uniform walls.
- Large thin metal panels: sheet metal forming; check press tonnage and springback compensation.
- Complex internal passages, low volume: additive manufacturing, then finish-machine interfaces.
- High strength plus complex shape at volume: forging or casting plus machining, with fatigue data for the chosen route.
## Assembly and service
- Count fastener types; each new driver or size adds tooling and error risk.
- Design for disassembly where wear parts (filters, brushes, seals, bearings) need service access.
- Mistake-proofing: asymmetric features, keyed connectors, captive fasteners where dropping one is costly.
- Test access: can the assembly be checked before the cover closes it forever?
## Reporting template
- Context, verdict, quantified violations, top three cost drivers, DFA notes, redesign list ordered by saving per effort.
- Packaging, transport damage and spare-part production belong in the manufacturing review.
- Regulatory or marking requirements that force a process step are listed early.
