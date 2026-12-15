---
name: pcb-kicad
description: "Work with KiCad PCB projects from the command line: ERC/DRC checks, Gerber and drill export, BOM, schematic PDF, netlist, STEP and pick-and-place, plus design-rule advice. Use when a KiCad project must be checked or fabricated, or Gerbers/BOM/DRC questions arise. Not for circuit theory calculations or power-electronics layout review (use power-pcb-design)."
---

# PCB KiCad Workflow

Source: Nocetic/flowly pcb-kicad (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for the scriptable, headless parts of KiCad via kicad-cli: validate a
design and produce fabrication files. Schematic capture and interactive
layout happen in the GUI; the agent checks, exports and advises rules.
When kicad-cli is absent, hand over exact commands instead of pretending.

## Workflow schematic -> board -> fab
1. Schematic (.kicad_sch): draw, annotate references, run ERC
   (unconnected pins, conflicting outputs, missing power flags).
2. Assign footprints: every symbol mapped to a physical footprint;
   verify pin numbering against datasheets, especially connectors/ICs.
3. Layout (.kicad_pcb): placement, routing, copper pours, design rules;
   run DRC (clearance, track width, drill, annular ring).
4. Fabrication outputs once DRC is clean: Gerbers, drill, BOM,
   pick-and-place position file.

## kicad-cli commands
- kicad-cli sch erc board.kicad_sch -o erc.rpt
- kicad-cli pcb drc board.kicad_pcb -o drc.rpt
- kicad-cli pcb export gerbers board.kicad_pcb -o gerbers/
- kicad-cli pcb export drill board.kicad_pcb -o gerbers/
- kicad-cli sch export bom board.kicad_sch -o bom.csv
- kicad-cli sch export pdf / netlist; pcb export pos / step similarly.
Check kicad-cli version first; subcommand flags evolve between releases.

## Design rules to advise
- Trace width vs current: rough 1 oz copper, 10 C rise: 0.25 mm about 1 A,
  0.5 mm about 2 A; use IPC-2221 calculator for real specifications.
  Signal width is about impedance/routing, power width about heating/drop.
- Clearance/creepage scale with voltage and pollution degree; 6 mil
  (0.15 mm) track/space is a safe cheap-fab minimum, 4 mil advanced.
- Vias typical 0.3 mm drill / 0.6 mm pad on cheap fabs; annular ring and
  edge clearance matched to the chosen fab capability sheet.
- Stackup: 2-layer cheapest; 4-layer when a ground plane is needed for
  signal integrity/power. Set board rules to the fab capabilities BEFORE
  DRC so clean DRC means manufacturable there.
- Decoupling capacitors close to IC power pins; continuous reference
  plane under high-speed signals for return path.

## Fab handoff
- Zip Gerbers + drill (plated and non-plated holes) for JLCPCB/PCBWay class fabs.
- Assembly (PCBA): add BOM with fab part numbers (e.g. LCSC) and position
  file; verify rotation/origin conventions, the top assembly failure mode.
- Re-run DRC clean immediately before export; eyeball Gerbers in a viewer
  (layer order, silkscreen, board outline closed).

## Report format
Board name; ERC/DRC result with violation count and report path; exported
file list; BOM line/component count; upload checklist with the fab minimum
track/space confirmed against design rules.

## Pitfalls
- Exporting before DRC is clean ships errors to the fab.
- DRC against KiCad defaults instead of the fab rules.
- Power traces sized like signal traces and overheating.
- Forgetting drill files or NPTH slots in the bundle.
- Pick-and-place rotation mismatch discovered after assembly.
