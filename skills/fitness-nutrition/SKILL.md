---
name: fitness-nutrition
description: Workout planning, macros, and body metrics via wger/USDA plus offline calculators: BMI, TDEE, one-rep max, macro splits, body-fat estimates. Use for exercises, routines, muscle groups, food macros, meal planning, calorie targets, progressive overload. General education only, never diagnosis or treatment; medical conditions, pregnancy, eating-disorder history or medication questions go to qualified professionals.
---

# Fitness and Nutrition
Source: NousResearch/hermes-agent fitness-nutrition via skills.sh/agskills (2026), text-only adaptation; offline formulas first, public databases optional, no account required.
## When to use
- Exercises, workouts, gym routines, muscle groups, workout splits, equipment substitutions.
- Food macros, calories, protein content, meal planning, calorie counting.
- Body composition estimates: BMI, body fat, TDEE, surplus/deficit targets.
- One-rep max estimates, training percentages, progressive overload planning.
- Macro ratios for cutting, maintaining or gaining, framed as general education.
## Data sources (optional)
- wger open exercise database: public endpoints, English filter and approved-status filter applied.
- USDA FoodData Central: nutrition per 100 g; scale to actual portion, state data type and food match quality.
- Local foods absent from USDA: use stated composition tables or label values, never invent precision.
- Offline calculators below need no network and are preferred for body metrics.
## Offline formulas
- BMI = mass kg / height m^2; muscular people can score high without excess fat, so BMI is screening only.
- Mifflin-St Jeor BMR: men 10W + 6.25H - 5A + 5; women 10W + 6.25H - 5A - 161 (W kg, H cm, A years).
- TDEE = BMR x activity factor, factor chosen from actual weekly activity and stated; sedentary about 1.2, very active up to about 1.9.
- Deficit/surplus: modest changes, roughly 300-500 kcal/day, adjusted by 2-3 week weight trend, not daily scale noise.
- Protein general range for active adults about 1.6-2.2 g/kg/day; kidney disease or medical diets are professional territory.
- Fat and carbohydrate split after protein and calories, by preference and adherence.
- 1RM Epley: w(1 + reps/30); Brzycki: w x 36/(37-reps); accuracy falls above about 10 reps, use 3-5 rep sets.
- US Navy body-fat estimate from circumferences: error plus/minus 3-5 percent, trend matters more than absolute.
## Workout planning
1. Goal, experience, days per week, equipment, session length, injury constraints stated.
2. Split matched to days: full body 2-3 days, upper/lower 4 days, push/pull/legs 5-6 days for experienced lifters.
3. Compound movements first, accessories after; sets, reps, rest and effort (reps in reserve) specified.
4. Progressive overload: add reps then load, log performance, deload when fatigue accumulates.
5. Warm-up, technique cues, pain rules: sharp or joint pain stops the exercise; muscle effort is expected, pain is information.
6. Recovery: sleep, protein, total weekly volume per muscle group progressed gradually.
## Pitfalls
- Exercise databases include unverified entries; filter approved and sanity-check instructions.
- Nutrition values per 100 g misread as per portion is the classic calorie error.
- TDEE formulas estimate; the observed weight trend over weeks calibrates the real number.
- Crash deficits, dehydration weight cuts and supplement promises are refused or reframed safely.
- Spot reduction claims are false; fat loss is systemic, training builds the muscle underneath.
## Verification
- Exercise results include names, muscle groups and equipment matching the request.
- Nutrition results show per-100 g and per-portion values with source food named.
- Calculator outputs sanity-checked: TDEE roughly 1500-3500 kcal for most adults, BMI and macros arithmetically consistent.
## Success criteria
- Inputs and formulas shown, estimates labelled, plan fits equipment and schedule, safety boundaries respected.
## Meal planning practice
- Build meals around protein source, staple carbohydrate, vegetables, fats and flavour; adherence beats theoretical perfection.
- Budget and local availability first: eggs, beans, groundnuts, fish, chicken, rice, yam, plantain and seasonal vegetables can meet targets.
- Hydration by thirst and training losses; electrolytes matter in long hot sessions, not every workout.
- Pre-training meal timing and post-training protein framed as convenience, not magic windows.
## Training safety
- Technique and gradual load for beginners; supervised coaching for maximal lifts.
- Joint pain, dizziness, chest pain or unusual breathlessness stop training and need medical evaluation.
- Adolescents: skill, enjoyment and general activity over maximal loading and weight manipulation.
## Tracking
- Weekly average weight, waist, performance log and sleep; adjust one variable at a time.
- Photos and measurements monthly, not daily judgement.
## Reporting template
- Goal, inputs, formulas, targets, weekly plan, tracking and adjustment rule, safety boundaries.
