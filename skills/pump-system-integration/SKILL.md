---
name: pump-system-integration
description: "Design complete pump systems: duty point, system curve, pump selection near best efficiency point, piping sizing, parallel/series configurations, controls and cavitation (NPSH) checks. Use when sizing a pump, checking parallel pumps, suction/discharge piping or variable-speed control. Not for pump internal hydraulic design or seal/bearing detailed engineering."
---

# Pump System Integration

Source: mb0ma/claude-engineering-skills pump-system-integration (text recovery). Text-only recovery (clone blocked by risk control); condensed faithfully, no scripts copied.

## When to use / When NOT to use
Use for system-level pump engineering: the pump is chosen by the system
curve it must work against, not by nameplate flow alone.
Not for impeller design, rotordynamics or mechanical seal selection.

## 1. Requirements
- Duty flow range (normal, minimum, maximum), fluid, temperature, density,
  viscosity, vapour pressure, solids/corrosion, operating hours.
- Static head (level difference + pressure difference) separated from
  friction head: they behave differently with flow and speed.

## 2. System curve
- H_system(Q) = H_static + K*Q^2, K from pipe friction (Darcy-Weisbach,
  Colebrook friction factor) plus minor losses (valves, bends, strainers).
- Plot/tabulate at several flows; the duty point is the intersection with
  the pump H-Q curve at the operating speed.
- Fouling/ageing raises K: check duty point at end-of-run condition too.

## 3. Pump selection
- Normal flow 80-110% of best-efficiency-point (BEP) flow; avoid sustained
  operation below 70% or above 120% of BEP (recirculation, vibration,
  seal and bearing life).
- Efficiency at duty point, absorbed power P = rho*g*Q*H/eta, motor sizing
  with margin to end-of-curve power if runout is possible.
- Specific speed and pump type (end-suction, multistage, axial) matched to
  head/flow regime.

## 4. Piping
- Suction velocity typically 0.6-1.5 m/s, discharge 1.5-3.0 m/s as starting
  ranges; size D = sqrt(4Q/(pi*v)), then pick standard DN/NPS and recompute.
- Suction line: short, few fittings, no air pockets, reducer flat-on-top
  at pump inlet, strainer pressure drop included when dirty.
- Discharge: check valve, isolation, pressure gauge, minimum-flow bypass
  where the process can dead-head the pump.

## 5. NPSH and cavitation
- NPSHa = (p_suction_surface - p_vapour)/(rho*g) + static suction head
  - suction line losses. NPSHr from the pump curve at duty flow.
- Require NPSHa > NPSHr + margin (commonly 0.5-1 m or per HI guidance);
  hot liquids and high altitude eat margin fast.
- Cavitation symptoms: noise like gravel, head breakdown, impeller pitting.

## 6. Parallel and series
- Parallel: flows add at same head; good for variable demand, but each
  pump moves left on its curve: check minimum flow and check-valve behaviour.
- Series: heads add at same flow; for high static head systems.
- Dissimilar pumps in parallel can drive the weaker pump to shutoff:
  verify combined curve construction point by point.

## 7. Controls and variable speed
- Affinity laws: Q proportional N, H proportional N^2, P proportional N^3,
  valid along homologous points; static head breaks the cube-law saving.
- VFD control on pressure/flow with minimum speed set by static head and
  pump minimum flow; protect against dry running and dead-head heating.

## Example
Q=40 m3/h, static head 18 m, friction 12 m at duty: H=30 m.
Hydraulic power = 1000*9.81*(40/3600)*30 = 3.27 kW; at eta=0.68 shaft
power 4.8 kW, select 5.5 kW motor. If BEP flow is 45 m3/h, duty is 89%
of BEP: acceptable. NPSHa check still required before purchase.

## Pitfalls
- Selecting on maximum flow/head corner instead of normal duty point.
- Ignoring viscosity correction for oils (head/efficiency derate).
- Suction losses computed clean while the strainer fouls in service.
- Parallel pumps assumed to double flow in a friction-dominated system.
