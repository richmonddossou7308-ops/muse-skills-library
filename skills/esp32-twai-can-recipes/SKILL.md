---
name: esp32-twai-can-recipes
description: "Build fault-tolerant CAN 2.0B/TWAI drivers on ESP32/ESP32-S3 with ESP-IDF: timing/filter config, static TX descriptor pools, core-pinned RX tasks, thread-safe async transmit and bus-off recovery. Use for ESP32 CAN/TWAI firmware, bus-off lockups or high-rate automotive bus logging. Not for CAN FD (ESP32 TWAI is classic CAN) or vehicle network design."
---

# ESP32 TWAI CAN Driver Recipes

Source: martinroger/MiniGauge56 esp32-twai-can-recipes (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for production-grade ESP32/ESP32-S3 TWAI (CAN 2.0B) firmware.
Not CAN FD: the on-chip TWAI controller is classic CAN up to 1 Mbit/s;
for FD use an external controller. Bench/own-vehicle use; do not transmit
on safety buses of vehicles you do not own.

## Failure modes this design avoids
- Dynamic frame allocation per packet: heap fragmentation and latency
  spikes at automotive rates (up to 100 Hz per ID, thousands fps total).
- Bus-off lockup: transmitting into an unacknowledged bus (bench without
  termination, ECU asleep) drives the controller to TWAI_STATE_BUS_OFF;
  naive code never recovers without reboot.
- RX queue overruns when logging/printing blocks the receive path.

## Architecture
- TWAI controller -> ISR/driver queue -> core-pinned RX worker task ->
  lock-free/static ring -> application/logging task.
- TX: zero-copy static descriptor pool; producers claim a descriptor,
  fill it, enqueue pointer; completion returns it to the pool.
- A supervisor task monitors controller state and performs bounded
  bus-off recovery (stop, recover, restart) with backoff, not a spin loop.

## Configuration stage
- Timing for the bus rate (typically 500 or 250 kbit/s automotive):
  use ESP-IDF timing config macros for the exact rate; verify sample
  point (about 75-87.5%) matches other nodes.
- Acceptance filters: pass-all for logging, masked filters for a node
  that only needs specific IDs (reduces RX load and wakeups).
- Mode: normal for a real node; listen-only for sniffing (no ACK, no
  error frames: a lone transmitter then errors, which is expected).
- GPIO TX/RX through a real CAN transceiver (e.g. SN65HVD230/TJA1051)
  with correct 3.3 V logic and termination: 120 ohm at each bus end,
  about 60 ohm measured across CANH-CANL powered off.

## RX path rules
- RX task pinned to a core, highest application priority, does minimal
  work: timestamp, copy to ring, notify. No printing, no SD writes inline.
- Size queues for worst-case burst; count and report dropped frames
  instead of silently losing them.
- Timestamp at reception for logging/diagnostics correlation.

## TX path rules
- Thread-safe enqueue from any task; single TX owner task talks to driver.
- Respect bus load: periodic frames with jitter control; do not flood
  with retries when the bus is off or unacknowledged.
- Error counters (TEC/REC) monitored; rising TEC is an early warning
  before bus-off.

## Bus-off recovery daemon
1. Poll/alert on state change to BUS_OFF or ERROR_PASSIVE.
2. Stop TX attempts, wait a bounded recovery interval (bus must see
   128 occurrences of 11 recessive bits), initiate recovery, restart.
3. Exponential backoff if it recurs; log each event with counters.
4. Application is notified: data during bus-off is stale, mark it so.

## Alternatives decision
- On-chip TWAI: up to 1 Mbit/s, lowest latency, use by default.
- External MCP2515 over SPI: only when pins/controller unavailable;
  SPI overhead caps reliable throughput well below bus rate.
- Legacy driver/can.h vs modern driver/twai.h: prefer modern API in new code.

## Bench verification
- Two nodes or CAN analyser, terminated bus, known frame at 500 kbit/s:
  verify ACK, error counters stay zero, RX timestamps monotonic.
- Disconnect the partner: node must enter bus-off and recover cleanly
  on reconnection without reboot. This test is mandatory.
- Load test at target frame rate for 10+ minutes: zero unexplained drops.

## Pitfalls
- Missing/wrong termination causing reflections and error frames.
- Listen-only node expected to ACK (it never does).
- Printing every frame from the RX task at high bus load.
- 5 V transceiver logic into 3.3 V ESP32 pins without level care.
