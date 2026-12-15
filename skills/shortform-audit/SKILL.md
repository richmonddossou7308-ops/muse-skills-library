---
name: shortform-audit
description: >-
  Free audit of one TikTok, YouTube Shorts or Instagram Reels account: which
  posts beat the account's own typical views, why, and what to film next.
  Use when the user says "audit my TikTok", "which of my Shorts worked?",
  "why do some of my Reels flop?" or "audit @competitor". Not for a whole
  niche (trend research) or one video in depth (video teardown).
license: MIT
---

# Shortform audit

Source: Virlo-AI/openshortform, `skills/shortform-audit/SKILL.md` (MIT,
created 2026-11-23), recovered as text only. The upstream Python scripts are
not bundled in this install; compute the measures below directly (a small
throwaway script in the user's project is fine) and show the working.

## When to use / when NOT to use

- Use for one account, the user's or a competitor's, before planning a month
  of content or when results feel random.
- Not for niche-wide trend discovery, hook writing, or publishing.

## Principle

Raw views mislead: 2M views is a normal day for a big account and a breakout
for a small one. Measure every post against the account's own other posts.

## Getting the data (free paths first)

Ask for the account, platform, and whether it is the user's own. Never get
around a platform login, rate limit or bot protection.

| Path | When | Cost |
|---|---|---|
| YouTube Data API v3 | Public Shorts channel | Free API key (Google Cloud) |
| Own analytics export | User's account (TikTok Studio, YouTube Studio, IG professional dashboard) | Free |
| By hand | Any public account | 20-30 recent posts copied to CSV, ~15 min |
| Paid data service | Only if the user already has one connected | State the per-call cost first; never suggest it to bypass the free paths |

Aim for at least 15 posts; under 10, every number is directional — say so.

CSV columns: `url, posted, views, likes, comments, shares, saves,
duration_s, caption, pinned, paid`. Only `url` and `views` are required.
Accept `1.2M` / `38K` number formats. Mark pinned posts and paid/partnership
posts when known.

## Measures

- **Typical views**: median of the account's other recent posts; a post never
  counts toward its own typical views (leave-one-out median).
- **Outlier multiple**: views / typical views. Bands: >=3x breakout,
  1.5-3x above typical, 0.67-1.5x about typical, <0.67x below typical.
  Fewer than 3 comparison posts = unmeasured.
- **Cleaning**: pinned posts stay out of typical views and the shortlist
  (they still count in the repeat check). 0 views with comments = missing
  count, excluded.
- **Bought reach**: labelled paid, or likes under 0.5% of views on a post
  with 1,000+ views. Listed apart, never called a breakout. This is also
  the fake-engagement detector: flag it, never recommend buying reach.
- **Shortlist**: starts at 3x; drops to 2x if fewer than 5 posts pass,
  rises to 5x if more than half pass. Band labels never change.
- **Repeat check**: posts at >=10x. Two or more = repeatable formula;
  exactly one = possibly repeatable; none = no formula yet.
- **Groups**: median outlier by length bucket and by posting slot, and
  breakouts vs the rest in likes/shares/saves per 100 views. Only call a
  group difference when the group has enough posts.

## Reading why breakouts worked

For each shortlisted post, one specific line: caption's first words, length,
whether it spread by shares (sent to a friend) or saves (kept to revisit),
and what it is about. Ask for the first spoken line of the top 3 if the user
has it; never invent one. Never write "engaging content" or "strong hook".

Group posts into 3-5 content pillars from captions. Per pillar: posts,
breakouts, median outlier. Then test the sharper split inside the best
pillar with counts ("4 of 5 posts about X broke out; 1 of 8 about Y").

## Output

Chat summary:

```
@<handle>: <n> posts measured, typical views <n>. <n> breakouts (3x+), <repeat read>.
Top: <link> <n>x (<what it is>) - <link> <n>x - <link> <n>x
What they share: <one line, with counts>
Make next: <move 1 in one line>
Stop: <one line>
Report: shortform-audit/<date>-<handle>.md
```

Full report sections: answer with numbers; data scope (n posts, date range,
collection path); breakout table (post, date, views, typical, outlier,
shares/100, saves/100, length, why); what breakouts share (pillars, length
and slot tables, shares vs saves); bought reach left out; what to film next
(at most 3 moves, each citing a shortlisted post and its outlier, with
"Film it / Open with / Built on"); one Stop line (or "nothing clearly
under-performing"); limits; sources table linking every post.

## Rules

- Every number comes from the data. Never invent a view count, date or
  spoken line.
- Counts carry their scope: "5 of 15 posts", "Nov 20 to Dec 8".
- Never call bought reach a breakout, never call one hit a formula.
- No fake followers, engagement pods, spam or abusive automation — this
  skill measures honestly and recommends only organic moves.
