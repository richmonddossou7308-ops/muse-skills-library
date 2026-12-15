---
name: ig-plan
description: >-
  Build the Instagram week: what to post, which format, when, and a short
  genuine engagement list, using the account's own audit/swipe evidence and
  best-time history when available. Use when the user says "plan my week",
  "what should I post", "content calendar" or "I have nothing to post
  about". Not for auditing past posts (ig-audit) or publishing (ig-publish).
license: MIT
---

# ig-plan

Source: postzen-dev/instagram-agent-skill, `skills/ig-plan/SKILL.md` (MIT,
2026), recovered as text only. PostZen is optional (free plan exists);
never connect or pay without explicit agreement.

## When to use / when NOT to use

- Use once a week, same day, to decide the coming week's posts.
- Not a generic calendar template: the plan must come from the user's own
  evidence (audit conclusions, swipe file, publishing log) when it exists;
  that evidence outranks every default below.

## Input

Read voice notes, swipe file (ig-viral) and publishing log if they exist.
The log stops the plan repeating a theme from the last fortnight. If none
exist, ask four things and write them down:

1. What the user sells, and to whom.
2. The three or four themes they want to be known for.
3. What actually happened this week: a client call, a number, a mistake,
   a thing built, an argument. Posts come from this, not from topics.
4. Ten accounts worth being visible to.

## What to post

Four to five posts a week, at least three Reels (the format that reliably
reaches non-followers; carousels go deep with existing followers; stories
daily, planned separately). Mix types, never two of the same back to back:

| Type | Share | Job |
|---|---|---|
| Proof | 1/week | Something that happened, with a number. Reel. |
| Teach | 1-2/week | One thing the viewer can do today. Reel or carousel. |
| Opinion | 1/week | A position that could lose followers. Reel. |
| Story | 1/fortnight | A scene with a cost. Reel. |
| Offer | 1/fortnight | What you sell, plainly. Carousel or stories. |

Per slot: theme, specific angle from this week's real events, format.
Not a topic, an angle: "AI" is not a plan; "the proposal we lost because
the draft had an em dash" is a Reel. Adapt cadence to the user's real
capacity and existing commitments; a plan they cannot shoot is worthless.

## When to post (honestly)

Post when the audience is awake and not at work, in the audience's
timezone. Say plainly: **the hour matters far less than the first two
seconds.** Instagram keeps showing a performing Reel for days and buries
a well-timed weak one. If the user optimises times before openings work,
say they are polishing the wrong thing.

With PostZen connected, best-time buckets come from the account's own
last 366 days ranked by average engagement, hours in UTC: convert before
showing, show `post_count` per slot (one lucky post can rank first), and
note reach/follower activity are not in that number. Check already
scheduled/queued posts so the plan does not double up a day. Queue slots
are a standing schedule; creating or replacing a queue needs a shown
list with timezone and a yes. Writing a time in the plan schedules
nothing; ig-publish does that after approval.

Without data, treat times as hypotheses to test over weeks and judge by
outlier multiple (ig-audit), not by one post. The user's own account
history beats any generic chart — including when it contradicts this file.

## Engagement round (genuine, not pods)

20 minutes a day, before posting: 5 reach accounts (audience the user
wants, comment early), 3 peers (same size/field), 2 potential buyers
(comment for weeks before any DM, never pitch in a comment). Comments
must be real and specific. No engagement pods, reciprocal-like rings,
comment spam or automation — those are fake engagement and out of bounds.

## Output

```
WEEK OF <date>  (times in <timezone>)
MON  engage only (20 min, list below)
TUE  19:30  REEL      PROOF    <angle from this week>
WED  stories + engage
THU  19:00  REEL      TEACH    <angle>
FRI  18:00  CAROUSEL  OFFER    <angle>
ENGAGE: <10 accounts with why each>
EVIDENCE: <audit/swipe findings this plan is built on, or "defaults">
```

End with the one decision needed from the user (approve, swap a slot, or
confirm shooting capacity) rather than a long menu.
