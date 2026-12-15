# Chapter 3: Digital Fabrication, FDM 3D Printing, CNC and Laser

## Purpose
How to design for the process, set tolerances, and use printers, routers and lasers as tools in a workshop. Printer settings and tolerances are specific to one machine, material and slicer: treat every number here as an example to recalibrate (unverified until you measure it).

## 3.1 Two roles for 3D printing
- **Final part**: boxes, couplings, handles, brackets, moulds.
- **Workshop tool**: jigs, router guides, drilling masks, spacers, mounts. Download common files and model only what is missing. (Practitioner consensus.)
- Printed parts under structural load need materials stronger than basic PLA and a safety check; do not use a printed part where its failure injures someone.

## 3.2 Design for the process
- **Chamfer at 45 degrees instead of a fillet on the first-layer side**; keep overhangs within roughly 45 degrees to avoid supports.
- **Wall thickness as a multiple of line width.** For strength, perimeters matter more than infill; a larger nozzle gives stronger, faster parts at equal wall count. Do not print a thin base at 100 percent infill.
- **Orient the part for the load**: layers are weakest in tension between layers.
- **Threads under load**: use screws, nuts, heat-set or inserted brass inserts or embedded nuts, not printed threads. Printed threads, lead screws and gears under load have no durability test behind them: validate before delivery. (Position.)
- **Snap fits and print-in-place**: flexible tabs, lipped catches, bearing cages printed in place, filament offcuts as pins. Tune clearance on test pieces.
- **Large parts**: split into segments with pegs, pins or aluminium tubes and holes already in the model. Multi-material (rigid plus flexible) parts can interlock instead of being glued.
- **Ballast and heavy parts**: print without a closing top layer and fill, leaving a layer above bolt holes. Verify the infill does not leak or crack.
- **Overhangs and bridges for hex holes**: two small flat surfaces about 2 mm high create supported bridges.
- **Cantilevers**: load grows with distance; size for the worst case and load-test gradually. A printed bracket failed at the longest lever.

## 3.3 Tolerances and test coupons
- **Never trust the nominal hole.** Print a test coupon with a graded series of holes (for example in steps of 0.1 mm) in the same orientation as the real part, try the real bolt, and record the values for that printer and material.
- A starting clearance of roughly 0.2 mm per side for a loose fit and tighter for a press fit is a common default; small holes in side walls shrink. These are starting points only.
- **Scale tuning**: a 1 to 2 percent scale change tightens or loosens a fit. (Position.)
- Do not hammer press fits; plastic cracks.
- **Mind the first-layer squash and elephant foot** at the bottom of a part.
- **Do not use PLA as a bearing under load**; it sticks and wears.
- Warping: tune slicer modifiers, turn fans down for the materials that need it, use a wider brim, adhesive on the plate, and keep long geometry away from the plate edge.
- **Drying and abrasives**: dry flexible and engineering filaments; carbon- or glass-filled materials are abrasive and need hardened nozzles and an enclosure. (Practitioner consensus.)
- **Manual colour change** by pausing the slicer is cheap for text or labels on top surfaces; side text costs more.

## 3.4 Modular grids and organisers
- A single grid on the drawer floor locks boxes even if the drawer is turned over. Choose one grid and one system; mixing systems fails, and open systems vary in tolerance.
- When the drawer is not a multiple of the grid: spacers at the sides and back, and half modules.
- Measure the real tool and give each item a pocket with a finger relief and a label space so a missing item is visible.
- **Open versus closed systems**: open gives variety and risk of duplicates and unchecked tolerances; closed gives tested compatibility.
- **Licences**: check the licence and attribution of downloaded designs before selling derivatives.

## 3.5 CNC routers and lasers
- **CNC routing**: check squareness and level, lubricated guides; face a sacrificial bed before the first cut; plan dust extraction before starting; re-check the machine zero after any interruption; keep hands off the controls during a move; verify part orientation.
- **Laser cutting**: run cut tests for every material and thickness and note speed and power; vent fumes outside; choose materials known to be safe for lasers. The kerf and edge burn change part size slightly: draw nominal sizes, test the fit.
- Cutting a material beyond the manufacturer's stated limit is possible in a test but not a rule.
- **Sequence for a laser-cut organiser**: 3D model, DXF, cheap prototype, then the final material. Poplar plywood generally cuts with cleaner edges than birch (practitioner note).

## 3.6 Workflow for a custom part
Measurements, fit test with a rough print, CAD model, print, finish, paint. A hot-melt or solvent finish can damage plastics: test on a scrap.

## Checklist
1. Is the part structural? If yes, use a stronger material and verify.
2. Print a test coupon for holes and clearances; record values.
3. Orient for load; use inserts for threads.
4. Print a short section before the whole object.
5. Dry the filament; control warping.
6. Check licence on downloaded files.

## Common mistakes
- Trusting profiles or files without verifying them on your machine.
- Too tight (hammered) or too loose (clip does not hold) tolerances.
- 100 percent infill on a thin base.
- Printing every variant of an organiser before a test piece.
- Leaving a cantilever untested.

## When NOT to apply
- Anything where failure endangers a person (load-bearing hooks, vehicle parts, pressure vessels): not a printing problem.
- One-off simple parts that a standard hardware part already solves.
- A printed mould for hot or aggressive casting material, unless the plastic has been checked against the heat and chemistry (see [ch04](ch04-moulds-casting-and-forming.md)).

## Handoffs
- Mould making: [ch04](ch04-moulds-casting-and-forming.md).
- Measuring and templates: [ch01](ch01-measuring-templates-and-test-pieces.md).
- Electronics housings and boards: `pc-hardware-fundamentals`, `vintage-electronics-repair`.
- Programming slicer scripts or CAD macros: `coding-with-agents`, `software-engineering-practice`.
