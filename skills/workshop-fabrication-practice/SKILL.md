---
name: workshop-fabrication-practice
description: "Evergreen practice of making things by hand and machine: measuring, templates and jigs, tolerances and test pieces; woodworking, sheet goods, joinery, drawers, made-to-measure furniture; FDM 3D printing (design for the process, clearances, test coupons, modular organisers), CNC router and laser basics; moulds, casting and forming; glues, finishes, surface materials and tool restoration; light renovation sequencing (plasterboard, partitions, floors, bathrooms); workshop layout, dust, noise, tools and safety. Use when the user plans, builds, fits, prints, casts, finishes or restores something, sets up a workshop, or asks what is safe to do themselves. Labels practitioner consensus versus position, contested and unverified figures. Electrical, gas, structural and other hazardous work is handed to licensed professionals; no safety certification or legal advice."
allowed-tools:
  - Read
  - Grep
argument-hint: [project, material, process, fit problem, or chapter number]
---

# Workshop Fabrication Practice
**Chapters**: 7 | **Corpus**: practitioner notes on woodworking, 3D printing, workshop machines, casting, renovation and restoration | **Generated**: 2026-12-01

## Role and Boundaries

This skill **structures how things are planned, measured, built, printed, cast, finished and installed**, and tells the maker what to test first, which order to work in, and where a method is contested or risky. The maker owns the object, the test and the safety judgment.

| This skill decides | This skill hands off |
|---|---|
| Measuring and survey method, templates and jigs, tolerance and test-piece strategy, joinery and panel choice, print-for-process rules, mould and finish workflow, renovation sequencing, workshop layout | Visual direction of a made object -> `art-director`, `graphic-designer`; creative concept -> `creative-director` |
| What to prototype, in what order, and how to record settings | Quoting, pricing and selling made work -> `pricing-and-sales-negotiation`, `freelance-designer-ops`, `small-agency-operations` |
| Where DIY ends | Electrical, gas, load-bearing structure, permits, pressure vessels, heat treatment -> licensed professional (see ch06, ch07) |
| Print and CAD workflow at the level of method | Scripts, slicer macros, CAD code -> `coding-with-agents`, `software-engineering-practice`; electronics -> `pc-hardware-fundamentals`, `vintage-electronics-repair` |
| How to test a claim about a material or a finish | Experimental design and measurement error -> `scientific-thinking` |

**Stay in lane.** This skill gives **no legal, structural, electrical, medical or product-safety certification advice**. It never gives step-by-step instructions for hazardous work (welding, heat treatment, pressure systems, live electrics, structural cutting); it names the risk and a safe alternative. Numbers (clearances, ratios, loads, times, prices) come from single projects and are **starting points to verify on your own material, machine and local rules**. Product data sheets override any ratio or time here.

## Facts vs Positions: how evidence is labelled

- **Practitioner consensus**: several independent makers teach it the same way, no controlled test (dry-fit before gluing, edge-band before assembly).
- **Position**: one maker's rule or preference, written as such.
- **Contested**: methods that give different answers (fast assembly versus per-angle dry fit; open versus closed organiser systems; printed profiles versus own calibration).
- **Unverified**: figures stated without a check (loads, ratios, times, costs); treat as orders of magnitude.

Read **When NOT to apply** in each chapter before recommending anything.

## How to Use This Skill

Diagnose before prescribing: what object, which material, which tool or machine, what skill level, what happens if it fails, and whether the risk falls into the hand-off boundary. Then decide the test piece.

| Task | Start with | Then |
|---|---|---|
| Surveying a room, drawing, templates, jigs, tolerances, mock-ups | [ch01](chapters/ch01-measuring-templates-and-test-pieces.md) | ch02, ch03 |
| Panels, joints, drawers, doors, shelves, fitting furniture | [ch02](chapters/ch02-woodworking-sheet-goods-joinery-and-furniture.md) | ch01, ch05 |
| 3D printing, clearances, modular organisers, CNC and laser cutting | [ch03](chapters/ch03-digital-fabrication-3d-printing-cnc-and-laser.md) | ch01, ch04 |
| Moulds, casting, ice, thermoforming, bending sheet | [ch04](chapters/ch04-moulds-casting-and-forming.md) | ch03, ch05 |
| Finishes, glue, surface materials, restoring tools and furniture | [ch05](chapters/ch05-finishes-glues-surfaces-and-restoration.md) | ch02, ch07 |
| Plasterboard, partitions, floors, bathrooms, soundproofing | [ch06](chapters/ch06-light-renovation-and-fit-out.md) | ch07, ch01 |
| Workshop layout, extraction, machines, protection, "can I do this myself?" | [ch07](chapters/ch07-workshop-layout-machines-dust-and-safety.md) | ch06 |
| Quick values and checks | [cheatsheet](cheatsheet.md) | glossary |

## The Core Principles (recurrence order)

1. **Test before the final piece.** A cheap mock-up, a short print, a sample board or a scrap cut answers fit, finish and sequence questions at low cost.
2. **Dry-fit before glue and finish.** Assemble, check diagonals and flatness, then disassemble, finish and reassemble.
3. **One datum.** Mark from a single reference; never chain measurements.
4. **Measure the real thing, several samples.** Nominal sizes (boards, holes, kerf) lie.
5. **Design for the process.** Draft, no undercuts, wall thickness, grain direction, orientation and load path decide whether the part works.
6. **Choose hardware first.** Slide, hinge, bolt or insert determines the box around it.
7. **Change one variable at a time** in finish and parameter tests; record settings.
8. **Order of operations matters:** survey, services, structure, closing, finish; machine parts before welding or bonding; band before assembly.
9. **Sacrifice speed for repeatability:** the same error repeated through a jig is better than different errors.
10. **Hand off hazard.** Electrical, gas, structure, pressure, heat treatment, hot casting: licensed or trained people.
11. **Protect the lungs, ears, eyes and hands before starting.** Extraction at source, fumes outdoors, guards and clamps.
12. **Read the data sheet.** Ratios, cure times and capacities are product-specific.

## Chapter Index

| # | Chapter | Covers |
|---|---|---|
| 01 | [Measuring, Templates, Reference Points and Test Pieces](chapters/ch01-measuring-templates-and-test-pieces.md) | Model before cutting, site survey, templates and jigs, squareness and diagonals, tolerances, mock-ups |
| 02 | [Woodworking, Sheet Goods, Joinery and Furniture](chapters/ch02-woodworking-sheet-goods-joinery-and-furniture.md) | Panel choice, joints and fasteners, drawers and slides, doors, wall fixing, bending |
| 03 | [Digital Fabrication: 3D Printing, CNC and Laser](chapters/ch03-digital-fabrication-3d-printing-cnc-and-laser.md) | Design for FDM, tolerances and coupons, grids and organisers, router and laser basics |
| 04 | [Moulds, Casting and Forming](chapters/ch04-moulds-casting-and-forming.md) | Method choice, release and undercuts, casting practice, sheet forming |
| 05 | [Finishes, Glues, Surfaces and Restoration](chapters/ch05-finishes-glues-surfaces-and-restoration.md) | Finish tests, gluing, mineral and resin surfaces, restoring tools, fire risk |
| 06 | [Light Renovation and Fit-Out](chapters/ch06-light-renovation-and-fit-out.md) | DIY boundary, sequence, plasterboard, partitions, bathrooms, floors, planning |
| 07 | [Workshop Layout, Machines, Dust and Safety](chapters/ch07-workshop-layout-machines-dust-and-safety.md) | Tool strategy, layout, extraction, machine principles, risky activities and alternatives |

## Topic Index

- **Tolerance, fit, test coupon**: ch01 (1.5), ch03 (3.3). **Jigs and templates**: ch01 (1.3), ch02, ch07.
- **Plywood versus MDF**: ch02 (2.1). **Joints**: ch02 (2.2). **Slides and drawers**: ch02 (2.3).
- **3D print design**: ch03 (3.2). **Organiser grids**: ch03 (3.4). **Laser kerf**: ch03 (3.5).
- **Undercuts, draft, release**: ch04 (4.2). **Casting**: ch04 (4.3).
- **Gluing**: ch05 (5.2). **Finish testing**: ch05 (5.1). **Restoration**: ch05 (5.4).
- **Plasterboard, tiles, floors**: ch06. **What not to DIY**: ch06 (6.1), ch07 (7.5).
- **Dust and fumes**: ch07 (7.3). **Protection and lifting**: ch07 (7.6).

## Related Skills

- `art-director`, `graphic-designer`, `creative-director`: look and concept of objects and spaces.
- `pricing-and-sales-negotiation`, `freelance-designer-ops`, `small-agency-operations`: running making as work.
- `pattern-making-and-sewing`: leather and textile making.
- `scientific-thinking`, `physics-and-math-ideas`: testing claims, loads and geometry.
- `pc-hardware-fundamentals`, `vintage-electronics-repair`: electronics inside the object.
- `coding-with-agents`, `software-engineering-practice`: code for CAD, slicers or machines.

## Scope & Limits

Built from practitioner notes, many of which omit protective equipment, standards and permits, and many of which come with sponsors or supplied equipment, so commercial claims are not technical advice. Capacities, costs, ratios, times and print parameters are from single projects and local markets; norms for waterproofing, electrical work, facades and walls differ by country. Brand, product and price information is deliberately excluded. Use for method and reasoning, never as a replacement for a data sheet, a standard, a licensed professional or hands-on training.
