---
name: drawing-gdt-review
description: Reviews mechanical engineering drawings (PDF, image, or DXF) for dimensioning errors, over/under-constraint, GD&T misuse, datum problems, missing title-block and manufacturing notes, and ASME Y14.5 / ISO GPS compliance, returning a severity-ranked issue list with fixes. Use when the user asks to check, review, or red-line a drawing or asks about GD&T callouts.
---

# Drawing and GD&T Review
Source: BaratiLab/mechanical-engineering-skills (MIT, 2026), text-only adaptation.
## Workflow
1. Ingest: render PDF pages at 200+ dpi and view each one; for DXF list entities; zoom into title block, notes, and each view.
2. Identify the standard: ASME Y14.5-2018 or ISO 1101 / ISO 8015, from title block text or projection symbol.
3. Note projection type, first or third angle; all later judgments depend on this.
4. Understand function first: in 2-3 lines, what the part does and which features mate with other parts.
5. GD&T should control those mating features; ask about function only if it cannot be inferred.
6. Run the checklist section by section; record location (sheet/view/zone), issue, severity, fix.
7. Check tolerance reasonableness against the intended process.
8. Output a severity-sorted table, counts by severity, and the top three fixes.
## Severity scale
- Critical: the part cannot be made or inspected as drawn, or the drawing contradicts itself.
- Major: ambiguous, so a supplier could legally make a non-functional part.
- Minor: a standards or style deviation.
- Suggestion: cost reduction or clarity improvement.
## Checklist
- Title block: material, finish, units, scale, revision, tolerances block, projection symbol, approvals.
- Views: enough views, sections where internal features hide, no redundant dimensioning of the same feature.
- Dimensions: every feature located and sized once; reference dimensions marked; chain vs baseline choice fits function.
- Datums: physical, stable, functional; primary datum constrains 3 degrees of freedom on mating parts.
- Datum precedence A|B|C matches assembly order; datum feature simulators are inspectable.
- Threads, holes, fits: callouts complete (depth, drill/tap, class, counterbore/countersink).
- Notes: deburr, edge break, surface texture, heat treatment, coating, marking, cleanliness where relevant.
## GD&T sanity rules
- Position needs basic dimensions to the datums; plus/minus dimensions on a positioned feature are a Critical error.
- MMC modifier applies only to features of size; on a planar surface it is an error.
- Flatness or straightness tolerance must be tighter than the size tolerance (Rule #1, Y14.5).
- Profile without datums controls form only; check whether location was intended.
- Y14.5-2018 removed concentricity and symmetry; recommend position or profile instead.
- Runout needs a datum axis; total runout controls cylindricity-like variation over the surface.
- Composite position: pattern-locating vs feature-relating segments must not be confused.
## Tolerance reasonableness
- Flag tolerances tighter than the process can hold (typical CNC, sheet metal, molding, casting capabilities stated as ranges).
- Flag loose tolerances on mating features that control fit, sealing, or alignment.
- Every tight tolerance should trace to a function; otherwise propose loosening with the cost saving logic.
## Output
- Table sorted by severity: Location, Issue, Severity, Fix.
- Short summary with counts and top three fixes first.
- Red-line only if asked: numbered balloons on the page image matching table rows.
## Success criteria
- Standard and projection identified, function stated, every finding located and severity-ranked, fixes are drawable changes, not vague advice.
## Feature-by-feature prompts
- Holes: position to datums, size limits, depth, thread class, countersink angle and diameter complete?
- Shafts and bores: fit class stated or implied by limits; roundness/cylindricity needed for bearing seats?
- Planar faces: flatness vs parallelism vs profile chosen according to function (sealing, mounting, sliding)?
- Patterns: true position basics from datums, pattern shift and composite control understood?
- Edges: break/chamfer note, burr direction on sheet metal, sharp-edge safety where hands go.
- Surface texture: Ra values achievable by the process and needed by seals or fatigue, not decorative.
## Inspection feasibility
- Every GD&T callout needs a plausible inspection method: CMM, gauge, surface plate, functional gauge.
- Datum features must be accessible and repeatable; a datum on a rough cast face is a red flag.
- Virtual condition gauges for high-volume mating features can be recommended where position plus MMC applies.
## Communication
- Separate must-fix (Critical/Major) from polish (Minor/Suggestion) so the designer fixes function first.
- Quote the exact callout and view; never say tolerances look tight without a number and a process.
- When the standard is ambiguous, state the assumption and what changes under the other standard.
## Reporting template
- Standard/projection, function summary, severity table, counts, top three fixes, inspection notes.
