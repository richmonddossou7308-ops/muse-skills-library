---
name: scroll-audit
description: Audit a live website's or local page's scroll experience and return a scored remediation plan. Use for an audit, review, score or benchmark request about scroll performance, parallax, pinned sections, scroll-jacking, reduced motion or motion accessibility, including "why does this page feel janky". Inspect authorised targets, separate observed behavior from unavailable evidence, and prioritise repairs across pacing, performance, accessibility and emotional arc. This skill diagnoses existing pages; it does not build or publish them. Select this skill when the requested deliverable is a diagnosis or review. For a direct request to change existing motion, route to the implementation skill.
metadata:
  version: 3.1.0
---

# Scroll Audit

Source: MustBeSimo/web-design-studio (MIT), text-only recovery. Linked
reference files (detection, scoring, report template, example plan) were not copied.

Use Web Design Studio to inspect an existing scroll experience and turn
evidence into a scored repair plan. Use the agent's available browser and
source access. This text-only skill includes a rubric and report template,
not an executable scanner. Scores describe the inspected page and conditions,
not every visitor.

## When this fires

- Audit, review, score or benchmark an existing scroll experience.
- A page feels janky, gets stuck in pinned sections or fights normal scrolling.
- Parallax, camera movement or scroll-jacking makes content difficult to read.
- Reduced-motion or motion-accessibility findings with priorities.

Keep the review within the requested page, route and device scope. A general
SEO review or building a new site is outside this skill.

## When the user supplies a trace

Answer directly from those measurements. Record conditions and observed
consequence, then give the shortest reproduction and an observable repair
check per defect. Identify behavior that passed. Keep possible causes
provisional until evidence distinguishes them. Equal coordinates at two
samples establish zero net displacement only; list a stall/overshoot only
when the trace shows it. For a numeric score, show only supported deductions
and identify coverage needed for a complete grade. Finish with material
unknowns; use the full report only for a page-wide audit or explicit request.

## Before you fetch

Audit only sites the user owns or is authorised to test; establish scope
before loading. Fetching can trigger analytics/ad impressions. Confirm before
fetching localhost/internal URLs (explicit permission for the exact target
suffices). Never enter real credentials; prefer a throwaway test account and
an already-authenticated session. Do not request passwords in chat, bypass
access controls, submit forms or activate purchases. If access is unavailable,
report the limitation and inspect only the authorised public surface.

## Procedure

### 1. Fetch and analyse

Record URL/local path, date, device, browser, viewport, motion preference,
available tools. Follow detection across all seven categories. Inspect
opening, transitions, readable holds and exit, then reverse direction.
Observe keyboard access and reduced-motion version when tools support them.
Try pausing autonomous media from the first viewport with pointer and
keyboard. With scripts disabled, follow an in-page link from the open menu
and check its heading is visible below persistent navigation.

Record evidence by chapter and selector. Sampled positions support a
displacement, not its path; sample intermediate offsets and reverse when
timing/causality matters. Missing browser/source/trace is missing evidence.
Do not infer frame rate from smooth-looking screenshots or accessibility from
a media query's presence.

### 2. Score each dimension

Apply the scoring formulas to recorded findings; keep a deduction ledger with
observation, count and cap per deduction. Explain judgment calls. Unavailable
measurement → label the score provisional or not assessed; never present an
incomplete review as a complete grade.

### 3. Check taste violations

Apply all seventeen checks and critical caps, kept separate from the base
formula for reproducibility. Explain brand-dependent judgments. The rubric is
a diagnostic convention, not a prescription for fonts, palette, layout or
motion character.

### 4. Write remediation-plan.md

Use the report template. Critical issues first, with affected chapter,
evidence, practical repair and estimated effort. Distinguish measured results
from rubric judgments and projected improvements. Do not invent timings,
filenames or before/after scores. Record unavailable checks explicitly.
Default destination `remediation-plan.md`.

### 5. Present and offer fixes

Summarise overall score and grade, or why either is unavailable. Name the
single fix removing the largest observed obstacle. Offer to implement
critical fixes with `cinematic-scroll` if installed; the audit alone does not
authorise changes. After an accepted repair, repeat affected checks under the
same conditions.

## Dimensions and grades

Each dimension 0–100; Pacing, Performance, Accessibility and Emotional Arc
each contribute 25% after deductions and caps.

| Tier | Band | Pacing | Performance | Accessibility | Emotional arc |
|---|---|---|---|---|---|
| A | 90-100 | Deliberate rhythm and release | Few technical penalties | Content/controls reachable | Clear progression serving subject |
| B | 70-89 | Isolated timing issues | Minor execution issues | Limited access gaps | Coherent but repetitive |
| C | 50-69 | Repeated timing problems | Noticeable execution problems | Significant gaps | Weak motion–meaning connection |
| D | 30-49 | Scroll feels obstructed | Serious execution problems | Essential paths obstructed | Repetitive/disconnected |
| F | 0-29 | Broken/trapped flow | Critical execution failure | Essential content unreachable | Disorienting/contradictory |

Bands use unrounded lower bounds. A high score is not certification of
accessibility, device performance or conversion.

## Edge cases

- **No scroll interactions:** nominal static baseline (Pacing 50, Performance
  100, Accessibility 100, Emotional Arc 30, overall 70) labelled outside
  official score fields; report defects separately; a static page does not
  need motion to tell a story.
- **SPA:** cover the requested initial route/state; recommend separate route checks.
- **Authentication:** authorised test session or mark protected content not assessed.
- **Custom library:** assess observed scheduling/property changes/cleanup; a
  recognised name earns no points.
- **CSS-only scroll timelines:** inspect computed state, supported-browser
  behavior and fallback.
- **Mixed quality:** one ledger and caps, chapter results with scroll ranges as evidence.
- **Reduced motion active:** label the preference, compare modes separately,
  report a score gap above 30 points with its cause.

## Output contract

Page-wide audit: report via the template. Short chat summary with overall
score, grade, single most impactful fix and remaining unknowns. If a complete
score is unsupported, say so instead of filling the gap. Offer to implement
critical fixes with `cinematic-scroll` if installed.
