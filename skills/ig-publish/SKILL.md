---
name: ig-publish
description: >-
  Publish, schedule or queue a finished Instagram Reel/post through PostZen
  MCP tools if connected, verify it actually went out, and log it; without
  PostZen, hand over a copy-ready manual posting block. Use when the user
  says "post it", "publish this", "schedule it", "put it in the queue" or
  "connect my Instagram". Not for writing captions (ig-caption) or
  multi-platform cross-posting (cross-post-video-skill).
license: MIT
---

# ig-publish

Source: postzen-dev/instagram-agent-skill, `skills/ig-publish/SKILL.md`
(MIT, 2026), recovered as text only.

**Account requirement, stated up front:** automated publishing needs a
PostZen account (free plan: $0, no card, 2 connected accounts, 20
platform-posts per UTC month) and an Instagram **Business or Creator**
account connected through PostZen's browser OAuth. Never create the
account, connect anything, or pay without the user's explicit agreement.
Without PostZen, print the copy-ready block and the user posts by hand —
that path is not a failure. Never ask for the user's Instagram password
or tokens; the browser flow is the only path.

## When to use / when NOT to use

- Use to send one approved Instagram post now, scheduled, queued or draft.
- Not for bulk automation, spam, or posting without approval.

## Workflow

1. **Check connection.** Look for PostZen MCP tools (`listAccounts`,
   `createPost`, `createMediaPresign`). Absent = manual block, or explain
   the connect steps and stop for the user's decision.
2. **Find the account.** `listAccounts({platform:"instagram"})`; show the
   username back; if several, ask. Never guess an account id. Status must
   be `connected`.
3. **Media in.** Direct https file URL (<=100 MB; Drive/Dropbox share
   links fail) or presigned upload then immediate PUT. Prefer JPEG for
   images (Meta documents JPEG; no conversion happens server-side).
   Caption and first comment cap: 2,200 characters. Aspect/duration are
   not checked for you: Reels/stories 9:16 (720x1280 is fine), feed 4:5
   or 1:1. No watermarked copies from other apps.
4. **Build the call.** Settings keys are camelCase only (snake_case is
   silently ignored). `postType`: feed/carousel/reel/story.
   `trialParams: {graduationStrategy: "MANUAL"|"SS_PERFORMANCE"}` is
   Reels-only (trial Reels go to non-followers first; eligible public
   professional accounts only) — this is the native A/B test surface:
   test openings on non-followers before graduating. `isAiGenerated:
   true` for AI-generated/edited media, set at creation only; if unsure,
   ask. `firstComment` is best-effort. Hashtags: at most five (ig-caption
   lints). Use an idempotency key (`x-request-id`) so retries cannot
   double-post.
5. **One mode only:** draft, publish now, schedule (ISO 8601 with the
   user's timezone offset, >=60s ahead), or queue slot. Best-time tools
   return UTC hours ranked by engagement from the account's own history —
   convert to the user's timezone and show the sample size behind each
   slot; a slot built on one post is an anecdote.
6. **The gate.** Before any non-draft send, show account, type, media
   (name, size, dimensions, duration), exact caption with character and
   hashtag counts, first comment, AI label, and time with timezone. Get
   an explicit yes to that block in this conversation. Earlier approval
   of a script is not approval to publish.
7. **Verify.** The success message is a mode label, not proof. Read
   `post.platforms[].status`: published (take permalink), scheduled
   (repeat time back), publishing (poll ~30s; Reels routinely process),
   failed (report the actual error; retry only with the same idempotency
   key). A 402 free-limit error means the month's 20 posts are used —
   say so and leave the upgrade decision to the user.
8. **Log it.** One line per post: date, format, hook formula if named,
   first line, post id, permalink. ig-audit and ig-plan read this log.

## What the API cannot do (say so, offer the app step)

Reel cover choice, audio/music selection, location/product tags, alt
text, story stickers, editing or deleting after publish. Alt text and
cover are worth doing in the app right after publishing.

## Cautions

- Publishing is outward-facing: no send without the explicit yes above.
- Never invent account/profile ids.
- One post, one call; verify each before the next.
- No fake engagement, pods, or automated DM/comment spam through this
  skill.
