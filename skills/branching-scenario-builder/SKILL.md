---
name: branching-scenario-builder
description: Write a realistic decision-based branching scenario for soft-skills, customer service, safety, compliance or management training: brief, branch map, believable wrong choices, story consequences (not "Incorrect!"), recovery route, best/mixed/poor endings with debriefs, and a Twine-ready Twee file. Use for scenario-based learning, choose-your-path exercises or difficult-conversation practice. Not for knowledge recall quizzes.
---

# Branching Scenario Builder

## When to use / When NOT to use

- **When to use:** practising a judgement call (difficult customer, safety stop-work, manager conversation, ethics grey area); course has knowledge but no decision practice; facilitator group exercise with table votes.
- **When NOT to use:** knowledge recall (quiz), procedures with one right sequence (task analysis/simulation), or full e-learning modules (storyboard wrapper with elearning-storyboard).

Short realistic story where learners make job decisions and see what happens. Wrong choices are tempting because real people make them; consequences unfold as at work; every ending leads to debrief. Runs in Twine, authoring tool, live session or AI chat. Source: DealNow branching-scenario-builder, MIT, text-recovered.

## What you need

1. The decision people get wrong: SME real stories of it going badly (2-3) and well (1).
2. Goal behaviour and why wrong options tempt (faster, polite, avoids conflict, follows process letter).
3. Learner role/setting: authority limits, policy.
4. Other character: who, what they want, how they react.
5. Delivery: Twine, Storyline/Rise, live, chatbot; target play time (default 5-10 min).

## Design rules

- Size: 3-4 decision points per path, 2-3 options each, 10-16 passages, 3-4 endings (best, mixed, poor). Full tree explodes; fold back.
- Fold back: branches rejoin at key moments.
- Plausible options only, similar length/tone so best is not spotted by length or a "nice" word.
- Show, do not grade: consequences as character reaction and later events, never "Incorrect, try again".
- Allow recovery from at least one poor choice.
- Debrief every ending: what happened, why, 2-3 reflection questions tied to real job.
- Keep fictional: invented names/companies.

## Process

1. Brief: goal behaviour, role, setting, character, constraints, decision points in order.
2. Per decision: best choice, partly-right (mixed), common mistake with rationale; note why each tempts.
3. Branch map as Mermaid flowchart; check size.
4. Passages: second person, present tense, 60-150 words, realistic dialogue, choices as links.
5. Endings and debriefs.
6. Structure check: walk every path; find missing links, dead ends, unreachable passages, right/wrong labels; count paths/endings. (Original ships a checker script; not installed here — check manually or write a small local checker.)
7. Playtest cold with user/SMEs; revise obvious/unfair choices.

## Output format

```markdown
## Scenario brief
## Decision points (| # | Situation | Best | Mixed | Common mistake (why tempting) |)
## Branch map (Mermaid)
## Scenario file (Twee 3: :: PassageName, [[Choice->Passage]], endings tagged [ending best/mixed/poor])
## Endings and debrief questions
## How to run it (Twine / authoring tool / live group / chatbot)
## Structure check results
```

## Example (shape)

Angry customer, second damaged order: acknowledge specifics (best) vs ask order number first (mixed, process before person) vs explain courier damage (mistake, sounds like excuse). Offer decision, then "how do I know it won't happen again?" with concrete written actions (best) vs vague reassurance (mixed). Branches fold back to the offer; over-generous voucher leads to a mixed overpromise ending discovered later.

## How to run it

- Twine: save as scenario.twee and import (Twine 2 Library import, or Tweego).
- Storyline/Rise: one slide/step per passage, choices as buttons, endings as result slides with debrief.
- Live: read/show passage, tables discuss 2 minutes and vote, follow majority, debrief all options.
- AI chat: show only current passage + numbered choices, wait, never reveal tags/best choice until ending, then debrief.

## Common mistakes

- One obviously right answer and two silly ones.
- Correct/Incorrect pop-ups turning story into a quiz.
- Exponential branching never finished/tested.
- Endings with no debrief.
- Unrealistic character reactions.
- Real names/incidents identifying colleagues/customers.
