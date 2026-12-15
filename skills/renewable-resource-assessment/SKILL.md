---
name: renewable-resource-assessment
description: >-
  Assessing wind, solar and hydro resources: measurement campaigns, long-term correction, 
  energy-yield modelling and bankable uncertainty. Use when evaluating a renewable project
   site, sizing solar/wind/hydro or judging yield estimates. Not for whole energy-system d
  esign (use energy-systems) or market research.
---

# Renewable Resource Assessment

## When to use this skill
- Solar/wind/hydro site resource measurement
- Long-term correction with reanalysis/reference data (MCP)
- Energy-yield modelling P50/P90
- Uncertainty accounting for bankable estimates

## When NOT to use this skill
- Not for energy system optimisation (energy-systems), cleantech/ESG strategy, electrical installation.

## Core principle
A renewable project lives or dies on resource assessment: how much sun, wind or water the site actually gets, over decades, with quantified uncertainty. Short measurements must be corrected to long-term climate before money is committed.

## Workflow
### 1. Confirm the checkpoint
Technology, site, capacity, grid/off-grid, measurement data available, financing needs (bankable vs rough sizing), environmental constraints.

### 2. Measure properly
Solar: pyranometer/reference cell, soiling and shading survey. Wind: met mast/lidar at hub height, turbulence and extremes. Hydro: flow duration from gauging/regional data, head survey, environmental flow.

### 3. Long-term correction
Measure-correlate-predict against reanalysis or long-term stations (ERA5, satellite solar databases, reference masts). Report correlation quality and correction uncertainty.

### 4. Yield modelling
Solar: irradiance to plane-of-array, temperature, soiling, inverter and availability losses. Wind: power curve, wake, availability, electrical losses. Hydro: flow-duration x head x efficiency minus environmental flow.

### 5. P50/P90 and uncertainty
Combine measurement, modelling, interannual variability and loss uncertainties; present P50 (expected) and P90 (conservative, financing) yields, not a single number.

### 6. Climate exposure
Check trend/extremes: heat derating for PV, storm/flood risk, drought for hydro, and design margins over project life.

## Reference table

| Item | Guidance |
| --- | --- |
| P50 | Median expected yield |
| P90 | Yield exceeded with 90% probability |
| MCP | Measure-correlate-predict long-term correction |
| Capacity factor | Actual vs nameplate output |

## Output format

```
RENEWABLE RESOURCE ASSESSMENT PLAN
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
- Sizing on one sunny/windy season with no long-term correction.
- Ignoring soiling, shading, wake or environmental-flow losses.
- Presenting yield without uncertainty to financiers.

## Worked example
Example: 100 kW solar for a farm -> satellite irradiance + shading survey, soiling/temperature losses, P50/P90 yield range, storage sized on cloudy-spell statistics.

Source: aicodedecode/awesome-muse-skills via skills.sh (text recovery). Condensed text recovery after clone risk-control block; verify local regulations, prices and climate data before acting.
