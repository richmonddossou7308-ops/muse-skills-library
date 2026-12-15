---
name: xs-community
description: Triages comments and DMs from any platform (CSV, JSON or plain lines) into question, objection, request, praise, spam, toxic and purchase-intent using English and Vietnamese rules with likes-weighting, suggests what to pin, flags what must go to a human (toxic, legal threats, refunds, copyright claims, scam accusations) and drafts replies in the voice profile without ever sending. Use when the user says "triage these comments", "reply to comments", "which comments should I pin", "handle DMs", "someone wants a price", or in Vietnamese "phân loại bình luận", "trả lời bình luận", "ghim bình luận nào", "xử lý tin nhắn", "khách hỏi giá", "bình luận tiêu cực".
license: MIT
metadata:
  author: XONE MEDIA
  version: "1.0.0"
  platforms: [youtube, youtube_shorts, tiktok, instagram, facebook, x, threads, linkedin]
---

# xs-community

Comments are where viewers become buyers and where a bad reply becomes a screenshot. This skill sorts a
pile of comments or DMs into seven categories, ranks them (purchase intent first, likes as a weight),
picks what to pin, and routes everything risky to a human: toxic abuse, legal threats, refund demands,
copyright claims, scam accusations. It drafts replies in the account's voice. It never sends, hides,
reports, deletes or auto-answers anything.

## Tools

```bash
python3 scripts/triage.py comments.csv            # columns: text|comment|message, optional likes, author, id
python3 scripts/triage.py comments.json --json    # list of strings or objects
cat dms.txt | python3 scripts/triage.py - --json  # one message per line
```

Output per message: category, all matching labels, `escalate` + reasons, a likes-weighted priority, the
suggested action. Summary lists `escalate` ids and up to three `pin_candidates` (best question, best
praise). Categories are English + Vietnamese keyword rules including unaccented Vietnamese typing: they
sort a pile, they do not understand it. Read every escalated item yourself.

## Before you write

1. Read the voice profile (`~/.xone-social/voice/<profile>.md`); if none, ask for three real replies the owner liked and write it. `xone-global` replies in English; `xone-media` in Vietnamese; reply in the language the commenter used.
2. Know the facts you may state: B2B licences are non-exclusive and time-limited; custom-written songs can be described as exclusively owned by the buyer; marketplace licences are perpetual; AI Maker output is personal, non-commercial. Never state a price, a date or a promise you were not given.
3. Never invent a quote, a result or a policy. If you do not know, the draft says "let me check and come back".

## Workflow

1. Export or paste the comments/DMs (the owner's own inbox only; no scraping, no logging in).
2. Run `triage.py`. Read the escalation list first.
3. **Escalated items (human only):** toxic, legal threat, refund/cancellation, copyright claim or "you stole my song", scam accusation. Write NO reply draft. Give the human a two-line brief: what was said, who it is (if known), what decision is needed (hide / report / respond / involve rights or legal). Copyright claims go to whoever handles rights; refunds to billing.
4. **Purchase intent** ("giá bao nhiêu", "how much", "license", "bản quyền", "mua"): draft a short reply that asks the one qualifying question (business type, how it will be used, how long) and points to the licensing page. Do not quote a price unless the human supplied it. Flag these for the sales owner: they are leads.
5. **Questions:** answer once, plainly; if the answer helps everyone, suggest pinning the question with the answer.
6. **Objections** ("too expensive", "sounds like AI"): acknowledge, answer with facts you were given, never argue. If it is an accusation, escalate.
7. **Requests:** thank them; say honestly whether it is planned; never promise a date.
8. **Praise:** a short, specific thank-you; one specific praise comment is a pin candidate (social proof). Do not reply to everything with the same sentence.
9. **Spam:** list it; a human decides to hide or report.
10. Check each draft against `xs-music-rights` wording rules (no "độc quyền" for a B2B licence, no "copyright free").

## Output format

```
Triage: <N> messages: <counts>
ESCALATE (human only, no draft):
  [id] <reason>: "<verbatim text>" -> decision needed: <hide/report/respond/rights/billing>
LEADS (purchase intent):
  [id] "<verbatim>"  draft: "<reply>"   (price not quoted unless supplied)
REPLIES:
  [id] "<verbatim>"  draft: "<reply in the voice profile>"
PIN: [id] <why>
SPAM (human decides): <ids>
```

Then the copy-ready replies and the gate line.

## Pitfalls

- Auto-answering a toxic, legal, refund or copyright comment. These are never answered by the skill.
- Quoting a price or a timeline nobody gave you.
- Replying defensively to an objection. Facts, then stop.
- Pinning a price question or anything an escalated comment touches.
- Trusting the categories: "bản quyền" appears in both sales questions and copyright claims; the claim words ("vi phạm", "claim", "stole") escalate, a plain licensing question is a lead.
- Copy-pasting one reply to everyone; platforms and people notice.
- Keeping commenters' personal data. Names are only for addressing the reply.

## The gate

This skill drafts; it never sends, replies, pins, hides, reports or deletes. A human posts every reply.
End with the copy-ready replies and:

> **Ship it, or change it?** / **Đăng luôn hay sửa?** (Vietnamese line when the user writes in Vietnamese)
