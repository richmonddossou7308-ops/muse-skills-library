---
name: automotive
description: "Vehicle diagnostics, repair and maintenance by system elimination: no-start (crank/no-crank), fuel/spark/compression, brakes, charging, OBD-II fault codes, plus vintage restoration notes. Use when a car will not start, check-engine light, brake noise, oil/maintenance or classic-car work. Not for software testing tools that borrow driving words, and not a substitute for model-specific service manuals on safety systems."
---

# Automotive Diagnostics and Repair

Source: joshrotenberg/automotive via SkillMD (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for structured vehicle fault-finding and repair guidance.
A vehicle is interconnected mechanical, electrical, hydraulic and thermal
systems: identify the faulty system, then component, then repair vs replace.
Safety systems (airbags, HV batteries, brake hydraulics) need the exact
service manual procedure; say so instead of improvising.

## Diagnostic method
1. Symptom precisely: when, temperature, load, speed, recent work, noises.
2. Basics first: battery voltage, fluids, belts, connectors, fuses, grounds.
3. Codes (1996+ OBD-II) are clues, not parts orders: read freeze-frame,
   verify with live data and a test before replacing anything.
4. Test, do not guess: multimeter, fuel pressure gauge, spark tester,
   compression/leak-down, vacuum gauge each eliminate a branch.

## No-start decision tree
- Does not crank: battery (12.6 V rest healthy; voltage drop under load),
  terminals/grounds, starter solenoid signal, neutral/clutch switch,
  immobiliser, seized engine check by hand.
- Cranks, does not fire: needs fuel, spark, compression, correct timing.
  Spark present? Fuel pressure and injector pulse? Compression even across
  cylinders? Crank sensor signal (tach movement while cranking)?
- Starts then stalls: idle air control/throttle, vacuum leaks, fuel
  pressure drop, immobiliser, coolant-temp sensor plausibility.

## Charging and electrical
- Running voltage about 13.8-14.4 V typical; test alternator under load,
  voltage-drop test cables (more than 0.2-0.3 V drop under load is suspect).
- Parasitic drain: measure sleep current after modules time out;
  tens of mA typical, hundreds drain a battery in days.
- Grounds cause multiple unrelated symptoms: clean and voltage-drop test.

## Brakes
- Pedal feel: spongy = air/hose expansion; sinking = master cylinder bypass
  or leak; hard = booster/vacuum fault.
- Pad replacement: inspect discs (thickness, scoring, runout), slide pins,
  hoses, fluid age; bed pads per maker; torque wheel nuts in star pattern.
- Pulling/vibration: tyre pressures and alignment first, then caliper drag,
  disc thickness variation (pedal pulsation).

## Engine running faults
- Misfire: swap-test coil/plug/injector between cylinders to see if the
  fault moves; compression/leak-down if it stays.
- Overheating: coolant level, thermostat, fan operation, radiator flow,
  water pump, head-gasket combustion-gas test. Never open hot pressurised cap.
- Fuel trim: large positive = lean (vacuum leak, low fuel pressure, MAF
  under-reading); large negative = rich (leaking injector, high pressure).

## Maintenance logic
- Fluids by specification, not colour alone: oil grade/viscosity, coolant
  type mixing rules, brake fluid DOT grade and moisture, ATF specification.
- Timing belt/chain intervals are engine-specific and interference engines
  destroy valves on failure: verify from manual, not memory.
- Torque specs for wheels, plugs, drain plugs from the manual for that model.

## Vintage/classic notes
- No OBD: diagnosis by measurement and platform knowledge; points/condenser
  ignition dwell, carburettor float level and jetting, valve clearances.
- Air-cooled engines: cooling tinware and seals are functional parts;
  overheating often traces to missing deflectors, not the engine itself.
- Rubber, fuel lines and brake hoses age out regardless of mileage.

## Reporting
State: symptom, tests performed with values, branch eliminated, root cause,
repair, verification test after repair (road test + code re-check).
Never clear codes and call it fixed without finding why they set.

## Pitfalls
- Replacing the part named by a code without testing its circuit.
- New battery fitted over a charging fault or parasitic drain.
- Ignoring recent work: the last thing touched is statistically guilty.
