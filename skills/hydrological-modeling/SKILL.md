---
name: hydrological-modeling
description: >-
  Catchment hydrology modelling: water balance, rainfall-runoff models, calibration/valida
  tion and flood estimation. Use when building a rainfall-runoff model, forecasting floods
  , assessing water availability under climate/land-use change or calibrating without over
  fitting. Not for farm irrigation scheduling (use s4ag-water).
---

# Hydrological Modeling

## When to use this skill
- Rainfall-runoff modelling for gauged/ungauged catchments
- Flood frequency and design hydrographs
- Water availability under climate/land-use change
- Calibration and validation discipline

## When NOT to use this skill
- Not for farm water decisions (s4ag-water), earthworks design (s4ag-earthworks), climate downscaling (climate-model-downscaling).

## Core principle
Hydrological models turn rainfall into river flow through a water balance: precipitation = evapotranspiration + runoff + storage change. Model complexity must match data; a calibrated simple model beats an uncalibrated complex one.

## Workflow
### 1. Define purpose and scale
Flood design, water supply, climate impact or forecasting each need different time steps, extremes handling and accuracy. Confirm checkpoint: catchment, data availability, decision threshold.

### 2. Assemble data
Rainfall (gauges/radar/satellite), streamflow, evapotranspiration, soil/land-use, topography. Check data quality, gaps and rating-curve reliability before modelling.

### 3. Choose complexity
Lumped conceptual models for data-scarce catchments; distributed/physically based only where spatial data justify parameters. Ungauged basins: regionalisation with explicit uncertainty.

### 4. Calibrate with discipline
Calibrate on one period, validate on another (split-sample, differential split-sample for climate). Use multiple objectives: overall flow, peaks, low flows, water balance closure.

### 5. Flood estimation
Combine modelled design storms with flood-frequency analysis of observed peaks; report return periods with confidence intervals, and climate uplift where guidance requires it.

### 6. Uncertainty and limits
Parameter, input and structural uncertainty all propagate. State what the model cannot do, especially extrapolation beyond observed extremes.

## Reference table

| Item | Guidance |
| --- | --- |
| Water balance | P = ET + Q + storage change |
| Calibration | Fit parameters to observed flow |
| Validation | Independent period test |
| Design flood | Return period + uncertainty |

## Output format

```
HYDROLOGICAL MODELING PLAN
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
- Calibrating and validating on the same wet period.
- Adding parameters faster than data can constrain them.
- Reporting a design flood as a single exact number.

## Worked example
Example: ungauged catchment water supply -> lumped model regionalised from neighbours, split-sample validation, yield reported as range across climate scenarios.

Source: aicodedecode/awesome-muse-skills via skills.sh (text recovery). Condensed text recovery after clone risk-control block; verify local regulations, prices and climate data before acting.
