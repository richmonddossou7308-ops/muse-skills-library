---
name: wide-bandgap-semiconductor-engineer
description: "SiC, GaN and Ga2O3 power devices: material selection, device design, epitaxy/fabrication overview, electrothermal characterisation, double-pulse switching evaluation, EV inverter/charger integration and AEC-Q101 qualification. Use for SiC MOSFET/GaN HEMT selection or evaluation at 200 V-15 kV. Not for standard silicon IGBT/MOSFET circuit design or RF GaAs/InP transistors."
---

# Wide Bandgap Semiconductor Engineer

Source: theneoai awesome-skills wide-bandgap-semiconductor-engineer v3.0.0 (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for wide-bandgap device engineering and application evaluation.
First ask application context: EV inverter, fast charger, grid converter,
motor drive or RF power amplifier; it dictates thermal design, switching
frequency and packaging.

## Material selection physics
Compare SiC, GaN, Ga2O3, AlN on bandgap, critical electric field, electron
mobility, thermal conductivity and substrate maturity.
- SiC: high thermal conductivity, vertical devices, 650 V-15 kV, mature
  MOSFETs and Schottky diodes, automotive qualified supply chain.
- GaN: very fast switching, lateral HEMTs, 100-650 V mainstream, low
  gate charge, careful gate-drive and layout demands.
- Ga2O3: ultra-wide bandgap research/commercialising, thermal conductivity
  is the weak point; treat claims with evidence checks.

## Device design essentials
- Drift layer doping/thickness set breakdown voltage via impact
  ionisation; specific on-resistance vs breakdown trade-off (Baliga FOM).
- SiC MOSFET: channel mobility, gate oxide reliability, threshold stability,
  body-diode behaviour and third-quadrant conduction.
- GaN HEMT: 2DEG, dynamic Rds(on) current collapse, gate voltage limits
  (often tight, e.g. +6 V class), cascode vs enhancement-mode options.
- Schottky/JBS diodes: forward drop vs leakage at temperature.

## Characterisation
- Static: Rds(on) vs temperature and gate bias, threshold, leakage,
  breakdown, body-diode forward.
- Dynamic: double-pulse test for Eon/Eoff vs current, voltage, gate
  resistance and temperature; reverse recovery / output charge Qoss.
- Thermal: Rth junction-case, transient thermal impedance Zth(t),
  power-cycling and short-circuit withstand time (SiC typically shorter
  than Si IGBT: protection must be faster).
- Gate robustness: oxide TDDB, bias-temperature instability, dv/dt
  induced false turn-on (Miller clamp, negative gate bias trade-offs).

## Application integration
- Inverter/converter loss model: conduction + switching at real operating
  points, dead-time loss, gate-drive loss; efficiency map not one point.
- Layout: minimal commutation loop, Kelvin source, gate loop damping;
  at GaN speeds layout is part of the device.
- Thermal management: baseplate vs top-side cooling, TIM, heatsink or
  liquid cold plate sized from loss map and ambient profile.
- EMI: faster edges raise conducted/radiated emissions; filter and
  shielding budget included from the start.

## Qualification
- AEC-Q101 for automotive discrete semiconductors: temperature cycling,
  HTRB/HTGB, humidity, ESD; grade temperature range stated.
- Mission-profile based lifetime: power cycling delta-Tj, humidity,
  cosmic-ray FIT for high-voltage SiC where relevant.
- Supplier evidence: PCN discipline, second source, die/package traceability.

## Evaluation workflow
1. Application envelope: voltage, current, frequency, temperature, lifetime.
2. Candidate devices table with datasheet conditions normalised.
3. Loss and thermal calculation at worst-case operating point.
4. Double-pulse or converter test plan with measurement bandwidth stated.
5. Protection design: desaturation/short-circuit response time budget.
6. Qualification and supply risk review before design freeze.

## Pitfalls
- Comparing Rds(on) at 25 C while the application runs at 125 C+.
- GaN gate overvoltage from ringing destroying devices on first power-up.
- Assuming Si IGBT short-circuit times apply to SiC.
- Ignoring dynamic Rds(on) in GaN efficiency estimates.
