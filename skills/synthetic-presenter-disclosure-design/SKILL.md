---
name: synthetic-presenter-disclosure-design
description: Design visible, accessible AI disclosure for synthetic presenters and deepfake-style marketing that satisfies platform labelling and transparency duties without ruining the creative. Use when publishing AI-generated or face-replaced presenter video. Not for hiding synthetic origin or designing labels meant to be missed.
---

# Synthetic Presenter Disclosure Design

## When to use this skill

publishing AI-generated or face-replaced presenter video.

## When NOT to use this skill

Not for hiding synthetic origin or designing labels meant to be missed.

## Principle
- Disclosure must be clear and distinguishable at or before first exposure, not buried in hashtags, end credits or a profile page.
- Labelling does not cure a false testimonial: a synthetic presenter must not claim real personal experience they did not have.
- Keep platform AI labels on; never crop, cover or re-upload to defeat them.
## What to disclose
1. That the presenter or face/voice is AI-generated or AI-manipulated, in plain language the audience understands, in the video language.
2. Whether a real consented person is depicted, a fictional character, or a brand avatar, without naming private individuals unnecessarily.
3. In caption or description: AI disclosure, brand relationship, and whether claims are dramatised.
4. Machine-readable marking where the toolchain provides it: preserve C2PA credentials and platform metadata; do not strip them in export.
## Design pattern for 720p vertical
- Opening label within the first seconds, high contrast, safe-area aware, readable at phone size, held long enough to read.
- Persistent small badge for presenter-led ads where the face is the persuasion device, placed away from captions and platform UI.
- Spoken disclosure when the presenter makes testimonial-style claims, matching the written label.
- Caption track includes the disclosure line so muted and accessibility viewing still receives it.
- End card repeats brand, contact and AI disclosure without covering product or price text.
## Regulatory note (verify before relying)
- EU AI Act Regulation (EU) 2024/1689 Article 50 covers provider marking of synthetic output in machine-readable form and deployer disclosure of deepfakes, with clear disclosure at first exposure. Secondary sources checked Dec 2026 report general application from 2 August 2026 and a marking transition for pre-existing systems to 2 December 2026.
- Treat those dates as leads to verify against the consolidated EUR-Lex text and current Commission guidance for your role and market; do not cite this skill as legal authority.
- Platform rules (Meta, TikTok, YouTube) apply independently and can be stricter; check current policy at publish time.
## QC checklist
- Label readable on a phone in daylight, not covered by UI, captions or product.
- Disclosure present in video, caption text and platform toggle where offered.
- No wording implies a real customer, doctor, celebrity or news report when none exists.
- Final exported file re-checked after compression; label survived encoding.
## Acceptance criteria
- A first-time muted viewer can tell within seconds that the presenter is synthetic or manipulated.
- Disclosure, consent pack and provenance record agree with each other.
- No deceptive framing, fake endorsement or hidden manipulation.

## Production notes for series and marketing use
- Work at 720p delivery and build long pieces from short verified clips rather than one fragile long generation.
- Keep a production bible entry per character: reference version, fixed traits, forbidden drift, consent scope and disclosure wording.
- Log model, version, seed policy, prompt and reference IDs for every approved shot so a later episode can reproduce the look.
- Review on a phone at normal brightness, muted and with sound, because labels, captions and lip-sync fail differently in each mode.
- Separate approval gates: identity approval, claims approval, rights approval and final-file approval are four different sign-offs.
- Archive rejected takes that show drift or rights problems; they are evidence for why a method or checkpoint was abandoned.
- When a tool changes model version silently, re-run the identity and disclosure test set before the next episode.
- Budget regeneration time honestly: identity lock, consent checks and provenance verification are production steps, not overhead.
- For client work, deliver the evidence pack with the video: consent reference, licence matrix, disclosure screenshot and master hash.
- If any gate fails, pause publication rather than shipping with a promise to fix rights or labelling later.
## Decision log template
- Production ID and episode or campaign name.
- Subject type: self, fictional, or consented real person, with consent pack reference.
- Method and stack components with licence source and date checked.
- Disclosure wording, placement and platform toggle state.
- Provenance state: signed, platform-stripped, or unavailable, with verification result.
- Approver name, date and final file hash approved.
- Expiry or review date for consent, licence and platform policy.
## Common failure modes
- Treating a platform download as the master and losing credentials, captions and quality in one step.
- Approving a still frame and discovering identity drift only in speaking motion.
- Clearing the face but forgetting voice, body performer, music or location rights.
- Writing disclosure for lawyers instead of viewers, so nobody understands it in three seconds.
- Copying licence claims from summaries instead of the official repository or model card.
- Letting a client deadline override a missing signature, an expired consent or an unlabelled deepfake-style presenter.

## Production notes for series and marketing use
- Work at 720p delivery and build long pieces from short verified clips rather than one fragile long generation.
- Keep a production bible entry per character: reference version, fixed traits, forbidden drift, consent scope and disclosure wording.
- Log model, version, seed policy, prompt and reference IDs for every approved shot so a later episode can reproduce the look.
- Review on a phone at normal brightness, muted and with sound, because labels, captions and lip-sync fail differently in each mode.
- Separate approval gates: identity approval, claims approval, rights approval and final-file approval are four different sign-offs.
- Archive rejected takes that show drift or rights problems; they are evidence for why a method or checkpoint was abandoned.
- When a tool changes model version silently, re-run the identity and disclosure test set before the next episode.
- Budget regeneration time honestly: identity lock, consent checks and provenance verification are production steps, not overhead.
- For client work, deliver the evidence pack with the video: consent reference, licence matrix, disclosure screenshot and master hash.
- If any gate fails, pause publication rather than shipping with a promise to fix rights or labelling later.
## Decision log template
- Production ID and episode or campaign name.
- Subject type: self, fictional, or consented real person, with consent pack reference.
- Method and stack components with licence source and date checked.
- Disclosure wording, placement and platform toggle state.
- Provenance state: signed, platform-stripped, or unavailable, with verification result.
- Approver name, date and final file hash approved.
- Expiry or review date for consent, licence and platform policy.
## Common failure modes
- Treating a platform download as the master and losing credentials, captions and quality in one step.
- Approving a still frame and discovering identity drift only in speaking motion.
- Clearing the face but forgetting voice, body performer, music or location rights.
- Writing disclosure for lawyers instead of viewers, so nobody understands it in three seconds.
- Copying licence claims from summaries instead of the official repository or model card.
- Letting a client deadline override a missing signature, an expired consent or an unlabelled deepfake-style presenter.
