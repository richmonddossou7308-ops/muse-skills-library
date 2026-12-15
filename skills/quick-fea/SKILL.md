---
name: quick-fea
description: Runs quick linear-static and modal finite-element analysis on a STEP part (gmsh mesh plus scikit-fem quadratic tets), reports max stress, deflection, natural frequencies, and always checks against a hand calculation and a mesh-convergence run. Use when the user asks for FEA, stress analysis, deflection, stiffness, natural frequency, or whether a part will survive a load. Linear elastic small-deflection scope only.
---

# Quick FEA
Source: BaratiLab/mechanical-engineering-skills (MIT, 2026), text-only adaptation; dependencies are installed only with user agreement, never silently.
Units convention: mm, N, MPa, density t/mm3 for modal work; state any deviation.
## Workflow
1. Geometry: user STEP or a parametric model; remove cosmetic features (logos, small chamfers) that do not carry load.
2. Note the bounding box to pick boundary faces by coordinates.
3. Write the idealization before solving: material E, nu, rho, yield; fixed faces; loaded faces; load magnitude/direction; neglected effects (contact, preload, plasticity, large deflection).
4. Hand calculation first: beam bending sigma = Mc/I, delta = FL^3/(3EI), Lame thick cylinder, or plate formulas as the sanity anchor.
5. Mesh with quadratic tetrahedra; record element size, node and element counts.
6. Solve static case; extract max displacement, von Mises distribution, reaction forces.
7. Modal case when asked: first modes, frequencies, mode shapes described in words.
8. Convergence: re-run with element size halved.
9. Check equilibrium, hand-calc agreement, margin, deflection versus thickness.
10. Report idealization, mesh table, results with convergence column, hand-calc comparison, contour image, margin, recommendations.
## Convergence rules
- Converged when max displacement changes under 2 percent and 99th-percentile von Mises under 5 percent between meshes.
- Max von Mises at a sharp re-entrant corner is a singularity and never converges; report stress at a small distance or add the real fillet.
- Thin shells need at least two elements through thickness or the stiffness error must be flagged.
- Bolted joints: model bolt-hole bearing area as fixed/load face, not the whole hole surface.
## Checks
- Equilibrium error under 1 percent: reactions balance applied loads.
- FEA agrees with hand calculation within about 15 percent in the nominal region, or the difference is explained.
- Margin = yield / von Mises (p99) minus 1, reported against the user target safety factor.
- Deflection small compared with thickness; if not, linear theory does not apply and that is stated.
- Natural frequencies: check first mode against a beam/plate estimate when geometry allows.
## Limits
- Linear elastic, small deflection, no contact, isotropic material.
- No plasticity, creep, fatigue life, buckling or crash claims from a linear static run.
- Welds, glued joints and press fits need explicit modelling choices, not merged solids by default.
- A pretty contour plot without convergence and hand check is not a result.
## Automotive examples
- Suspension bracket under braking load, engine mount, tow hook, jack stand leg: same idealization discipline, loads from vehicle mass and stated g factors.
- Safety-critical parts need professional validation beyond a quick FEA screening.
## Success criteria
- Idealization written, hand calc present, two meshes compared, equilibrium checked, margin and limits stated plainly.
## Load definition discipline
- Convert mass to force with g stated; dynamic factors for impact, braking or vibration named separately.
- Pressure loads need area and direction; bolt preload is not a simple external force on the part.
- Thermal loads need expansion coefficients and constraint conditions; uniform temperature in a free part creates no stress.
- Symmetry: model half or quarter only when geometry, loads and supports truly mirror, with correct symmetry constraints.
## Mesh quality
- Aspect ratio and Jacobian warnings reviewed; sliver elements near fillets pollute local stress.
- Refine around holes, fillets and load introduction, coarsen far field to keep solve time sane.
- Element size relative to smallest feature stated in the report.
## Modal notes
- Rigid-body modes near 0 Hz mean insufficient constraint, not a flexible part.
- Mode shapes checked visually for local flapping of thin features vs global bending/torsion.
- Added mass (motor, battery, fluid) changes frequencies; include or state exclusion.
## Reporting template
- Idealization, hand calc, mesh table, static/modal results, convergence, margin, limits, recommendations.
- Solver warnings and failed elements are reported, never filtered out of the summary.
