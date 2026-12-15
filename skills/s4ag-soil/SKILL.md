---
name: s4ag-soil
description: >-
  Soil health decisions: interpret soil tests, plan amendments, choose cover crops, diagno
  se compaction and build fertility through soil biology. Use when the user mentions soil 
  tests, fertility, amendments, cover crops, compaction, soil biology or asks 'how do I im
  prove my soil'. Not for compost recipes (use s4ag-composting) or whole-farm transition (
  use s4ag-regenerative).
---

# S4ag Soil

## When to use this skill
- Interpreting a laboratory soil test (pH, OM, NPK, CEC, micronutrients)
- Deciding amendments, rates and timing on a budget
- Choosing cover crops for nitrogen, compaction, weeds or organic matter
- Diagnosing compaction, poor drainage or shallow roots

## When NOT to use this skill
- Not for compost production recipes (s4ag-composting), irrigation scheduling (s4ag-water), carbon credit sales (s4ag-carbon).

## Core principle
Feed the soil food web, not only the crop: mineral chemistry shows what is present, biology determines whether plants can cycle it. Before any input ask whether it feeds or harms bacteria, fungi, protozoa, nematodes and earthworms.

## Workflow
### 1. Confirm the checkpoint
Record soil type, climate/rainfall, crops (annual vs perennial), test method (Mehlich-3, Olsen, Morgan), budget, organic or conventional, and history of soluble synthetics. Thresholds shift by method, so never interpret numbers without it.

### 2. Read pH first
pH controls availability of everything else. Below 6.0 expect lockout and consider lime; 6.0-7.0 suits most crops; above 7.5 micronutrient availability falls and sulphur/acidifying organic matter may help.

### 3. Read organic matter
Below 2% OM: building OM is the priority (biology, water retention, nutrient cycling). 2-5%: maintain and build. Above 5%: focus on mineral balance. Nitrogen is too mobile to read from one test; use OM trend and crop response.

### 4. Balance minerals
Targets: calcium 60-75% of CEC, magnesium 10-15%, potassium 2-5%. Phosphorus below ~20 ppm (Mehlich-3) needs attention, above ~80 ppm more is wasted; potassium below ~120 ppm is deficient; watch K:Mg around 2:1 to 4:1. Fix pH and OM before chasing micronutrients.

### 5. Plan amendments
Fix pH before nutrients. Choose form by speed: soluble = this season, higher cost, bypasses food web; rock minerals/compost = 2-5 years, builds system; biological inputs restore food web. After years of synthetics, keep a transition crutch 1-3 seasons rather than removing inputs abruptly. Start rates conservatively and retest in 12 months.

### 6. Cover crops and compaction
Match species to goal (table below), plan termination before sowing (roller-crimper at flowering, mowing, incorporation, winter-kill). For compaction: penetrometer depth (15-25 cm tillage pan, 25-45 cm subsoil, deeper = biological only) plus a 30 cm spade test for structure, roots and anaerobic mottling.

## Reference table

| Item | Guidance |
| --- | --- |
| Fix nitrogen | Clover, vetch, field peas, fava beans |
| Break compaction | Daikon/tillage radish, chicory, deep ryegrass |
| Build OM fast | Winter rye, oats, sorghum-sudan, buckwheat |
| Suppress weeds | Winter rye (allelopathic), buckwheat, dense oats |
| Feed biology | Diverse mixes of 5+ species over monocultures |

## Output format

```
S4AG SOIL PLAN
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
- Recommending rock phosphate for an urgent in-season deficiency, or soluble fertiliser to a certified-organic grower.
- Over-applying minerals: harder to fix than under-applying.
- Treating a chemistry test as a biology assessment; add an Ingham-style biological test when biology is the question.

## Worked example
Example: pH 5.4, OM 1.6%, P 12 ppm on annual vegetables -> lime first, compost + diverse cover crop for OM/biology, modest fast P this season, retest in 12 months; ignore micronutrient chasing until pH/OM move.

Source: human-avatar/skills-for-agriculture (SkillMD/AgentArea, text recovery). Condensed text recovery after clone risk-control block; verify local regulations, prices and climate data before acting.
