---
name: power-pcb-design
description: "Design and review power-electronics PCBs with a human approval gate after every step: electrical net table, commutation and gate loops, insulation clearance/creepage, copper/via sizing, thermal and EMC evidence. Use for buck/boost/inverter layout review in KiCad, Altium or similar, Si/IGBT/SiC/GaN. Not for certifying safety/EMC compliance: standards and measurement remain the authority."
---

# Power PCB Design Review

Source: ChengminLi/AI-PCB-layout power-pcb-design (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use to work like a careful power-layout engineer, stopping for approval
after every step: approve, approve with changes, redo, or stop.
This skill does not certify safety or EMC compliance and does not produce
a finished board at first try; it structures evidence and decisions.

## Step discipline (nine gated steps)
1. Requirements: topology, power, voltages, currents, switching frequency,
   environment, applicable standards, fab/assembly constraints.
2. Electrical net table: worst-case peak voltage, dv/dt, RMS current and
   di/dt for each key node/path from simulation or calculation; these
   become layout constraints, not decoration.
3. Circuit and models: device selection (Si, IGBT, SiC, GaN), gate drive,
   magnetics, sensing; loss estimate per device.
4. Switching loops: trace commutation cell and gate charge/discharge loops
   from the switching states; minimise loop area/inductance, Kelvin source
   connections, common-mode paths identified.
5. Insulation: clearance, creepage and solid insulation derived from the
   applicable standard inputs (working voltage, overvoltage category,
   pollution degree, material group), never copied from example values.
6. Copper capability: conductor and via sizing from worst-case RMS current
   and permitted temperature rise; parallel vias, plane splits checked.
7. Thermal: loss map to heatsink/ambient path, thermal vias, interface
   materials; junction temperature estimate with margin.
8. EMC/layout review: return paths, plane integrity, snubbers, shielding,
   connector/filter placement at board edge.
9. Verification plan: double-pulse test, thermal soak, insulation test,
   conducted/radiated pre-compliance; list missing evidence explicitly.

## Layout principles
- Commutation loop (input cap - high-side - low-side - return) as small
  as physically possible; capacitor placement is a power component decision.
- Gate loop separate from power loop; gate resistor close to device;
  avoid shared source inductance (Kelvin connection).
- Current sensing (shunt/Hall) placed so switching noise does not corrupt
  measurement; Kelvin sense routing to the amplifier/ADC.
- High dv/dt nodes kept small copper area and away from control/sense
  circuits; guard/shield where capacitive coupling matters.
- Creepage slots and keepouts under isolators/transformers respected in
  every layer, including inner planes.

## Calculations to show
- Conduction + switching losses per device, dead-time diode loss.
- Copper resistance and I2R heating for critical paths; via current sharing.
- Loop inductance estimate vs overshoot: V = L*di/dt at turn-off, checked
  against device voltage rating with derating.
- Clearance/creepage numbers with standard table inputs cited.

## Review output per step
Short report: inputs used, derived constraints, layout consequences,
open risks, decision needed. Wait for approval before the next step.
Tool mapping: KiCad 9 covered in most detail; concepts transfer to
Altium, Allegro/OrCAD, Xpedition/PADS, Fusion.

## Pitfalls
- Routing power like signals: thin necks, single vias on high RMS paths.
- Copying creepage from a reference design with different voltage/PD.
- Gate loop sharing power source path: false turn-on at high dv/dt.
- Declaring EMC fine from layout inspection without measurement.
