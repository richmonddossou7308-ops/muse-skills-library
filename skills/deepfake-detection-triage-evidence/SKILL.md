---
name: deepfake-detection-triage-evidence
description: Triage suspected manipulated face, voice or video media with layered evidence: provenance, watermark checks, source tracing, detector scores and human review, reporting uncertainty without false certainty. Use when assessing suspicious synthetic media for a client, newsroom or platform report. Not for evading detection or accusing a person from a single score.
---

# Deepfake Detection Triage and Evidence

## When to use this skill

assessing suspicious synthetic media for a client, newsroom or platform report.

## When NOT to use this skill

Not for evading detection or accusing a person from a single score.

## Core rule
- A detector score is triage evidence, not proof of authenticity, authorship, intent or truth of the depicted claim.
- NIST work treats image manipulation, video deepfake, face morph and provenance as distinct tasks; do not transfer accuracy claims between tasks.
- Post-processing (compression, resize, crop, re-encode) can sharply change detector performance; laboratory accuracy does not guarantee field accuracy.
## Intake
1. Preserve the received file untouched; work on copies. Record hash, source, URL or sender, date, and chain of custody.
2. Ask what decision depends on the result: publish, pay, report, confront, or archive. Higher stakes require more layers and human review.
3. Identify the specific suspicion: face swap, lip-sync, voice clone, fully generated scene, old real footage out of context, or edited captions. Each needs different checks.
4. Check consent and privacy before uploading a person's face or voice to third-party detectors; prefer official provenance tools and local inspection.
## Layered checks
1. Provenance: read C2PA Content Credentials if present; absence is inconclusive.
2. Watermark: SynthID verification for Google/partner media, reading only.
3. Source tracing: earliest appearance, original account, reverse image or keyframe search where lawful, and whether a longer original exists.
4. Context: event plausibility, location, weather, language, clothing, shadows, reflections, audio room tone and lip-sync at frame level.
5. Detector tools: use only tools whose task matches the suspicion; record tool, version or date, score, threshold and input file hash.
6. Cross-modal consistency: voice identity versus face, mouth shapes versus phonemes, head motion versus speech prosody.
7. Human review by a second person for any consequential conclusion; document disagreements.
## Interpretation
- Report likelihood language: consistent with manipulation, inconsistent, or inconclusive, plus the evidence for each.
- False positives harm real people; false negatives pass fakes. State both risks when a score is near threshold.
- A genuine recording can still mislead by context; authenticity of pixels is not truth of caption.
- Never name a creator or accuse a depicted person from detection alone.
## Escalation
- Fraud, impersonation, intimate imagery or election misinformation: preserve evidence, stop redistribution, report to the platform and advise the victim to contact local authorities or a lawyer. Do not negotiate with the impersonator.
- Non-consensual intimate deepfake: do not download or forward copies beyond what reporting requires.
## Acceptance criteria
- Evidence table separates verified facts, detector outputs, inferences and unknowns.
- Original preserved with hash; every check names tool, date and input version.
- Conclusion is proportionate and includes uncertainty and next step.
## Sources
- NIST synthetic-content and media-forensics work summarised in search Dec 2026, including task separation and post-processing effects. Re-check NIST pages for current evaluations before quoting figures.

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
