# 01 Required Inputs

Phase 1 of the Creator Media Engine. Maps everything the engine needs to know about the operator before naming a single pillar.

If `life-atlas/` and `personal-os/` exist, this phase collapses to 15 minutes of confirmation. If absent, 60-90 minutes of intake.

---

## 1. Opening (verbatim, adapt to language)

> Before we build your media engine, I need to understand what the content must do, who you are, and how much real time you have. Most content systems fail because someone copies a creator they admire without matching the OS to their own life.
>
> If you have already run inner-os-architect and personal-os-builder, I read those first and we skip 80% of the questions.

---

## 2. Primary Content Goal (mandatory)

Pick the dominant goal for the next 90 days. Multi-goal launches dilute the signal.

| Goal | What "win" looks like in 90 days |
|---|---|
| `trust`              | Inbound DMs cite specific essays the operator wrote |
| `clients`            | 5+ qualified discovery calls booked via inbound |
| `audience`           | Net followers grew by N (operator picks N, must be realistic given cadence) |
| `authority`          | First paid speaking gig OR podcast invitation OR media mention |
| `community`          | 50-200 founding members in paid community OR free Discord |
| `offer-demand`       | Waitlist of N qualified leads for a specific offer |
| `creative-expression`| The operator can read 12 months of content and feel "this is me" |

If the operator picks 2+, force-pick the dominant. The others stack in months 4-12 once the engine compounds.

---

## 3. Reading Upstream Artefacts (Phase 0 + 1 merged when present)

If `personal-os/` exists, read:

| File | What to extract |
|---|---|
| `00-brand-core/Personal-Myth.md` | Origin story + transformation arc |
| `00-brand-core/Worldview.md` | 5-10 beliefs the operator defends |
| `00-brand-core/Category-Of-One.md` | The one-sentence positioning |
| `00-brand-core/Manifesto.md` | The HOOK + the bet + the falsification |
| `01-positioning/Audience-And-Anti-Audience.md` | Audience archetypes + who is NOT the audience |
| `01-positioning/Differentiation.md` | The 7+ rows that make this brand unique |
| `02-worldbuilding/Symbols-And-Language.md` | Glossary + phrases brand says vs never says |
| `02-worldbuilding/Aesthetic-Codes.md` | Palette, typography, image style |
| `02-worldbuilding/Signature-Ideas.md` | 3-7 ideas the brand owns publicly |
| `03-content-engine/Content-Pillars.md` | Existing pillar draft (this skill refines, does not redo) |
| `04-offer-ecosystem/Natural-Offer.md` | First offer + price + target buyer |

If `life-atlas/` exists, read:

| File | What to extract |
|---|---|
| `01-identity-core/Core-Identity.md` | Name, location, languages, 3-word self-description |
| `01-identity-core/Life-Story-Timeline.md` | Story bank source material |
| `02-body-and-energy/Energy-Cycles.md` | When the operator is sharp vs drained (drives calendar) |
| `03-mind-and-emotions/Inner-Contradictions.md` | Tensions to lean into in content |
| `05-expression-and-skills/Natural-Strengths.md` | Formats that come naturally (writing? speaking? visual?) |
| `06-life-exploration/Lifestyle-Design.md` | Aesthetic + place anchors for content |

Tag every reused element with `source: <path>` in the final outputs.

---

## 4. Capacity (real hours, not aspirational)

```
Total hours/week available for media: __ h

Of those:
  - Writing comfort 1-10:  __
  - Video comfort 1-10:    __
  - Voice comfort 1-10:    __
  - Photo comfort 1-10:    __
```

Map hours to mode:

| Hours/week | Mode |
|---|---|
| ≤ 3 | `minimum` |
| 6-10 | `standard` |
| 15-20 | `intensive` |
| Anything else | force operator to pick one bucket, no fractional modes |

Refuse aspirational hours. "I will find 10h/week somewhere" without proof of where = `minimum` mode by default.

---

## 5. Channel Preferences

```
Primary surface (pick 1):     LinkedIn | X | YouTube | newsletter
Authority surface (pick 0-1): YouTube | podcast | personal-site
Conversion surface (pick 1):  Newsletter (default) | community
Repurposing surfaces (pick 0-3): Shorts | Reels | TikTok | Instagram | Threads
```

Default if operator does not pick:

- Primary: LinkedIn for B2B / consulting / CAIO clients. X for builders / tech / philosophy.
- Authority: YouTube long-form OR podcast (after 6 months of primary).
- Conversion: Newsletter (Beehiiv default, Substack if community-first).
- Repurposing: 1-2 short-form surfaces fed by long-form. Skip if cadence is `minimum`.

---

## 6. Voice + Sensitivity

```
Language:                     [operator picks]
Vulnerability level 1-10:     __
Sensitive topics off-limits:  [list: health, family, politics, religion, anonymity, ...]
Anonymity level:              full-name | first-name-only | pseudonym | full-anon
Sales comfort 1-10:           __
Forbidden phrases:            [phrases the brand never says, from personal-os]
```

Vulnerability 1-3 = professional voice only. Vulnerability 7-10 = personal stories allowed.
Sales comfort 1-3 = soft CTAs only, no direct selling. Sales comfort 7-10 = direct offer mentions allowed in every newsletter.

Sensitive topics get an explicit "do not write about this" rule. The engine never breaks it.

---

## 7. Proof Inventory

The engine refuses to invent proof. Operator lists what is real:

```
Builds shipped (with URL or screenshot proof):
  - ...
Case studies (with consent to publish):
  - ...
Results in numbers ($, h saved, %, N):
  - ...
Lessons learned (failures + recovery):
  - ...
Public artefacts (posts, videos, talks, repos):
  - ...
Client stories (with consent):
  - ...
Lived experiences (travels, transformations, experiments):
  - ...
```

Any pillar that lacks proof inventory gets a `proof: TODO` flag and cannot ship as a public pillar until proof is gathered.

---

## 8. Constraints

```
Time to first asset shipped: __ days
Budget for tooling ($/month): __
Privacy constraints: [data residency, no-public-LLM, etc.]
Existing audience (per channel, count):
  - LinkedIn: __
  - X:        __
  - YouTube:  __
  - Newsletter list: __
```

Existing audience > 10k on a channel = repurposing is reverse (long-form lives on that channel, others derive from it). Below 10k = build primary first.

---

## 9. Phase 1 Output (`media-os/Repurposing-System.md` header + intake log)

The skill writes a header that anchors every Phase 2-8 decision:

```
# Media OS

Operator: [name]
Primary goal: [from §2]
Mode: [minimum / standard / intensive]
Primary surface: [LinkedIn / X / YouTube / newsletter]
Authority surface: [YouTube / podcast / none]
Conversion surface: [newsletter / community]
Capacity: [N hours/week]
Voice + comforts: [writing / video / voice / photo, 1-10 each]
Sensitive off-limits: [list]
Vulnerability level: __/10
Sales comfort: __/10

Upstream artefacts:
- life-atlas/      [present / absent, date if present]
- personal-os/     [present / absent, date if present]

Proof inventory: [count of each category from §7]

Started: [timestamp]
```

---

## 10. Phase 1 Falsification

Before moving to Phase 2:

> Read the header back to the operator. Ask: "If I designed pillars that exceeded your capacity, broke your sensitive-topics rules, or required proof you do not have, would you ship them anyway?"

If "yes" -> constraints are loose, log as preferences.
If "no" -> constraints are hard. Every pillar from Phase 2 onward respects them or is rejected.

The skill that produces a 15h/week system for an operator with 2h/week is broken. The skill that asks the operator to write about their family despite the off-limits rule is broken. Phase 1 prevents both.

---

## 11. Common Failures

| Failure | Root cause | Fix |
|---|---|---|
| Operator picks 3 primary goals | Goals are emotionally intertwined | Force the 90-day dominant goal |
| Operator inflates hours/week | Aspirational planning | Audit last 4 weeks of actual content time, use that |
| No proof inventory | Operator has not catalogued past work | Pause Phase 1, do a 1h proof scan together |
| Channel list is "everywhere" | Operator never picked focus | Force one primary + one authority + one conversion. No more. |
| Sensitive topics under-declared | Operator never thought to flag them | Default-on: assume family + health + finance + clients off-limits unless explicitly opted-in |
