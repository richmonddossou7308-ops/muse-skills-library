---
name: material-selection
description: Selects engineering materials with the Ashby method — translate function, constraints, objectives into a performance index, screen, rank, and justify a shortlist with charts. Use when the user asks which material to use, compares materials, wants a lighter/cheaper/stiffer alternative, or mentions Ashby charts or performance indices. Do not use as a substitute for supplier datasheets in final design.
---

# Material Selection (Ashby method)
Source: BaratiLab/mechanical-engineering-skills (MIT, 2026), text-only adaptation; property values are typical screening values, to be confirmed on datasheets.
## Workflow
1. Translate the design into four written items.
2. Function: tie, beam, panel, spring, hinge, heat spreader, wear surface, pressure boundary.
3. Constraints, hard (service temperature, minimum strength, corrosion, food contact, conductivity) and geometric (fixed length, fixed width, envelope).
4. Objective: minimize mass, cost, volume, or embodied energy; pick one primary objective.
5. Free variable: usually section size or thickness; if none, ranking is by the property itself.
6. Pick or derive the performance index, showing the derivation in 3-4 lines.
7. Screen out materials failing hard constraints, then rank the survivors by the index.
8. Run both mass and cost versions unless the user cares about only one.
9. Apply judgment the index cannot capture and cut to three candidates.
10. Report function/constraints/objective, index derivation, ranked table, chart if useful, recommendation plus runner-up and trade-off.
## Common indices (maximize)
- Light stiff tie: E/rho. Light strong tie: sigma_y/rho.
- Light stiff beam (section free): E^(1/2)/rho. Light strong beam: sigma_y^(2/3)/rho.
- Light stiff panel: E^(1/3)/rho. Light strong panel: sigma_y^(1/2)/rho.
- Spring / elastic energy per volume: sigma_y^2/E; per mass divide by rho.
- Heat spreader with mass limit: lambda/rho; thermal distortion resistance: lambda/(alpha E) style index, derive for the case.
- Wear and corrosion are usually constraints or qualitative screens, not single indices.
## Derivation method
- Write the objective (for example mass m = rho A L).
- Write the constraint equation (stiffness S = E A/L, or strength F = sigma_y A).
- Eliminate the free variable A, group material properties on one side: that group is the index.
- Check dimensions; a wrong exponent usually means the free variable was not actually free.
## Judgment layer
- Manufacturability at the expected volume: casting, machining, welding, forming, printing.
- Joining to neighbours, galvanic corrosion pairs, coating needs.
- Availability locally and in standard sizes; a theoretically best alloy that cannot be bought loses.
- Fatigue behaviour, notch sensitivity, anisotropy (CFRP, wood, rolled plate), brittleness (ceramics, cast iron, glass).
- Temperature derating, creep above roughly 0.4 of melting temperature in kelvin for metals.
- Automotive examples: connecting rod (fatigue plus mass), brake disc (thermal capacity, wear, cast iron), body panel (panel stiffness index, dent resistance, formability).
## Data discipline
- State units: E in GPa, rho in kg/m3, sigma in MPa, cost per kg with date and region if known.
- Typical mid-range values are for screening; final design uses supplier datasheets or MMPDS-type values.
- Never rank on a single property when a hard constraint (temperature, corrosion) already eliminates the winner.
## Success criteria
- Index derived, not just named; screened list shown; three candidates with trade-offs; recommendation survives the judgment layer.
## Screening examples
- Light stiff beam: aluminium alloys and CFRP rank high; steel only wins when section size is fixed.
- Wear surface with impact: through-hardened steel vs cast iron vs engineering polymer, decided by contact stress and lubrication.
- Corrosion in seawater: stainless grades, copper-nickel, titanium and coated steel screened by crevice behaviour, not by strength.
- High temperature exhaust part: oxidation and creep screen out plain carbon steel before any index ranking.
- Electrical insulator with stiffness: filled polymers and ceramics, dielectric strength as a hard constraint.
## Chart use
- Ashby chart axes are property pairs (E vs rho, sigma vs rho); index lines have slope set by the exponent.
- Plot candidates, draw the index line through the best, and show who survives screening.
- A chart without screened-out materials marked hides the constraint logic; annotate eliminations.
## Cost realism
- Cost per kg misleads for hollow or thin parts; cost per part includes processing and scrap.
- Local availability, minimum order, and standard sizes can overturn a ranking; state the market assumed.
- Recycling and repair: welded steel is repairable in a small workshop; bonded CFRP often is not.
## Reporting template
- Function/constraints/objective/free variable, index derivation, screen table, ranked shortlist, judgment notes, recommendation and runner-up.
