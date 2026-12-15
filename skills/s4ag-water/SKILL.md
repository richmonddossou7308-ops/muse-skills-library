---
name: s4ag-water
description: >-
  Farm water decisions: irrigation system selection, scheduling, drought resilience, drain
  age, water harvesting and water quality. Use when the user asks about irrigation, wateri
  ng schedules, drought, drainage, catchment, ponds or water quality on a farm. Not for ca
  tchment flood modelling (use hydrological-modeling) or swale/pond earthworks design (use
   s4ag-earthworks).
---

# S4ag Water

## When to use this skill
- Choosing drip, sprinkler, furrow or rainfed strategies
- Scheduling when and how much to irrigate
- Drought-proofing crops, pasture and livestock water
- Drainage problems, waterlogging, harvesting runoff

## When NOT to use this skill
- Not for river/flood modelling (hydrological-modeling), earthworks construction (s4ag-earthworks), soil fertility (s4ag-soil).

## Core principle
Slow, spread and sink water before buying hardware: soil organic matter and ground cover are the cheapest reservoir. Every 1% OM holds roughly 150,000+ litres extra water per hectare in the root zone (order of magnitude; verify locally).

## Workflow
### 1. Audit sources and demand
List sources (rain, borehole, river, municipal, storage), seasonal reliability, quality (EC/salinity, pH, pathogens), peak crop demand and legal/permit constraints. Confirm the checkpoint: area, crop stage, soil texture, budget, energy for pumping.

### 2. Estimate crop need
Use reference evapotranspiration (ETo) x crop coefficient (Kc) minus effective rain. Sandy soils: small frequent doses; clay: larger, less frequent. Irrigate to refill the root zone, not to a calendar.

### 3. Choose the system
Drip: highest efficiency, best for rows/perennials, needs filtration and flushing. Sprinkler: flexible, wind/evaporation losses. Furrow: cheap, low uniformity, erosion risk. Match to water quality, slope, labour and spare-parts availability, not catalogue efficiency alone.

### 4. Schedule and monitor
Combine soil-moisture checks (feel test, tensiometer or probe at root depth), plant signals and weather forecast. Deep infrequent watering trains roots; avoid wetting foliage late in the day (disease). Track applied mm per block.

### 5. Drought resilience
Mulch, cover crops, OM building, drought-adapted varieties, staggered planting, destocking triggers for livestock, and storage sized for the longest expected dry spell plus a safety margin.

### 6. Drainage and quality
Waterlogging kills roots faster than drought: identify perched water, compaction pans and outlet levels before digging. Test salinity before irrigating long-term; leaching fraction and drainage must accompany saline water.

## Reference table

| Item | Guidance |
| --- | --- |
| Drip | 90%+ efficiency, filtration critical |
| Sprinkler | 70-85%, wind-sensitive |
| Furrow | 50-65%, erosion/uniformity risk |
| Rainfed + mulch/OM | No hardware, depends on storage in soil |

## Output format

```
S4AG WATER PLAN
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
- Sizing pumps/storage on average rainfall instead of dry-spell statistics.
- Ignoring salinity: irrigation without drainage salinises soil.
- Irrigating shallow and daily, training roots to the surface.

## Worked example
Example: 0.5 ha tomatoes, sandy soil, borehole -> drip lines, mulch, irrigate early morning to refill 30 cm root zone, check moisture by hand at 15 cm, log mm applied, keep 3-day storage buffer.

Source: human-avatar/skills-for-agriculture (SkillMD/AgentArea, text recovery). Condensed text recovery after clone risk-control block; verify local regulations, prices and climate data before acting.
