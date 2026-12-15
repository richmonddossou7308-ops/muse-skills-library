---
name: fuel-injection
description: "Fuel injection engineering: PFI, gasoline direct injection and diesel common-rail systems, injector nozzle flow, spray SMD/cone/penetration, rail pressure, injection timing/duration and multiple-injection strategy, emissions trade-offs and OBD injector codes. Use for injector sizing, spray or common-rail questions. Not for ECU tuning maps or defeating emissions controls."
---

# Fuel Injection Systems

Source: MP-AI-20/mechanical-engineering-skills fuel-injection (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for injection system analysis and sizing with numbers: pressures, hole
geometry, mass per stroke, spray metrics, timing.
Not for remapping ECUs to defeat emissions equipment.

## System types
- Port fuel injection (PFI/MPI): injector in intake port, 3-5 bar typical,
  good mixture preparation, wall-wetting transients.
- Gasoline direct injection (GDI): 100-350 bar, in-cylinder, charge cooling
  and stratified operation possible, particulate (PN) concern.
- Diesel common rail: 1000-2500+ bar, accumulator rail decouples pressure
  generation from injection events, pilot/main/post strategies.

## Nozzle flow
- Mass flow through nozzle: m_dot = Cd*A_nozzle*sqrt(2*rho_fuel*deltaP),
  Cd discharge coefficient about 0.65-0.85, deltaP = injection pressure
  minus cylinder pressure at injection.
- Hole diameter: diesel about 0.10-0.25 mm, GDI about 0.05-0.15 mm;
  precision EDM/laser drilling, hole count trades penetration vs atomisation.
- Static flow rating (cc/min at stated pressure) must be converted to
  dynamic delivered mass per pulse including opening/closing dead time:
  effective pulse width = commanded width - dead time (voltage dependent).

## Spray characterisation
- Sauter mean diameter SMD (D32): volume/surface mean droplet size; smaller
  SMD evaporates faster but penetrates less.
- Cone angle, penetration vs time after start of injection, air entrainment
  and wall impingement decide mixture quality and soot/HC formation.
- Higher pressure: finer atomisation, shorter injection duration, more
  pump work and leakage; optimum is system-specific, not maximum.

## Timing and strategy
- Start of injection in crank degrees BTDC, duration in ms and crank angle
  (duration_ms * RPM * 0.006 = degrees).
- Diesel multiple injection: pilot reduces ignition delay noise/NOx spike,
  main delivers torque, post injections manage soot/DPF regeneration.
- GDI split injection for catalyst heating and knock control.
- Rail pressure fluctuation between events affects delivered quantity:
  model or measure, do not assume constant.

## Emissions and diagnostics
- NOx vs particulate trade-off with timing/pressure/EGR; state the direction
  of each lever instead of promising both improve together.
- OBD-II (SAE J1979 / ISO 15031): injector circuit codes P0200-P0299
  (P0201 cylinder 1), misfire monitors, short/long-term fuel trim reading:
  large positive trim suggests under-delivery or unmetered air.
- Balance/contribution tests and return-flow (leak-off) measurement for
  common-rail injector health; compare cylinders, not absolute guesswork.

## Sizing workflow
1. Engine: displacement, cylinders, target power, BSFC, max RPM, fuel.
2. Fuel mass per cycle per cylinder at max power; max duty cycle target
   (keep injector duty below about 80-85% at peak).
3. Required static flow from mass, density and available injection window
   (crank degrees available at max RPM is the real constraint).
4. Check idle/low-load pulse width stays above minimum linear pulse.
5. Report pressure, hole count/diameter, flow, timing, spray metrics.

## Example
4-cylinder gasoline, 150 kW, BSFC 270 g/kWh: fuel flow 40.5 kg/h, per
injector 10.1 kg/h = 225 cc/min at rho 0.75. At 80% max duty choose about
280-300 cc/min injectors at rated pressure, then verify idle pulse width.

## Pitfalls
- Sizing on static flow while ignoring dead time at short pulses.
- Forgetting cylinder back-pressure in deltaP for direct injection.
- Comparing flow ratings quoted at different test pressures.
- High-pressure fuel safety: common-rail systems store lethal energy;
  depressurise per manufacturer procedure before opening lines.
