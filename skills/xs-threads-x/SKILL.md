---
name: xs-threads-x
description: Writes X posts, X threads and Threads chains that open on the point, carry one idea per post, and fit each platform's counting rules, splitting long drafts at sentence and paragraph boundaries with an optional n/N numbering. Use when the user says "make this a thread", "write a tweet", "X post", "Threads post", "split this into posts", "chain for Threads". Vietnamese triggers - "viết thread", "tách bài thành chuỗi", "đăng lên X", "bài Threads", "chia nhỏ bài đăng", "tweet nhạc mới".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [x, threads]
---

# X posts, X threads and Threads chains

Short-text platforms punish padding. This skill writes hook-first posts, then uses a script to split and count them exactly (X weighted counting, Threads characters) instead of guessing.

## Tools

```bash
python3 scripts/thread.py draft.txt --platform x
python3 scripts/thread.py draft.txt --platform threads --numbering "n/N" --pack
cat draft.txt | python3 scripts/thread.py - --platform x --json
python3 ../xs-caption/scripts/lint.py post1.txt --platform x      # per-post lint
```

Split order: your `---` lines, paragraphs, sentences, clauses, and between words only as a flagged last resort. Never mid-word. Limits are loaded from `../xs-platform-specs/platforms.json`.

## Before you write

- Read the voice profile `~/.xone-social/voice/<profile>.md`. `xone-global` writes English, `xone-media` Vietnamese.
- Never invent numbers, quotes, view counts or dates. A missing fact is a question to the user, not a gap to fill.
- Decide: one post, or a chain? If it fits one post, write one post.

## Workflow

1. Write the hook first: the payoff or the surprising fact in the first line. Not "A thread", not "1/🧵", not a greeting. Add numbering only if the user asks (`--numbering "n/N"`).
2. One idea per post. Each post must stand alone: a stranger who sees only that post gets a complete thought. Avoid openers like "And", "But", "Và", "Nhưng" and pronoun-only references to the previous post.
3. Draft in paragraphs separated by blank lines (or `---` for exact cuts) and run `scripts/thread.py`. Fix every `NO_STANDALONE_VALUE`, `CUT_BETWEEN_WORDS` and `OVER_LIMIT` finding.
4. Reply-bait rules: ask a question only the post itself could prompt ("Which verse made you stop?"), never "Thoughts?", "RT if you agree" or "follow for more". One ask, in the last post.
5. Links: put the link in the last post or the first reply, never in the hook. X: a link weighs 23. Threads caps links per post (see specs); one is plenty.
6. Hashtags: X 0-1, Threads at most one topic tag. Vietnamese on X costs more: letters in U+1EA0-U+1EF9 weigh 2, so cut earlier.
7. Run `xs-caption` lint on each post and `xs-humanizer` detect on the whole chain.

## Output format

````
**X chain, <N> posts** (weights <w1> / <w2> ... of <limit>, from the script)
```
<post 1>
```
```
<post 2>
```
Link: in post 4 / first reply.   Lint: 0 errors, 1 warning.  (heuristics, not predictions)
````

## Pitfalls

- Posts that only make sense after the previous one fail when someone lands mid-chain.
- Counting by eye on X: URL = 23, emoji = 2, Vietnamese diacritics may be 2. Use the script.
- Long X posts (Premium) still show about 280 before "Show more"; the hook must live there.
- Numbering eats budget; the script reserves room, but it also adds clutter. Default is off.
- Threads emoji may count as UTF-8 bytes through the API (reported); keep a margin near the limit.

## The gate

Nothing here posts, schedules or replies. Humans publish. End every answer with the copy-ready blocks and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?**
