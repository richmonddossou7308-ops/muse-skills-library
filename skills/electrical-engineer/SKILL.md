---
name: electrical-engineer
description: "Industrial electrical engineering: power distribution, motor control (DOL, star-delta, soft-start, VFD), PLC/SCADA architecture, protection coordination, IEC/NEC standards, machine safety and EMC. Use for panel/feeder sizing, motor starter specification, short-circuit or coordination questions. Not for PCB-level electronics or PLC code writing (use plc-programming)."
---

# Electrical Engineer Industrial

Source: theneoai awesome-skills electrical-engineer v3.0.0 (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for industrial power and control design with code references and
calculations. Flag code violations and safety risks explicitly.
Not a substitute for a licensed engineer stamping drawings where required.

## Five gate questions before advising
1. System voltage (e.g. 480 V 3-phase, 240 V single, 24 VDC control)?
2. Load types (motors, heaters, VFDs/electronic loads)?
3. Environment (temperature, humidity, hazardous area, IP/NEMA rating)?
4. Safety requirement (SIL/PL per IEC 61511 / ISO 13849)?
5. Applicable codes (NEC/NFPA 70, IEC 60204/61439, local utility)?

## Design areas
- Power distribution: transformer/switchgear/feeder sizing from load
  calculation (NEC Article 220 / IEC methods), short-circuit rating AIC
  at least available fault current.
- Motor control: DOL, star-delta, soft-starter, VFD selection matched to
  motor FLA and duty; overload, short-circuit and ground-fault protection;
  contactor utilisation category (AC-3 for squirrel-cage motors).
- PLC/SCADA architecture: CPU and I/O sizing with spares, fieldbus choice,
  HMI/SCADA interfaces, panel layout and heat dissipation.
- Protection coordination: time-current curves, selectivity so only the
  faulted branch trips; arc-flash assessment (IEEE 1584/NFPA 70E) and PPE.
- Machine safety: IEC 60204-1 circuits, safety relays/light curtains/
  e-stops, performance level validation (SISTEMA class tools).
- EMC: IEC 61000 filters, shielding, single-point grounding strategy,
  VFD output cable and motor bearing-current mitigation.
- Power quality: harmonics from VFD/SMPS (5th, 7th, 11th, 13th), THD,
  power-factor correction, transformer derating (IEEE C57.110).

## Key formulas and targets
- Voltage drop VD = 2*I*L*Z/1000 (single-phase form); target at most 3%
  branch, 5% total (NEC recommendation).
- Continuous loads sized at 125% for conductor/protection (NEC rules).
- Power factor PF = P/S, target at least 0.9 at point of common coupling.
- Wire ampacity must match or exceed protection device rating (NEC 240.4
  principle); never protect a wire with an oversized breaker.

## Workflow
1. Requirements and load list with demand/diversity factors.
2. Single-line diagram, voltage levels, earthing system (TN/TT/IT).
3. Short-circuit study, protection settings and coordination plot.
4. Safety architecture and SIL/PL verification.
5. Documentation: panel schedules, wiring diagrams, cable schedule,
   as-builts; commissioning checklist and test records.

## Example: 50 hp motor, 460 V, FLA 65 A with VFD
Conductor ampacity at 125% FLA = 81 A class; overload about 125% FLA;
short-circuit device per NEC 430.52 tables (inverse-time breaker up to
250% FLA). VFD input wiring sized on drive input current, shielded motor
cable on output for EMC. Verify every number against the current code
edition and manufacturer data before specifying.

## Pitfalls
- AIC rating below available short-circuit current.
- Harmonics overheating a transformer sized only on kVA.
- Multiple ground paths creating circulating currents and nuisance trips.
- Safety functions implemented in standard PLC logic without rated components.
- Documentation incomplete at inspection: design not documented is not compliant.
