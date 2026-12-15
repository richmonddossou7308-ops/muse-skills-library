---
name: visual-regression
description: "Visual regression testing with Playwright screenshot walkthroughs and release-time comparison. Use after user-facing UI changes, before releases, or when QA is a bottleneck and human review must be prioritised. Requires Playwright; complements accessibility and performance checks."
---

# Visual Regression Testing
Unit tests cannot see the page. A change can pass every test and still break layout, hide a button
or shift colour. Capture before and after, compare pixels, and classify every difference.
## Mode 1: document during development
1. Identify affected flows from the change: components, layout, CSS, copy.
2. Write or update Playwright screenshot scripts under e2e/visual/, capturing each meaningful step
  of each flow.
3. Maintain a manifest describing each flow and screenshot.
4. Commit scripts and manifest; screenshots are regenerable dev artifacts, never committed in this
  mode.
## Mode 2: compare at release time
1. Generate baseline screenshots from the previous release ref.
2. Generate current screenshots from the candidate ref, same viewport, browser and data.
3. Compare with pixelmatch or Playwright's built-in comparison; record percentage of differing
  pixels and save diff images.
4. Classify each difference as intended (asked for in the brief) or unexpected; unexpected diffs are
  findings even when tests pass.
5. Prioritise human review by diff size and flow criticality.
## Determinism rules
- Fixed viewport and browser version; record both with the baseline.
- Disable animations; wait for fonts and network idle before capture.
- Mask volatile content: dates, times, random ids, avatars, live data, spinners.
- Seed test data so screens show identical content between runs.
- Use an explicit threshold, e.g. at most 0.1% differing pixels, tuned per project.
## Baseline discipline
- Capture the baseline before the change; without it there is nothing to compare against.
- Never update a baseline to make a diff disappear without a human confirming the new look is
  intended.
- Review the diff image itself, not just the percentage.
## CI integration
Run visual specs in CI, upload diff report and screenshots as artifacts on failure, and keep the job
fast enough to run per pull request for affected flows.
## When not to use
Pure logic changes with no rendered surface, or prototypes changing so fast that baselines churn
daily; use targeted screenshots instead.
## Success criteria
Every visual diff is classified intended or unexpected, baselines change only with human
confirmation, and noise sources are masked or seeded away.

## Worked example
- Change: new header layout across marketing pages.
- Baseline: 12 routes at desktop and mobile viewports before the change.
- Masks: hero video, testimonial dates, cookie banner dismissed deterministically.
- Diff: footer overlaps content on mobile, unexpected, filed as finding.
- Intended: header spacing changes classified and approved by a human.
- Baseline updated only for the approved header screens.

## Limits and handoffs
- State explicitly what this pass did not cover, so silence is never read as assurance.
- Hand off findings outside this skill's scope to the owning skill or team with evidence attached.
- Re-run after material changes to code, configuration or scope; stale results expire.
- Keep artefacts (reports, fixtures, baselines) versioned beside the code they describe.
- Record decisions and accepted risks with an owner and a review date.
- Prefer the smallest next step that reduces the largest named risk first.
- Escalate when evidence contradicts the plan instead of forcing the original approach.
- Close the loop by updating documentation that this work proved wrong or incomplete.

## Source

Adapted (text-only recovery, scripts omitted) from mlopscommunity/Coding-Agents-Conference-skills
skills/visual-regression/SKILL.md. Verify tool versions against current upstream docs before running
commands.
