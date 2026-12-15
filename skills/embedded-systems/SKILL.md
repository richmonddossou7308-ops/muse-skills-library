---
name: embedded-systems
description: "Develop microcontroller firmware and RTOS applications: STM32, ESP32, FreeRTOS, bare-metal drivers, interrupts/DMA, peripheral configuration, power optimisation and timing debug. Use for firmware implementation, ISR design, RTOS task structure or low-power work. Not for board/PCB design (use pcb-kicad) or choosing an IoT platform (use embedded-iot-mentor)."
---

# Embedded Systems Firmware

Source: Jeffallan/claude-skills embedded-systems v1.1.0, MIT (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use to implement firmware under real constraints: memory, timing, power.
Not for schematic/PCB work or high-level product planning.

## Core workflow
1. Analyse constraints: MCU specs, flash/RAM, timing deadlines, power budget,
   peripheral list, safety/watchdog requirements.
2. Design architecture: task structure, interrupt priorities, peripheral
   ownership, memory layout, communication between contexts.
3. Implement drivers: HAL or register-level, with datasheet-verified
   bit-fields; never copy register values from memory of another MCU.
4. Validate: compile -Wall -Werror clean, static analysis, unit tests on
   host for logic, timing measurement on target.
5. Optimise: code size, RAM, sleep current; document resource usage.

## Interrupt rules
- ISRs short: capture data/flag, defer work to task or main loop.
- Variables shared ISR/task: volatile plus atomicity care (disable IRQ or
  use lock-free ring for multi-byte data on 8/16-bit cores).
- No blocking, no printf, no malloc inside ISRs.
- Priority design: highest for hard deadlines (control loop, comms FIFO),
  document preemption relationships; watch priority inversion with mutexes
  (use priority inheritance in RTOS).

## RTOS patterns (FreeRTOS class)
- One responsibility per task; queues for data, semaphores for signalling,
  mutexes for shared buses (I2C/SPI) with timeouts, never infinite waits
  in paths that must recover.
- Stack sizing from measured high-water mark plus margin, not defaults.
- Tick rate vs power: tickless idle for battery devices.
- Watchdog: fed from a health-check task that verifies other tasks check
  in, not from a timer ISR that runs even when the system is wedged.

## Peripherals and DMA
- DMA for ADC sampling, UART/SPI bulk transfer, audio: CPU sets up,
  hardware moves data, completion interrupt processes blocks.
- Double buffering / circular DMA for continuous streams; cache coherency
  care on Cortex-M7 class parts (invalidate/clean or non-cacheable RAM).
- Clock tree documented: peripheral clocks derived, baud-rate error computed.

## Power optimisation
- Sleep modes ladder: run/idle/sleep/deep-sleep with wake sources and
  wake latency; measure current in each state with a real meter.
- Duty-cycle radios and sensors; energy per cycle = sum(I_state * t_state).
- Brown-out detector and supply supervision configured, not left default.
- Battery life estimate from measured average current, stated assumptions.

## Reliability
- Watchdog, stack canaries/overflow hooks, hard-fault handler capturing
  fault registers, assert policy for release builds.
- Persistent data: wear-levelled storage, CRC + versioning, power-loss
  atomic update (dual slot) for parameters and firmware (bootloader).
- Brown-out and reset-cause logging to diagnose field returns.

## Debugging timing
- GPIO toggle + oscilloscope/logic analyser around suspect sections;
  cycle counter (DWT) for profiling without instrumentation overhead.
- Jitter sources: interrupt masking duration, flash wait states, DMA
  bus contention, RTOS tick alignment.

## Example skeleton logic
Sensor task: wait notification from DMA-complete ISR, process block,
publish via queue with zero timeout (drop + count if consumer stalled),
check in to health monitor, block. ISR only clears flag and notifies.

## Pitfalls
- Floating point in ISR or on FPU-less cores without awareness of cost.
- Busy-wait delays burning power and blocking higher work.
- Shared I2C bus without mutex between tasks.
- Optimising code size before measuring where flash/RAM actually goes.
