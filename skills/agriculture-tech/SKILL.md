---
name: agriculture-tech
description: >-
  Plan and assess technology-enabled agriculture: precision farming, crop monitoring, irri
  gation tech, sensing, farm software and traceability. Use when work involves digital agr
  iculture, sensor data, remote sensing, agronomic decision workflows or deploying technol
  ogy in farm operations. Not for pure agronomy without technology, or precision-ag code e
  xamples alone (use farming-expert).
---

# Agriculture Tech

## When to use this skill
- Selecting sensors, platforms and farm software
- Irrigation/water-management technology decisions
- Remote-sensing and geospatial farm insights
- Traceability and supply-chain digitisation

## When NOT to use this skill
- Not for pure agronomy (s4ag-soil/s4ag-water), farming code patterns (farming-expert), satellite image analysis (remote-sensing-analysis).

## Core principle
Technology must solve a farm problem at a cost the margin can carry: start from the decision (irrigate? spray? harvest? sell?), then choose the cheapest sensing/software that improves that decision reliably in local conditions (power, connectivity, spares, skills).

## Workflow
### 1. Define the decision and baseline
What decision improves, current cost/loss, area, crops, connectivity/power, operator skill, budget. Confirm checkpoint before vendor talk.

### 2. Sensing options
Soil moisture, weather stations, satellite/drone imagery, livestock tags, flow meters. Judge accuracy, calibration needs, battery/solar, data costs and local support, not brochure specs.

### 3. Data pipeline
How data moves (LoRa, GSM, manual), where it is stored, who owns it, offline behaviour, export formats and lock-in. Dashboards nobody opens have zero value; alerts tied to actions do.

### 4. Pilot before scale
Pilot on one block/herd for a season with success metrics (water saved, yield, labour, losses). Compare against a control or baseline.

### 5. Rollout and training
Spares, maintenance, calibration schedule, operator training in local language, fallback manual process when tech fails.

### 6. Traceability where it pays
Batch/lot records, input logs and chain-of-custody only where buyers/regulations reward it; keep farmer data entry minimal.

## Reference table

| Item | Guidance |
| --- | --- |
| Soil sensors | Irrigation timing, calibration needed |
| Satellite imagery | Field variability, cloud limits |
| Weather station | Spray/irrigation/disease timing |
| Livestock tags | Health/location, infrastructure cost |

## Output format

```
AGRICULTURE TECH PLAN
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
- Buying dashboards before defining the decision they change.
- Ignoring connectivity, power and spare-parts reality.
- Vendor lock-in with no data export.

## Worked example
Example: vegetable farm water costs rising -> pilot soil-moisture probes + drip scheduling on one block, measure water/yield vs control, scale only if payback under two seasons.

Source: heymoezy/porter via skills.sh (text recovery). Condensed text recovery after clone risk-control block; verify local regulations, prices and climate data before acting.
