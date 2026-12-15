---
name: mechanics-visuals
description: Produces clean, correct mechanics teaching figures — Mohr circle, shear/moment/deflection diagrams, S-N curves, stress-strain curves, and free-body diagrams — as PNG/SVG for slides, notes, or exams. Use when the user asks to draw, plot, or visualize a mechanics concept, an FBD, a beam diagram, or a stress state. Numbers in the figure must match the calculations shown.
---

# Mechanics Visuals
Source: BaratiLab/mechanical-engineering-skills (MIT, 2026), text-only adaptation; draw with matplotlib or SVG and compute values explicitly.
## Workflow
1. Pin down the scenario: geometry, loads, supports, sign convention, units.
2. If teaching, ask once which textbook convention is followed; default Shigley/Hibbeler.
3. Compute the numbers first, then draw; the picture and the values must agree.
4. Verify one value against a closed form and state the comparison.
5. Deliver PNG for viewing, SVG for slides when useful, and a 2-3 sentence caption with key numbers.
## Figure types
- Mohr circle: centre C = (sx+sy)/2, radius R = sqrt(((sx-sy)/2)^2 + txy^2), principal stresses C plus/minus R, angle theta_p = 0.5 atan2(2txy, sx-sy).
- Mark original faces, principal planes and maximum shear points; state sign convention for shear on the circle.
- Beam diagrams: reactions first, shear V(x), moment M(x), slope and deflection with boundary conditions; mark maxima and zero crossings.
- Closed forms to verify: simply supported centre load Mmax = PL/4, deflection PL^3/(48EI); cantilever end load delta = PL^3/(3EI).
- S-N curve: log cycles axis, endurance limit knee for steels, Basquin slope region, annotate Sut, Se and the design point.
- Stress-strain: elastic slope E, yield, ultimate, fracture, offset yield construction at 0.2 percent, resilience and toughness areas if relevant.
- Ramberg-Osgood style curve when a smooth model is needed: state sy, Sut and hardening exponent n used.
- Free-body diagram: body as light shape, every force as a labelled arrow from its point of application, reactions in a different colour, coordinate triad in a corner.
- Check equilibrium numerically (sum Fx, sum Fy, sum M residuals near zero) and print residuals before showing the figure.
## Style rules
- One accent colour for loads, one for reactions, grey for geometry.
- SI units, every axis labelled with unit, titles under about eight words.
- Never more than one concept per figure unless the user asks.
- Fonts large enough for slides; line widths visible when printed in greyscale.
- Grid light or absent; data ink dominates.
## Common errors to prevent
- Shear sign flipped between diagram and moment slope dM/dx = V.
- Deflection curve drawn with wrong curvature sign where moment changes sign.
- Mohr circle shear axis inverted relative to the stated convention.
- S-N curve plotted linear in cycles, hiding the knee.
- FBD missing reaction components or showing internal forces on a whole-body diagram.
## Worked pattern
- Input sx 80 MPa, sy -40 MPa, txy 30 MPa: C 20, R 67.1, principals 87.1 and -47.1 MPa, theta_p about 13.3 degrees.
- Beam L 2000 mm simply supported, point load and UDL: report reactions, Vmax, Mmax location, max deflection and verification value.
## Success criteria
- Figure values match calculations, convention stated, equilibrium or closed-form check shown, caption carries the key numbers.
## Additional figure guidance
- Principal element sketch beside Mohr circle, with rotated element angle and sign of rotation stated.
- Maximum shear element at 45 degrees to principal planes, normal stress equal to centre value.
- Beam deflection shape must satisfy support conditions: zero deflection at simple supports, zero slope at fixed ends.
- Point load creates shear jump equal to load and slope change in moment diagram, not a moment jump unless a couple acts.
- UDL gives linear shear and parabolic moment; triangular load gives quadratic shear and cubic moment.
- Stress-strain: engineering vs true stress labelled; necking point at ultimate tensile strength on engineering curve.
- Fatigue Goodman diagram: alternating vs mean stress, yield line and endurance line, design point and load line.
- Column buckling curve: Euler hyperbola capped by yield, slenderness ratio axis, effective length factor stated.
## Accessibility and reuse
- Colourblind-safe palette, markers differ by shape as well as colour.
- Alt text or caption states the takeaway number for screen readers and print.
- Save vector SVG for documents and PNG at 200+ dpi for slides.
## Reporting template
- Scenario, convention, computed key values, verification comparison, figure files, caption.
- Figure file names carry scenario and units so later reuse cannot confuse variants.
