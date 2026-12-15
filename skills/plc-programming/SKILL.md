---
name: plc-programming
description: "Design, write and extend PLC programs end to end: control narrative and I/O list, ISA-88 architecture, state machines, IEC 61131-3 ST/LD/FBD/SFC and vendor dialects (Siemens SCL/TIA, CODESYS, TwinCAT, Logix), validation and test plans. Use for new PLC logic, function blocks, sequences, interlocks or restructuring automation code. Not for panel electrical design (use electrical-engineer)."
---

# PLC Programming

Source: SmailG/plc-programming develop, MIT (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for controls software where a wrong output can move steel, open a valve
or heat a vessel: correctness and explicit assumptions beat speed.
Not for wiring/panel design or safety certification claims.

## 0. Frame the job, do not guess
Confirm: target platform/dialect, scan/task cycle, existing code style,
safety boundary (standard vs safety PLC), and what must never happen.

## 1. Requirements before code
- Control narrative: normal operation, start-up, shutdown, fault, manual.
- I/O list: tag, description, type DI/DO/AI/AO/comm, range, engineering
  units, fail-safe state, wiring sense NO/NC.
- Sequences and interlocks separated: permissives (allow start) vs trips
  (force stop); alarms with priority, latch and reset rules.
- Modes Auto/Manual/Maintenance with bumpless transfer behaviour.
- HMI/SCADA interface tags and communications (fieldbus, OPC UA, Modbus).

## 2. Architecture
- ISA-88 style layering: control modules (one function block per device:
  motor, valve, PID loop), equipment modules, sequences/state machines.
- State machines with explicit states, transitions, timeouts and fault
  states; every state has an exit for abort/fault.
- Single-writer rule: each output written in exactly one place.

## 3. Coding rules that prevent classic faults
- Call every timer, edge detector and counter instance exactly once per
  scan, unconditionally; gate its input, not its call.
- No double coils: one writer per output/tag.
- No blocking loops: no waiting inside WHILE; sequence waits are states.
- Interlocks fail-safe: lost signal reads as unhealthy (NC wiring sense,
  TRUE = healthy) so wire break trips rather than permits.
- Analog scaling with range checks and sensor-fault detection
  (out-of-range, frozen value) before use in control.
- Retentive data chosen deliberately; restart behaviour after power loss
  defined per sequence (resume, restart, or safe stop).

## 4. Dialect discipline
Write in the target dialect: IEC ST/LD/FBD/SFC, Siemens SCL/TIA,
Schneider Machine/Control Expert, CODESYS/TwinCAT, Rockwell Logix.
Minimal diff, same style when extending code; preserve IDs/GUIDs and tag
names in vendor file formats. Distinguish verified fact from inference
about platform behaviour.

## 5. Validation and test plan
- Static checks: uncalled FB instances, double writes, unused tags,
  unreachable states, timers gated by their own output.
- Test plan table: preconditions, stimulus, expected outputs/states,
  covering normal flow, every interlock, every timeout, mode changes,
  sensor faults and power-cycle restart.
- Simulation/forced I/O test before site commissioning; record results.

## Example interlock pattern
Motor run permissive = downstream running AND guard closed AND no trip
latched; trip = overload OR guard opened while running OR E-stop healthy
signal lost. Trip latches, requires deliberate reset after cause clears,
and reset alone never restarts the motor.

## Pitfalls
- Timer instance called conditionally: elapsed time freezes unpredictably.
- Sequence advancing on a level signal that is already true from last cycle.
- Manual mode bypassing interlocks that should remain active.
- Alarm floods from unlatched, undebounced field signals.
