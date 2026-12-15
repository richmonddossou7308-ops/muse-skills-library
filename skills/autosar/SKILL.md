---
name: autosar
description: "AUTOSAR Classic/Adaptive platform selection, layered BSW/RTE architecture, SW-C development, SOME/IP and Classic-Adaptive integration with ISO 26262 traceability. Use for AUTOSAR ECUs, ARXML, RTE/BSW or adaptive applications questions. Not for claiming certification or for non-AUTOSAR bare-metal firmware (use embedded-systems)."
---

# AUTOSAR Classic and Adaptive

Source: PRATIK082/AxiomEmbedded autosar (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for automotive ECU software architecture under AUTOSAR.
AUTOSAR work is safety-relevant: every software component should trace to
an ISO 26262 work product. This skill gives engineering guidance and
audit-ready evidence structure, never a certification claim.
Verify the pinned release (e.g. Classic R24-11 baseline) before citing
version-specific details; releases move.

## Platform choice
- Classic: hard real-time ECUs, signal-based CAN/LIN communication,
  static configuration, ASIL up to D, microcontroller targets.
- Adaptive: high-performance MPUs, service-oriented Ethernet
  (100 Mbit/s-1 Gbit/s), OTA updates, dynamic deployment, POSIX-like OS.
- Mixed: Classic real-time control + Adaptive perception/compute,
  bridged via SOME/IP; define which side owns each safety function.

## Classic layered architecture
Application SW-Cs -> RTE -> Services -> ECU Abstraction -> MCAL -> hardware.
- Application components communicate only through RTE ports; no direct
  MCAL or register access from application layer.
- BSW modules (Com, PduR, CanIf/Can, MemIf/NvM, WdgM, EcuM/BswM, Dem/Dcm
  diagnostics) configured, not hand-edited generated code.
- Runnable timing: periodic/event-triggered, WCET budget, task mapping,
  interrupt categories; measure on target, do not estimate from host.

## Adaptive essentials
- ara::com service interfaces (SOME/IP and DDS bindings), execution
  management, state management, persistency, update and configuration.
- Service discovery, event/field/method semantics, versioning discipline
  between provider and consumer manifests.

## Integration Classic <-> Adaptive
- SOME/IP daemon/gateway pattern: Classic server ECU + Adaptive client
  (or reverse), so communication-method changes do not touch application code.
- Signal-to-service mapping table is a controlled artefact: scaling,
  cycle times, timeout/default values on signal loss.
- Time synchronisation (gPTP) where cross-ECU timestamps matter.

## Configuration and artefacts
- ARXML system/ECU extracts under version control; generated code is a
  build artefact, never the source of truth.
- Diagnostic configuration (DTCs, DIDs, routines) aligned with Dem/Dcm
  and the vehicle diagnostic specification.
- Memory layout, startup, watchdog and safe-state concept documented
  per ASIL decomposition.

## Testing
- RTE-level and ara::com service tests on host (SIL) for logic.
- Timing, bus-load and stack-usage tests on target (HIL where available).
- Fault injection: signal timeout, NvM corruption, watchdog expiry,
  voltage dip: verify safe state entry and recovery.

## Workflow
1. Pin release and platform; list ECUs, ASIL, networks.
2. Define SW-Cs, ports, interfaces and timing before configuration.
3. Configure BSW bottom-up (MCAL -> ECU abstraction -> services -> RTE).
4. Generate, build, measure timing/stack on target.
5. Trace requirements -> design -> code -> test for audit.

## Pitfalls
- Application code bypassing RTE to read CAN frames directly.
- Hand-editing generated RTE/BSW code (lost at next generation).
- SOME/IP service versioning changed on one side only.
- Claiming ASIL capability from architecture diagrams without evidence.
