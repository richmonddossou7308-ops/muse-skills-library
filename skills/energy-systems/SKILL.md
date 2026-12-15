---
name: energy-systems
description: >-
  Analyse energy systems: renewable resource integration, grid/microgrid modelling, batter
  y storage optimisation, energy efficiency and techno-economic analysis. Use when users d
  iscuss solar/wind integration, storage sizing, microgrids, LCOE or power-system design. 
  Not for site resource measurement alone (use renewable-resource-assessment) or electrica
  l wiring/installation.
---

# Energy Systems

## When to use this skill
- Microgrid and hybrid system sizing
- Battery storage optimisation and dispatch
- LCOE and techno-economic comparison
- Energy efficiency and load analysis

## When NOT to use this skill
- Not for resource assessment (renewable-resource-assessment), cleantech ESG, mechanical/electrical installation detail.

## Core principle
Size energy systems on load profiles and resource time series, not nameplate averages: when energy is needed matters as much as how much. Storage, backup and demand flexibility compete on cost per reliable kWh.

## Workflow
### 1. Define scope and load
Building, farm, microgrid or regional scale; hourly/seasonal load profile, critical vs deferrable loads, growth, reliability target. Confirm checkpoint: budget, fuel/grid access, constraints.

### 2. Resource and generation
Solar irradiance (GHI/DNI), wind distribution, hydro seasonality from resource assessment; model generation time series with degradation, soiling and availability.

### 3. Storage and dispatch
Battery energy (kWh) vs power (kW), depth of discharge, round-trip efficiency, cycle life, dispatch strategy (self-consumption, peak shaving, backup reserve).

### 4. Techno-economics
LCOE, net present cost, payback with fuel price, carbon and replacement schedules (batteries/inverters). Sensitivity-test fuel, discount rate and load growth.

### 5. Efficiency first
Reduce load (insulation, efficient motors/lighting, scheduling) before sizing generation/storage; cheapest kWh is the one not needed.

### 6. Resilience and operations
Backup for critical loads, maintenance/spares, monitoring, safety standards, end-of-life battery plan. Report assumptions and uncertainty with every sizing.

## Reference table

| Item | Guidance |
| --- | --- |
| LCOE | Lifetime cost per kWh |
| Capacity factor | Output vs nameplate |
| Round-trip efficiency | Storage losses |
| Critical load | Must-serve demand in outage |

## Output format

```
ENERGY SYSTEMS PLAN
Situation and checkpoint assumptions: <confirmed facts>
Assessment: <findings with numbers where available>
Recommended actions in priority order: <action, timing, cost/effort>
Risks and what to monitor: <indicators and review date>
Next steps: <follow-up skill or measurement>
```

## Field checks before acting
- Confirm the checkpoint assumptions in writing; a plan built on a wrong assumption wastes money.
- Measure the baseline (soil, water, yield, cost or resource) before changing practice.
- Trial the change on a small area or one unit before scaling to the whole farm/system.
- Cost labour, inputs, maintenance and replacement, not only purchase price.
- Check local regulations, permits, tenure and neighbour/downstream effects.
- Define the indicator that proves success and the date it will be reviewed.
- Keep a fallback plan for drought, flood, power or market failure.
- Record what was done, where and when, so results can be compared next season.

## Pitfalls
- Sizing solar/battery on daily averages ignoring night/cloudy spells.
- Ignoring battery replacement in economics.
- Oversizing generation instead of cutting wasteful load.

## Worked example
Example: farm cold store, unreliable grid -> load profile, efficiency fixes, solar + battery sized for critical load through 2 cloudy days, diesel backup retained, LCOE compared with grid+diesel.

Source: beita6969/ScienceClaw via search index (text recovery). Condensed text recovery after clone risk-control block; verify local regulations, prices and climate data before acting.
