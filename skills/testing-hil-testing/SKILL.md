---
name: testing-hil-testing
description: "Hardware-in-the-loop testing for automotive ECUs: real-time plant models, I/O interfaces (analog, digital, PWM, CAN/Ethernet), fault injection, dSPACE/NI VeriStand/ETAS class platforms and test coverage. Use for HIL bench design, ECU validation strategy or real-time simulation requirements. Not for vehicle road testing or AUTOSAR software architecture."
---

# Automotive HIL Testing

Source: insyncim64/automotive-copilot-agents testing-hil-testing (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use to validate ECU behaviour against a simulated vehicle/environment
before and alongside vehicle testing, including fault cases unsafe or
impractical on the road. HIL evidence complements, not replaces, vehicle
and EMC/environmental validation.

## Bench architecture
- Real-time simulator running plant models (powertrain, chassis, ADAS
  environment, battery/thermal) at fixed step, typically 10-1000 us
  depending on dynamics; I/O latency budget stated (microseconds class).
- ECU under test with production harness or breakout; power supply with
  programmable voltage profiles (cranking dips, load dump simulation
  within bench limits).
- Interfaces: analog in/out (12-16 bit), digital, PWM capture/generation,
  CAN/CAN FD, LIN, FlexRay, Automotive Ethernet, diagnostics (UDS/DoIP).
- Fault injection units: open/short to battery/ground, resistive faults,
  signal interruption on sensor and actuator lines.

## Platform selection
- dSPACE SCALEXIO class: modular I/O, automotive focus.
- NI VeriStand/PXI class: flexible I/O and model integration.
- ETAS LABCAR class: ECU testing integration.
Choose by I/O count/types, model toolchain (Simulink/FMI), bus interfaces
and lab support, not brand habit. Verify current product details.

## Test design
- Requirements-based tests traced to ECU requirements; coverage target
  stated (requirements and, where applicable, structural coverage).
- Normal operation, boundary values, diagnostic trouble code setting/
  healing, degraded modes, network management sleep/wake.
- Fault injection matrix: each relevant sensor/actuator fault, expected
  DTC, fallback behaviour and driver warning.
- Timing tests: task overruns, bus load up to specified maximum,
  message timeout handling.

## Models and fidelity
- Plant model fidelity matched to test purpose: signal-level for
  diagnostics, physics-based for control validation.
- Model validation against vehicle/bench data documented; known model
  limits listed so HIL passes are not over-claimed.
- Restbus simulation: other ECUs simulated with correct cycle times,
  checksums/counters (E2E protection) or the ECU under test faults.

## Automation and reporting
- Automated test execution with pass/fail criteria in code, versioned
  test cases, logged signals time-aligned for failure analysis.
- Regression suite on every software release; flaky tests quarantined
  and fixed, not re-run until green.
- Report: software version, bench configuration, model version,
  coverage, failures with logs and defect links.

## Standards context
ISO 26262 for functional safety verification planning, ISO 11898 for
CAN physical layer, UDS ISO 14229 for diagnostics. Cite the applicable
standard edition for the programme; do not invent clause requirements.

## Pitfalls
- Restbus missing alive counters/checksums causing false ECU faults.
- Real-time step too slow for the plant dynamics: unstable model blamed
  on ECU software.
- Grounding/level mismatches between simulator I/O and ECU damaging inputs.
- Manual tests with no traceability presented as validation evidence.
