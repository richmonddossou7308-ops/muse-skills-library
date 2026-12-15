---
name: synthid-watermark-verification-only
description: Check whether image, video or audio carries a Google SynthID invisible watermark using official verification surfaces, and interpret positive, negative and uncertain results honestly. Use when verifying suspected Google AI media provenance. Not for removing, weakening, evading or testing removal of any watermark.
---

# SynthID Watermark Verification Only

## When to use this skill

verifying suspected Google AI media provenance.

## When NOT to use this skill

Not for removing, weakening, evading or testing removal of any watermark.

## Hard boundary
- Verification and reading only. Never remove, degrade, crop out, re-encode to destroy, or help evade SynthID or any invisible watermark.
- If asked to make content undetectable, refuse that part and offer visible disclosure plus provenance signing instead.
## What SynthID is
- Google DeepMind describes SynthID as an invisible watermark embedded in AI-generated image, video, audio and text from Google models, designed to help identify AI-generated or altered content.
- It answers a narrow question: was this made or edited by a SynthID-enabled system (Google and, on some surfaces, partners)? It is not a universal AI detector.
- Coverage depends on model, product and partner; a file from a non-SynthID generator will test negative even if fully synthetic.
## Verification workflow
1. Use the highest-quality original available; record hash, source and any platform recompression. Heavy compression and editing can degrade the signal.
2. Use an official surface: the SynthID Detector portal or asking Gemini whether the file was created or altered by Google AI, following current Google help pages. Verify the portal address from Google DeepMind's SynthID page rather than a search ad.
3. Respect upload privacy: do not upload client, minor or confidential media to an external checker without documented owner agreement; prefer local provenance checks first.
4. Record exact result wording, date, surface used, file hash and media type. Screenshot or export the result into the project evidence folder.
5. Interpret: detected = strong evidence at least part came from a SynthID-enabled system; not detected = inconclusive, never proof of human origin; uncertain = treat as unresolved.
6. Combine with C2PA manifest reading, source tracing, reverse search where lawful, and human visual review. No single check decides.
7. For own exports, keep the watermark and add visible AI disclosure; do not attempt a clean re-export to lose the mark.
## Pitfalls
- Partner coverage changes over time; do not claim a partner model is covered unless Google's current page says so for that surface.
- Gemini-app checks and the detector portal may differ in scope; name which surface produced the result.
- Cropped frames, screen recordings and messaging-app copies weaken evidence; request the original.
- A positive result does not identify which person, prompt or account created the file.
## Reporting template
- File and hash; source chain; surface and date; exact verdict; interpretation in one sentence; corroborating evidence; remaining unknowns; recommended next step.
## Acceptance criteria
- Result reported with scope limits, never as real-versus-fake proof.
- No removal or evasion step performed or described as instructions.
- Privacy of uploaded media was considered and documented.
## Sources
- Google DeepMind SynthID pages and Gemini verification help, checked via search Dec 2026. Portal availability, formats and quotas change; re-verify on official pages before each use.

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
