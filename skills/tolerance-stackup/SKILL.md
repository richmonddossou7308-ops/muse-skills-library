---
name: tolerance-stackup
description: Runs 1-D tolerance stack-ups (worst-case, RSS, Monte Carlo) on a dimension chain, ranks contributors, and estimates reject rate against a gap specification. Use when the user asks about tolerance stack-up, gap/interference analysis, clearance between parts, or how to allocate tolerances. Do not use alone for 2-D/3-D angular stacks without sensitivity coefficients.
---

# Tolerance Stack-up
Source: BaratiLab/mechanical-engineering-skills (MIT, 2026), text-only adaptation; compute explicitly with Python inline when numbers matter.
## Workflow
1. Define the gap: name it, give its specification limits LSL and USL, and say what fails outside them.
2. Draw the loop in text, for example: Housing face -> bore bottom (+) -> bearing (-) -> spacer (-) -> gear hub (-) -> gap.
3. Build the chain table: dimension, nominal, plus tolerance, minus tolerance, direction sign, distribution, process capability if known.
4. Go around the loop in one direction; dimensions pointing the positive way are +1, the rest -1.
5. Enter unequal tolerances as plus/minus positive numbers and handle the mean shift explicitly.
6. Distribution: normal for controlled processes (state Cpk), uniform for unknown processes or purchased parts with no data.
7. Convert GD&T to plus/minus equivalents first: position diameter 0.2 becomes plus/minus 0.1 radial; flatness/parallelism become their own rows.
8. Compute nominal gap, worst case, RSS, and Monte Carlo if reject rate matters.
9. Rank contributors by variance share and recommend reallocation.
## Formulas
- Nominal gap = sum(sign_i x nominal_i).
- Worst case half-width = sum of tolerance half-widths (after mean shift correction).
- RSS half-width = sqrt(sum(t_i^2)) for independent, centred, normal-ish contributors at the same sigma level.
- Contributor share pct_rss = t_i^2 / sum(t_j^2) x 100.
- Monte Carlo: sample each dimension from its distribution, compute the gap, report mean, sigma, and ppm outside LSL/USL.
- Reject estimate from normal model: ppm from z = (limit - mean)/sigma; state that tails are model-sensitive.
## Interpretation
- Worst case inside spec: done; tolerances may even be loosened to save cost.
- Worst case fails but RSS/Monte Carlo passes: acceptable for high volume only if processes really are in control; state predicted ppm.
- Monte Carlo reject above about 2700 ppm (beyond plus/minus 3 sigma): redesign.
- Tighten only the top one or two contributors, or add an adjustment: shim, slotted hole, selective assembly, machined-at-assembly feature.
- Loosen contributors under about 5 percent share; tightening them buys almost nothing.
## Automotive examples
- Bearing endplay in a gearbox: housing depth, bearing widths, spacer, gear hub; too little preloads, too much rattles.
- Piston-to-head clearance: deck height, gasket compressed thickness, piston compression height, rod length, crank throw.
- Brake disc runout stack: hub face, disc hat, bearing play.
## Output format
- Loop diagram in text and the chain table.
- Results: Nominal, worst-case min/max, RSS min/max, Monte Carlo mean/sigma, reject ppm.
- Contributor ranking table; histogram description if simulated.
- Two or three concrete recommendations with expected effect in mm.
## Limits
- 1-D linear stacks only. For angular or 2-D/3-D chains, linearize with sensitivity coefficients: direction becomes partial derivative of gap with respect to each dimension, and say so.
- RSS assumes independence and centring; a shifted process mean invalidates the pretty number.
## Success criteria
- Sign convention consistent, mean shift handled, ppm tied to a stated distribution, recommendations target the dominant contributors.
## Worked mini-example
- Gap nominal: housing 50.00 minus bearing 17.00 minus spacer 12.00 minus hub 20.70 equals 0.30 mm.
- Tolerances: plus/minus 0.10, 0.05, 0.03, 0.08 respectively.
- Worst case half-width 0.26 mm, so gap ranges 0.04 to 0.56 mm.
- RSS half-width sqrt(0.10^2+0.05^2+0.03^2+0.08^2) = 0.14 mm, gap about 0.16 to 0.44 mm at the same sigma level.
- Contributor shares: housing about 51 percent, hub about 33 percent, bearing 13 percent, spacer 5 percent.
- Recommendation: tighten housing depth or add a selective shim; tightening the spacer is nearly useless.
## Data quality
- Ask whether tolerances are plus/minus 3 sigma process limits or drawing limits the supplier merely meets.
- Measured process means beat assumed centring; a 0.05 mm mean shift moves the whole gap distribution.
- Temperature expansion belongs in the chain for long aluminium-steel stacks.
- Measurement uncertainty of the inspection method should be small against the gap spec, ideally under 10 percent.
## Reporting template
- Loop, chain table, nominal, worst case, RSS, Monte Carlo ppm, contributor ranking, reallocation advice with mm effect.
