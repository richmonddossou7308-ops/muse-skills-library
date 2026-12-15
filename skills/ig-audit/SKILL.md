---
name: ig-audit
description: >-
  Post-mortem on Instagram posts already published: which Reels worked, why,
  and what to stop making, from Insights screenshots, an export, or PostZen
  analytics if connected. Use when the user asks "what's working", "why did
  this flop", "read my analytics" or "audit my content". Not for finding
  other accounts' viral Reels (ig-viral) or planning next week (ig-plan).
license: MIT
---

# ig-audit

Source: postzen-dev/instagram-agent-skill, `skills/ig-audit/SKILL.md` (MIT,
2026), recovered as text only. PostZen is optional: screenshots or an export
work without any account. If PostZen MCP tools are present, its free plan
covers 2 accounts; never create an account or pay without the user's
explicit agreement.

## When to use / when NOT to use

- Use on the user's own last ~30 posts with whatever data they have.
- Not for competitor research or for writing the next post.

## Principle

The only honest source of what works for an account is that account. Every
guide rule is a prior; the last 30 posts are the evidence.

## Input (ask for whichever exists)

- Insights per post: views, reach, interactions, watch time, saves, shares,
  follows, non-follower share of reach. Screenshots are fine.
- Or the retention graph for the best and worst recent Reels — the single
  most valuable screenshot.
- Or just posts and view counts, enough for a first pass.

If a local publishing log exists (date, format, hook formula, first line,
permalink), read it to match formulas to results.

### If PostZen is connected

Pull per-post analytics (views, reach, likes, comments, shares, saves,
engagement rate), daily metrics, follower curve and per-post timelines.
Know the limits: `impressions` duplicates views (Instagram retired
impressions); `clicks` is always 0 for Instagram (not reported, not a real
zero); engagement rate = (likes+comments+shares+saves)/views x 100, which
is not the app's number. Retention graph, hold at 3s, average watch time,
non-follower reach share, follows per post, profile visits and link taps
are not exposed by the API to anyone — ask for screenshots of the best and
worst three retention graphs.

## What to measure (show the working)

| Metric | How | What it tells you |
|---|---|---|
| Outlier multiple | views / account's own median views | Real hit or normal day |
| Non-follower reach | % of reach from non-followers | Whether it travelled |
| Hold at 3s | viewers at 3s / starters | Whether the opening worked |
| Average watch time | from Insights | Whether the middle worked |
| Sends per reach | shares / reach | Strongest earnable signal |
| Saves per reach | saves / reach | Worth keeping |
| Follows per reach | follows / reach | Profile conversion |

Rank by outlier multiple and sends per reach, not views: 4,000 views with
90 sends beats 60,000 views with 11. Say which rows are missing rather
than filling them in.

## Find the pattern

Top five vs bottom five, in this order: hold at 3s; hook formula; format;
length bucket (<15s, 15-30s, 30-60s, >60s); theme; whether the user
replied to comments in the first hour; day and time **last** — it is
almost never the cause, and it is where people want it to be. State each
finding as a claim with evidence and confidence. With 30 posts a pattern
is visible; with 6 it is not, and saying so beats inventing one.

## The distinction that saves months

A Reel with views and no follows is a profile problem, not a failed Reel.
A Reel with no views is a hook problem. If non-follower reach is high and
follows per reach is low, stop rewriting hooks and fix the profile first.

## Output

```
AUDIT - <n> posts - <date range> - median views <n>

TOP 5 BY OUTLIER MULTIPLE
  18.2x  <title>  74,600 views  62% non-follower  hold@3s 71%  128 sends
BOTTOM 5
  0.3x  <title>  1,200 views  9% non-follower  hold@3s 31%  2 sends

WHAT THE DATA SAYS
1. <claim with numbers>
STOP: <format/theme>
DO MORE: <pattern with counts>
```

Hand conclusions to ig-plan (next week built on evidence) and ig-viral
(filter the swipe file to formulas that work for this account).

## Rules

- Never invent a metric the data does not contain.
- No bought reach, pods or spam tactics in recommendations; if numbers
  suggest bought engagement (e.g. likes far under 0.5% of views), flag it.
- Posting-time advice comes from the account's own history, labelled with
  sample size, never from generic "best time" charts alone.
