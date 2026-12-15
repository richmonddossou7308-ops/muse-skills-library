# Chapter 26: Lessons from Engineering Physical and Safety-Critical Systems

## Core Idea
Vehicles, aircraft, ships, rides, test facilities and factories are built under rules that software often learns late: failure is expensive or dangerous, so teams design for it, test in rising steps, simulate before they commit, and treat certification as part of the design. In this model these habits transfer to software when a mistake is costly to undo (payments, data migrations, unattended agents, safety-relevant products). Everything here is practitioner consensus unless marked *general knowledge* or *(position)*; figures from specific projects are omitted on purpose.

## 26.1 Redundancy needs independence, not just copies
- **Thesis**: a second component helps only if it fails for different reasons than the first.
- **Mechanism**: a vehicle that localises itself from several unlike sources (a ranging sensor, satellite positioning, wheel odometry) can detect when one source disagrees with the others; a launcher or aircraft carries spare engines and a tested backup computer; a facility has dual power feeds and two control centres that can take over from each other; a network has duplicated routes and sites. Three copies of the same part with the same flaw fail together; unlike sources give a cross-check, not only a spare.
- **Trade-off**: every extra source adds cost, weight, integration work and a new way to disagree; the system needs a rule for who wins when sources conflict.
- **Does not hold when**: the failure is correlated (same software bug, same power, same configuration push); redundancy then multiplies the blast radius. Connects to ch03.3 (untested fallback is a hope) and ch15 (correlated health checks).

## 26.2 Test in rising steps, with a check at every step
- **Thesis**: capability is earned in increments; each increment is verified before the next one is allowed.
- **Mechanism**: mapping at low speed before driving fast; load tests in stages with weights, then a run at maximum load, then simulated faults; accelerated tests that compress years of wear into days; non-destructive diagnostics before anything is taken apart. The structure is a ladder: bench, controlled field, limited real use, full use, and a written pass criterion for each rung.
- **Trade-off**: the ladder is slower than a single big launch; stages that skip checks are decoration.
- **Does not hold when**: the environment cannot be reproduced at a smaller scale (some failures appear only in full production); then use a canary with a hard abort rule (ch03.8).

## 26.3 The loop: test results return to the design
- **Thesis**: quality is decided early, and testing is a feedback source, not a final gate.
- **Mechanism**: errors made in the first stages propagate into everything built on them (in a production chain, a flaw at the start of the process shows up as scrap at the end), so the cheapest fix is the earliest one. Stress tests are defined **before** production starts, failures are documented, and the next design cycle changes the design, not only the inspection.
- **Trade-off**: early definition of tests slows the first prototype.
- **Does not hold when**: the requirement is still unknown; then an exploratory prototype comes first and is thrown away rather than hardened.

## 26.4 Simulate first; fail where it is free
- **Thesis**: a model or digital twin lets you break things at zero cost, and it earns trust only after it is compared with reality.
- **Mechanism**: simulation benches test a system before the field; simulators of vehicles or ships need **coherence between what is seen and what is felt**, otherwise users get motion sickness or learn the wrong habits; the planning of a mission uses simulation to reduce later corrections. Evacuation, fire and fault scenarios are simulated for each design, not once for the whole.
- **Trade-off**: building and maintaining the model is a cost; a model tuned on past data can hide new failure modes.
- **Does not hold when**: the model's assumptions were never validated against a measurement; then it produces confident nonsense. Re-validate whenever the real system changes.

## 26.5 Control the measurement before trusting the result
- **Thesis**: a stable, controlled experiment beats a high-peak one.
- **Mechanism**: in a wind tunnel the useful properties are flow stability, temperature control and good sensors, not the highest speed; models are scaled so that the relevant behaviour stays representative; **only one setting is changed at a time**, so a difference has one cause. The software analogue is a controlled A/B test or a prototype in an isolated environment before scaling (*general knowledge*).
- **Trade-off**: one change at a time is slow; a scale model may drop the effect you care about.
- **Does not hold when**: factors interact strongly; then use a designed experiment with several factors varied in a planned way (hand off to `scientific-thinking`).

## 26.6 Keep critical systems separate and reuse proven parts
- **Thesis**: isolate what must not fail from what may, and prefer components that already survived real use.
- **Mechanism**: flight-critical functions are separated from non-critical ones so a fault in the second cannot reach the first; emergency abort paths exist and are rehearsed; reuse of field-proven components reduces unknowns, while novel parts get the heaviest testing. The software form is a small trusted core, isolation of experimental features, and a kill switch that does not depend on the thing being killed.
- **Trade-off**: separation costs duplication and integration effort; reuse can carry old constraints.
- **Does not hold when**: the proven part was proven under different conditions (load, environment, version); reuse then imports a risk that looks like safety.

## 26.7 Performance under stress, and rehearsal in steps
- **Thesis**: human and system performance rise with moderate pressure, then collapse past a threshold; training moves the threshold.
- **Mechanism**: emergencies are decomposed into small procedural steps that are practised on the ground, one by one, until they run without thinking; marks that make errors visible at a glance (a paint stripe across a tightened bolt) catch a loosened part during a routine look. Applied to operations: runbooks with discrete steps, drills, and invariants that are visible on a dashboard rather than buried in logs.
- **Trade-off**: drills take time away from delivery; visible markers add clutter.
- **Does not hold when**: the procedure itself is wrong; rehearsing a bad runbook hardens it.

## 26.8 Diagnose before repair, recalibrate after
- **Thesis**: read the fault first; and after an intervention, re-verify what depends on the thing you changed.
- **Mechanism**: a repair shop reads the diagnostic state before replacing parts; after a windscreen or bumper intervention the driver-assistance sensors must be recalibrated, because a part that looks identical can move the geometry the sensors rely on. For software, after a dependency, schema or model change, re-run the checks that depend on it (evaluation sets, thresholds, alert limits).
- **Trade-off**: recalibration costs time and equipment.
- **Does not hold when**: the change is provably isolated (no shared state, geometry or threshold).

## 26.9 Automation levels and who is responsible
- **Thesis**: say what the system does, who monitors it, and who is responsible at each level.
- **Mechanism**: the standard driving-automation scale runs from 0 (no automation) to 5 (no human needed); at the common assistance level the human remains responsible and must be able to take over at any moment. Sensors trade off cost, data volume and operating conditions (rain, glare, darkness), so no single sensor family wins everywhere. Safety statistics published by an interested party need an independent test before use; the same applies to an unattended software agent: write down what it may do alone, what it proposes, and what it must never do.
- **Trade-off**: a human supervisor can become inattentive when the system is usually right (*general knowledge*); a fully manual process is slow.
- **Does not hold when**: the operating domain is narrow and closed (a fenced warehouse, a fixed route); higher autonomy is then easier to bound and verify.

## 26.10 Novel ideas: separate the proof, the claim and the rules
- **Thesis**: for an ambitious concept, keep three questions apart.
- **Mechanism**: (1) what has been demonstrated technically, (2) what the promoter claims about cost, speed or scale, (3) which regulatory and certification constraints decide whether it can ship. The last is often the real bottleneck for transport, energy and medical-type systems. In digital products the same holds for compliance and platform rules.
- **Trade-off**: early regulatory work slows the demo.
- **Does not hold when**: the product has no regulated surface; then the first question usually dominates.

## 26.11 Design in the non-functional requirements
- **Thesis**: safety, emissions, utilities and operability are not correction items for the end.
- **Mechanism**: large builds start from the customer and the dynamics, run structural analysis for each part, simulate safety scenarios, and build by blocks with services installed before final assembly. Software equivalents: security, privacy, observability and recovery are part of the first design review (ch01, ch15).
- **Trade-off**: a bigger design phase before visible progress.
- **Does not hold when**: the work is a disposable experiment with no users or data.

## 26.12 Checklist
1. Are the redundant sources independent, and what resolves a disagreement?
2. Is there a test ladder with a written pass criterion and an abort rule at each rung?
3. Were stress and failure tests defined before building?
4. Has the simulation been validated against a measurement, and is it re-validated after changes?
5. Does each experiment change one thing at a time?
6. Is the critical core isolated, with a kill switch it does not depend on?
7. After a change, which calibrations and thresholds were re-verified?
8. Who is responsible at each autonomy level?
9. Are technical proof, claim and regulatory constraints separated for ambitious ideas?

## Handoffs
- Deployment safety in software, canaries, drills: ch03, ch15.
- Reviewing and verifying what an agent produces: `coding-with-agents` ch03, ch08.
- Evidence and experiment design: `scientific-thinking`.
- Energy-chain and measurement physics behind some examples: `physics-and-math-ideas` ch11.
