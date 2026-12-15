---
name: climate-model-downscaling
description: >-
  Translating coarse global climate projections to local scales: dynamical vs statistical 
  downscaling, bias correction and added value. Use when producing local climate projectio
  ns for adaptation, hydrology or agriculture, or judging whether a downscaled product is 
  trustworthy. Not for farm adaptation actions (use s4ag-climate-adaptation) or weather fo
  recasting.
---

# Climate Model Downscaling

## When to use this skill
- Choosing dynamical (RCM) vs statistical downscaling
- Bias-correcting model output before impact models
- Evaluating added value and uncertainty cascade
- Explaining projection uncertainty to stakeholders

## When NOT to use this skill
- Not for farm adaptation planning (s4ag-climate-adaptation), hydrological modelling (hydrological-modeling), short-term weather forecasts.

## Core principle
Global models at ~100 km cannot resolve a watershed, city or farm. Downscaling adds local detail but also adds assumptions: always show the uncertainty cascade from emissions scenario to GCM to downscaling to impact model.

## Workflow
### 1. Define the decision
Variable, place, horizon, threshold that matters (e.g. days above 35C, dry-spell length, flood rainfall). Downscale the variable the decision needs, not generic temperature/rainfall means.

### 2. Choose the family
Dynamical: regional climate models, physically consistent, expensive, limited ensembles. Statistical: empirical relationships from observations, cheap, assumes stationarity. Hybrid/quantile methods sit between.

### 3. Bias correction
Correct systematic model bias against observations (quantile mapping, delta change) while preserving climate-change signal; beware distorting extremes and breaking physical consistency between variables.

### 4. Judge added value
Does downscaling beat the raw GCM for this place/variable/season in hindcast validation? If not, say so and use the simpler product with honest uncertainty.

### 5. Ensemble, not single run
Use multiple GCMs/scenarios, report ranges and agreement, never a single deterministic future. Weight or screen models only with documented criteria.

### 6. Communicate
Present scenarios as plausible futures for stress-testing decisions, with time horizons and confidence language matched to evidence.

## Reference table

| Item | Guidance |
| --- | --- |
| Dynamical RCM | Physics, cost, limited ensemble |
| Statistical | Cheap, stationarity assumption |
| Bias correction | Fix means, watch extremes |
| Ensemble range | Uncertainty, not error bars on truth |

## Output format

```
CLIMATE MODEL DOWNSCALING PLAN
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
- Presenting one downscaled run as a prediction.
- Bias-correcting away the climate signal.
- Downscaling means when the decision needs extremes.

## Worked example
Example: irrigation planning 2040s -> ensemble of downscaled dry-spell and heat-day projections, bias-corrected to local stations, stress-test storage against the dry end of the range.

Source: aicodedecode/awesome-muse-skills via skills.sh (text recovery). Condensed text recovery after clone risk-control block; verify local regulations, prices and climate data before acting.
