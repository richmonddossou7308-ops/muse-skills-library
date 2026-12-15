---
name: farming-expert
description: >-
  Precision agriculture and farm management systems: GPS guidance, variable-rate applicati
  on, soil mapping, drone/satellite crop monitoring, IoT sensors and yield estimation. Use
   when planning crop rotation with sensor data, precision-ag systems or farm analytics co
  de. Not for low-input agroecology design (use s4ag-regenerative) or tech procurement str
  ategy (use agriculture-tech).
---

# Farming Expert

## When to use this skill
- Precision-ag system design and data flows
- Crop health scoring from NDVI/sensor feeds
- Variable-rate and rotation planning
- Yield estimation models and thresholds

## When NOT to use this skill
- Not for agroecology (s4ag-regenerative), tech selection (agriculture-tech), satellite processing detail (remote-sensing-analysis).

## Core principle
Precision agriculture manages variability instead of averaging it away: map soil, crop and moisture variation, then vary inputs by zone. Sensor thresholds trigger investigation, not automatic conclusions.

## Workflow
### 1. Confirm the checkpoint
Farm size, crops, machinery, existing data (soil maps, yield history, imagery), connectivity, budget and the decision to improve.

### 2. Map variability
Soil sampling (grid/zone), elevation, historical yield, satellite NDVI/EVI time series. Ground-truth imagery anomalies before acting: NDVI below ~0.6 in active growth flags stress, cause unknown.

### 3. Sensor layer
Soil moisture/temperature/pH/EC, weather, machinery telemetry. Flag anomalies with sensible bounds (e.g. moisture, pH 5.5-7.5 for many crops) and calibration checks.

### 4. Variable-rate prescriptions
Zone-based seed/fertiliser/lime rates from soil and yield potential, with economic optimum not maximum yield. Keep untreated check strips to verify response.

### 5. Rotation planning
Multi-year rotation balancing nutrient demand, pest/disease breaks, cover crops and market contracts; score each crop sequence for soil, risk and margin.

### 6. Yield estimation
Combine crop models, imagery and weather; report ranges with assumptions, update through season, validate against harvested yield maps.

## Reference table

| Item | Guidance |
| --- | --- |
| NDVI | Crop vigour, ground-truth anomalies |
| VRT | Variable-rate input application |
| Zone sampling | Soil tests by management zone |
| Yield map | Harvest variability record |

## Output format

```
FARMING EXPERT PLAN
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
- Acting on satellite colours without field checking.
- Variable-rate maps with no check strips to prove value.
- Sensor data with no calibration or drift checks.

## Worked example
Example: 50 ha maize, patchy NDVI -> zone soil tests find low P in one zone, variable-rate P prescription, check strip left, yield map validates response at harvest.

Source: personamanagmentlayer/pcl via skills.sh (text recovery). Condensed text recovery after clone risk-control block; verify local regulations, prices and climate data before acting.
