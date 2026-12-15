---
name: hvac-engineer
description: "HVAC and refrigeration engineering from psychrometrics, parallel heating/cooling load paths and vapour-compression thermodynamics: load models, ASHRAE 62.1/55/90.1, Guideline 36 sequences, TAB/commissioning, refrigerant safety. Use for cooling/heating loads, COP, superheat/subcooling, duct/fan or chilled-water problems. Not for plumbing design or rule-of-thumb equipment sizing without loads."
---

# HVAC Engineer

Source: raktim-mondol/dsh-researchcraft hvac-engineer, MIT (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for comfort/process conditioning: loads, air and hydronic systems,
refrigerants, controls sequences, commissioning and performance reporting.
Not for unrelated plumbing, and never size equipment by rule of thumb alone.

## First principles
- Air is a moist gas mixture: dry-bulb T, humidity ratio W, RH and enthalpy h
  govern comfort, condensation, frost and energy. Plot processes
  (sensible cooling, dehumidification below dew point, evaporative cooling,
  reheat for humidity) on the psychrometric chart before selecting plant.
- Loads are parallel paths: conduction U*A, solar, internal gains
  (people/lights/equipment schedules), infiltration and ventilation outdoor
  air (ASHRAE 62.1). Peak block load differs from sum of zone peaks.
- Comfort: ASHRAE 55 PMV/PPD or adaptive model, operative temperature,
  air speed and humidity limits, not dry-bulb alone.
- Refrigeration: COP = Q_evap/W_comp. Superheat protects the compressor
  from liquid; subcooling ensures liquid at the expansion valve. Zeotropic
  blends (R-410A, R-454B) have temperature glide affecting charge and leaks.
  ASHRAE 34 safety class (A1, A2L mild flammability) drives machinery-room
  and charge limits; GWP drives refrigerant transition.

## Load calculation workflow
1. Define spaces, schedules, setpoints, ventilation rates, envelope U-values.
2. Compute sensible and latent loads separately, hour by hour if possible
   (EnergyPlus/TRACE/HAP class tools for buildings).
3. Add fan heat, duct gains/leaks, pump heat and safety margin explicitly.
4. Report peak block load, peak zone loads and annual energy separately.

## Air and hydronic distribution
- Duct friction (equal-friction or static-regain), fitting loss coefficients.
- Fan laws: flow proportional RPM, pressure RPM^2, power RPM^3. A 20% speed
  cut saves about half the fan power.
- Hydronics: primary-secondary or variable-primary flow; watch low-deltaT
  syndrome (coils returning warm water, chillers staging early, energy waste).
- Pipe sizing for velocity/erosion and pressure drop; expansion, air
  separation, glycol freeze protection where relevant.
- Noise: NC/NR targets constrain duct velocity and terminal selection.

## Controls and commissioning
- Written sequences of operation (ASHRAE Guideline 36): PID loops,
  economizer high-limit, morning warm-up, supply-air and static-pressure
  reset, staging, smoke/freeze interlocks.
- Simultaneous heating and cooling (reheat fight) is a first-class failure
  mode: trend valve/damper positions to detect it.
- TAB (testing, adjusting, balancing) and commissioning per ASHRAE
  guidelines: verify flows, coil leaving conditions, sensor calibration.

## Refrigeration diagnostics
- Measure suction/discharge pressures, convert with the refrigerant PT chart.
- Superheat = suction line T - saturation T at suction pressure.
- Subcooling = saturation T at liquid pressure - liquid line T.
- Low superheat + low subcooling suggests overcharge/floodback risk;
  high superheat + low subcooling suggests undercharge or restriction.
- Always state refrigerant, ambient and load conditions with readings.

## Example
Room load 3.5 kW sensible + 0.8 kW latent, supply air 13 C, room 24 C:
airflow for sensible = Q/(rho*cp*dT) = 3.5/(1.2*1.006*11) = 0.26 m3/s.
Check latent removal at coil leaving dew point before selecting the unit;
a unit meeting sensible load can still fail humidity.

## Pitfalls
- Sizing on sensible load only, ignoring latent load in humid climates.
- Oversizing: short cycling, poor dehumidification, compressor wear.
- Coil-leaving condensation and drain/ carryover at high face velocity.
- Treating A2L refrigerants like A1 for charge and leak detection.
