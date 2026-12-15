---
name: provenance-preserving-export-pipeline
description: Export and publish AI video without destroying provenance: masters, metadata, captions, platform labels, archive and re-upload discipline at 720p. Use when delivering synthetic or face-replaced marketing video across platforms. Not for stripping credentials, watermarks or AI labels to appear human-made.
---

# Provenance Preserving Export Pipeline

## When to use this skill

delivering synthetic or face-replaced marketing video across platforms.

## When NOT to use this skill

Not for stripping credentials, watermarks or AI labels to appear human-made.

## Principle
- Every re-encode, screenshot and platform download can destroy provenance. Design the pipeline so the signed, labelled master survives even when a platform copy does not.
- Never strip C2PA credentials, invisible watermarks, EXIF origin fields or platform AI labels to conceal synthetic origin.
## Master discipline
1. Keep an edit master, a signed delivery master at 720p, caption sidecars, project file, consent pack reference and licence matrix together under one production ID.
2. Record hashes of masters and each platform export; approval applies to a hash, not a filename.
3. Name files neutrally: production ID, version, language, aspect, date. No private names or consent details in filenames or metadata.
4. Embed only safe metadata: title, brand, AI disclosure statement, production ID. No home addresses, biometric data or release scans.
## Export settings
- 720p delivery (720x1280 vertical or 1280x720 landscape) unless the brief states otherwise; avoid needless upscale that adds no detail.
- Captions burned for social plus sidecar file for accessibility and localisation; disclosure line included in both.
- Audio levelled and checked on phone speaker; voice synced to mouth and on-screen text.
- No visible watermark added by you; provenance credentials and platform labels are not watermarks to remove.
## Publishing discipline
1. Upload the delivery master directly; do not screen-record or download-and-reupload your own video.
2. Set platform AI-content toggles honestly and keep generated labels visible.
3. Caption begins with disclosure where the format allows, then hook, offer and contact.
4. Archive the live URL, publish date, caption text and a screenshot of the label as displayed.
5. For localisation, generate from the master with new consent scope check, not by dubbing a platform download.
## When provenance is lost
- If a platform strips credentials, note it in the archive, keep visible disclosure, and retain the signed master as evidence.
- If a third party reposts without disclosure, send the master provenance record and request correction or removal through platform tools.
- Do not chase lost provenance by forging a new manifest onto someone else's copy.
## Acceptance criteria
- Signed labelled master archived with hash, captions, consent reference and licence notes.
- Each published copy has platform AI label set and disclosure in caption.
- No step removed or concealed provenance, watermark or labelling.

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
