---
name: control-systems-engineer
description: "Design and verify feedback control: plant modelling, stability margins, PID and state-space/LQG design, observers/Kalman filtering, digital implementation, anti-windup and safety interlocks for industrial, robotics and mechatronic systems. Use for controller design/tuning, stability analysis or estimator design. Not for PLC sequence logic (use plc-programming) or power-electronics converter design."
---

# Control Systems Engineer

Source: raktim-mondol control-systems-engineer via SkillsDirectory (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use when closed-loop dynamics must be shaped and proven: rise time,
overshoot, settling, disturbance rejection, noise sensitivity as measurable
requirements, then bandwidth and margins derived from them.
Not for open-loop sequencing or on/off interlock logic alone.

## Frame the problem
- Classify: regulation (reject disturbances) vs servomechanism (track
  references) vs estimation; identify dominant dynamics (first-order lag,
  underdamped second-order, integrator, delay, resonance, saturation,
  backlash, Coulomb friction).
- Every sensor/actuator limits performance: delay, quantisation,
  saturation, noise; these cause windup and limit cycles if ignored.

## Modelling
- First-principles model (Newton/Euler, thermal, hydraulic, electrical)
  plus identified parameters from step/chirp/PRBS tests; state operating
  point and linearisation validity.
- Transfer function or state-space with units and sign conventions checked
  by a step-response sanity test against the real plant or simulation.

## Stability and margins
- Routh-Hurwitz, Nyquist, Bode gain/phase margins certify stability;
  margins quantify robustness to gain/phase uncertainty. Insufficient
  phase margin means fragile tuning in production.
- Delay is phase loss: every millisecond at crossover frequency costs
  margin; budget sensor, computation and actuator delay explicitly.
- MIMO coupling checked (RGA) before decentralised PID loops fight.

## Controller design
- PID from model-based rules or loop shaping, derivative on measurement
  with filtering, setpoint weighting to avoid kick.
- State feedback with pole placement/LQR where states are measurable or
  estimated; integral action for steady-state error with anti-windup.
- Cascade structure: inner loop (current/velocity) faster than outer
  (position/temperature) by a clear bandwidth separation.
- Feedforward for known disturbances/references plus feedback for error.

## Estimation
- Luenberger/Kalman observers fuse noisy measurements with the model;
  separation principle for LQG under stated assumptions.
- Covariances from measured noise; estimator bandwidth vs noise
  amplification traded explicitly; innovation monitoring for faults.

## Digital implementation
- Sample rate at least 10-20x closed-loop bandwidth; discretise with
  Tustin or zero-order-hold equivalent; verify discrete Nyquist/margins.
- Anti-aliasing filter before ADC; computational delay in the loop model.
- Fixed-point/quantisation effects checked where relevant.

## Safety and modes
- Interlocks, saturation handling, bumpless manual/auto transfer,
  anti-windup on every integrator, fault detection linked to FMEA.
- Gain scheduling where plant dynamics vary with operating point,
  with bumpless interpolation between controllers.

## Verification
Simulate nonlinear plant with saturations and delay; test step, ramp,
disturbance and noise cases; then hardware at reduced authority.
Report margins, step metrics and robustness cases, not only a nice plot.

## Pitfalls
- Tuning PID by trial on an integrating/delayed plant until oscillation.
- Derivative on setpoint causing output kicks.
- Ignoring actuator saturation: integrator winds up, overshoot explodes.
- Sample rate chosen by habit, aliasing sensor noise into the loop.
