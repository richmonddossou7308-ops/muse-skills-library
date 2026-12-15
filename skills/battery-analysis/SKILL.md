---
name: battery-analysis
description: Use for battery materials research and electrochemistry: analyzing cycling data from potentiostats (Biologic, Arbin, Maccor), predicting electrode voltages and capacities, electrochemical stability windows, impedance spectroscopy (EIS) fitting, battery modeling, cathode/anode screening, solid electrolyte analysis, or any lithium/sodium-ion battery workflow. Always specify chemistry and normalization; safety limits for damaged or swollen cells override analysis.
---

# Battery Analysis
Source: charlesxjyang/science-software-skills battery-analysis via SkillMD (MIT, 2026), text-only adaptation.
## Critical rules
1. Always specify battery chemistry: Li-ion, Na-ion, solid-state, lead-acid; voltage windows and methods differ.
2. Parse cycling data from native potentiostat format when possible; CSV exports lose mass loading, area and protocol metadata.
3. Report capacities normalized correctly: mAh/g needs accurate active mass, mAh/cm2 needs electrode area; state which.
4. Voltage profiles shift with C-rate; never compare 0.1C and 1C profiles without noting rate.
5. Coulombic efficiency is the key cycling metric; practical cells typically need CE above 99.9 percent, plotted on expanded scale.
6. Computational screening checks electrochemical stability window vs Li/Li+ , not only thermodynamic stability.
7. Temperature, rest periods and formation cycles are reported with every dataset.
## Cycling data workflow
1. Identify instrument and format: Biologic .mpr, Arbin/Maccor via cellpy-style readers, or documented CSV columns.
2. Inspect columns and units before plotting: time, voltage, current sign convention, capacity, cycle index.
3. Separate formation cycles (first 1-3, SEI formation, irreversible loss) from steady cycling.
4. Per cycle compute charge capacity, discharge capacity, CE, average charge/discharge voltage, energy efficiency.
5. Plot capacity and CE vs cycle, voltage profiles at selected cycles, differential capacity dQ/dV when phase transitions matter.
6. Rate capability: capacity at each C-rate normalized to low-rate capacity, same temperature and SOC window.
7. Retention: capacity at cycle N over reference cycle, reference named explicitly.
## EIS workflow
1. Load frequency, Z real, Z imaginary; remove instrument artefacts below zero with the rule stated.
2. Check Kramers-Kronig consistency or at least smoothness and repeatability before fitting.
3. Choose equivalent circuit with physical meaning: R0 ohmic, R1-CPE1 charge transfer, Warburg diffusion element.
4. Fit with sensible initial guesses and bounds; report residuals, not only parameters.
5. Nyquist plot data and fit together, equal aspect, frequency direction annotated.
6. Area-normalize resistance to ohm cm2 when comparing cells of different size.
## Computational screening
- Insertion electrode: average voltage, theoretical gravimetric capacity, energy density from phase-diagram entries.
- Stability window: sweep alkali chemical potential; electrolyte decomposition limits are critical for solid electrolytes.
- Compatibility corrections and database version recorded; hypothetical teaching data never presented as assessed data.
- Screening ranks candidates; synthesis and cycling decide reality.
## Common metrics and targets (screening context)
- Cathode gravimetric capacity above 150 mAh/g; CE above 99.9 percent; rate retention above 80 percent at 2C vs 0.1C.
- Cycle retention above 80 percent after 500 cycles; first-cycle efficiency above 85 percent.
- Voltage hysteresis under 0.2 V; area-specific resistance under 20 ohm cm2 from EIS fitting.
- Targets vary by chemistry and application; state the application before judging.
## Pitfalls
- Mass loading errors propagate directly into capacity; verify active mass and binder/carbon fractions.
- Calendar ageing during rests masquerades as cycle fade; note rest history.
- Two-electrode coin cells mix cathode and anode contributions; reference electrode separates them.
- Capacity rises about 1 percent per degree C in some ranges; temperature drift fakes improvement.
- Swollen, punctured or thermally abused cells: stop, isolate, follow local hazardous-waste procedure; no cycling for curiosity.
## Reporting template
- Chemistry, cell format, normalization, protocol, temperature, metrics table, plots described, pitfalls checked, conclusion with uncertainty.
## Success criteria
- Chemistry and normalization explicit, CE and retention computed per stated definitions, EIS fit residuals shown, screening data provenance recorded.
## Differential capacity and degradation
- dQ/dV peaks track phase transitions; peak shift and area loss separate lithium inventory loss from active-material loss qualitatively.
- Voltage fade, impedance growth and CE trend together distinguish interface growth from particle cracking hypotheses.
- Post-mortem claims need teardown evidence; cycling curves alone rarely prove a mechanism.
## Pack and vehicle context
- Cell capacity in Ah and energy in Wh scale by series/parallel counts; weakest series group limits usable pack capacity.
- BMS SOC estimation errors mimic capacity fade; check coulomb counting calibration and rest voltage.
- Fast-charge acceptance depends on temperature and SOC; cold charging risks lithium plating in graphite anodes.
## Data hygiene
- Raw files archived unchanged; analysis scripts record filtering, cycle indexing and sign conventions.
- Outlier cycles from instrument interruptions flagged, not silently deleted.
## Reporting template
- Chemistry, format, normalization, protocol, metrics, plots, degradation interpretation, safety notes.
