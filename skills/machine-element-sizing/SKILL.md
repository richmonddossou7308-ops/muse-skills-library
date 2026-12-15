---
name: machine-element-sizing
description: Sizes and checks machine elements — bolted joints, shafts (fatigue), rolling bearings (L10 life), helical springs, fillet welds, and spur gears — with shown work and safety factors. Use when the user asks to size, select, or verify a bolt, shaft, bearing, spring, weld, or gear. Do not use for pressure vessels, lifting equipment certification, or final safety sign-off.
---

# Machine Element Sizing
Source: BaratiLab/mechanical-engineering-skills (MIT, 2026), text-only adaptation; no bundled script is assumed, so compute explicitly (Python inline or hand calculation) and show every formula.
## Workflow
1. Identify the element and load case: static or fatigue, steady and alternating components, speed, temperature, corrosion, shock factor.
2. Collect inputs in SI (N, mm, MPa = N/mm2, N·mm, rpm). Convert user units first and state each conversion.
3. If material strength is missing, state the assumed grade and values (Sut, Sy, hardness) as an assumption, never as a measured fact.
4. If stress concentration Kf/Kfs is unknown, use a stated first-iteration default (shoulder fillet 1.3-1.7, keyway about 1.6) and flag it.
5. Compute, iterate size/grade/material until every check passes, then round up to a standard size and recompute.
6. Sanity-check one result with a one-line estimate and confirm agreement within about 20 percent.
7. Report assumptions, intermediate values, checks with the failure criterion named, and the recommendation.
## Formulas to show
- Bolt preload (reused connection): Fi = 0.75 x At x Sp; tightening torque estimate T = K x Fi x d, K about 0.20 dry, 0.15 lubricated.
- Bolt fatigue: alternating stress from the joint stiffness fraction; compare with the endurance limit of the grade, not with yield alone.
- Shaft torsion: tau = 16T/(pi d^3). Bending: sigma = 32M/(pi d^3).
- Shaft fatigue (DE-Goodman): 1/n = (Kf Ma / Se) + (sqrt(3) Kfs Tm / (2 Sut)) style terms must be written with the exact variant used.
- Endurance limit estimate: Se = ka kb kc kd ke x 0.5 Sut for steels, each Marin factor stated.
- Bearing L10 life: L10 = (C/P)^p million revolutions, p = 3 ball, p = 10/3 roller; hours = L10 x 10^6/(60 x rpm).
- Bearing equivalent load P = X Fr + Y Fa, with X/Y from the bearing type; state reliability correction if not 90 percent.
- Helical spring rate: k = d^4 G/(8 D^3 Na); Wahl factor Kw for corrected shear stress tau = Kw x 8 F D/(pi d^3).
- Spring checks: solid height, clash allowance, buckling for long springs, surge frequency if cyclic.
- Fillet weld throat: t = 0.707 h; shear on throat area A = t x L; bending needs weld-group section properties.
- Spur gear Lewis screening: sigma = Wt x Kv/(b m Y); state that AGMA 2001 / ISO 6336 is required for final design.
## Worked example pattern
- Input: M10 grade 8.8, 4 bolts, 24 kN separating load, fatigue case.
- Show At, proof strength, preload per bolt, external load per bolt, joint fraction, alternating stress, safety factor.
- If n_f < 1.5, move to M12 or grade 10.9 and recompute; do not merely assert the bigger bolt passes.
## Guardrails
- Never report a safety factor without naming its failure criterion (yield, fatigue, L10 life, buckling).
- Gear results are Lewis screening only.
- Weld bending requires weld-group unit properties; a throat-area-only calc is incomplete there.
- Automotive example: wheel bolts, suspension springs and gearbox shafts follow the same checks, but vehicle maker torque and reuse rules override generic values.
## Success criteria
- Units consistent, assumptions flagged, at least one hand sanity check, standard size chosen, PASS/FAIL per check with numbers.
## Detailed checks by element
- Bolted joint: check separation load, gasket relaxation if present, embedment loss, and whether reuse is allowed.
- Bolt torque scatter: friction variation dominates; torque-only tightening can scatter preload by plus/minus 25 percent or more.
- Shaft: check critical speed when long or fast; check keyway and shoulder stress concentration separately.
- Shaft deflection at bearings and gears often governs before stress does; state the deflection limit used.
- Bearing: check static safety factor C0/P0 for shock loads, minimum load to avoid skidding, lubrication and temperature derating.
- Bearing fits: rotating inner ring usually needs interference; housing fit depends on load direction and material.
- Spring: check stress at solid, free length tolerance, end type (closed, ground) and active coil count.
- Weld: check fatigue class of the joint detail; transverse attachments are far worse than longitudinal welds.
- Gear: check contact stress screening, undercut for low tooth counts, backlash and centre distance tolerance.
## Reporting template
- Case line: element, loads, speed, material, standard size chosen.
- Assumptions table with every defaulted value flagged.
- Intermediate values table with units.
- Checks list: criterion, computed factor, required factor, PASS or FAIL.
- Recommendation plus what would change it (higher load, temperature, corrosion).
- Check fretting and corrosion at fits when vibration or moisture is present.
- Record lubricant, surface finish and hardness pairing for sliding or rolling contacts.
- If the element is vehicle safety related, maker specifications and inspection intervals override generic sizing.
- State inspection or replacement interval implied by fatigue or bearing life result.
