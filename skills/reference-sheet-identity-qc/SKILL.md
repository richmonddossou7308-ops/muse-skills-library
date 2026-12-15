---
name: reference-sheet-identity-qc
description: Quality-control character identity across a series using reference sheets, trait checklists and optional face-embedding similarity with calibrated thresholds and human review. Use when approving generated shots of a recurring fictional or consented character. Not for identifying unknown real people or biometric surveillance.
---

# Reference Sheet Identity QC

## When to use this skill

approving generated shots of a recurring fictional or consented character.

## When NOT to use this skill

Not for identifying unknown real people or biometric surveillance.

## Scope boundary
- QC compares generated shots against an approved fictional or consented reference. Never use embeddings to identify strangers, scrape faces, or build watchlists.
- Face embeddings are sensitive: compute locally where possible, store scores not templates when scores suffice, restrict access, delete on revocation.
## Build the reference standard
1. Approve one hero reference plus a sheet: front, three-quarter, profile, full body, expression set and wardrobe variants, all same identity.
2. Write the trait checklist: age impression, face shape, hair style and hairline, fixed traits such as clean-shaven with no beard, skin tone range, distinctive marks, proportions and costume anchors.
3. Write forbidden drift: beard growth, age shift, hairstyle change, jewellery appearing, logo mutation, extra fingers, changed eye colour.
4. Freeze reference IDs and version; any new sheet gets a new version and re-approval.
## Shot QC workflow
1. Generate candidates in 5-second clips or stills from the approved sheet; log prompt, seed, model and reference version per shot.
2. Human check first at full size: pause on speaking frames, profile turns and wide shots where drift hides.
3. Optional embedding check: compare each candidate face crop with the hero reference using the same encoder and preprocessing; record score and encoder name.
4. Calibrate threshold on known good and known wrong examples from your own character set; never copy a universal threshold from a blog, because encoders and crops differ.
5. Treat borderline scores as human-review cases; a high score with beard drift still fails the trait checklist.
6. Check continuity across the cut: wardrobe, hair, lighting direction, props and background geography.
7. Approve, regenerate with stronger reference weight, or reshoot the base frame; log the decision per shot.
## Metrics that matter
- Pass rate per episode, drift type counts, regeneration count, and time per approved shot. Track trend, not vanity scores.
- Embedding similarity is a sorting aid; final approval is human and trait-based.
## Pitfalls
- Comparing against a stylised sheet with a photoreal encoder gives misleading scores; keep style consistent or rely on human QC.
- Face restoration can beautify identity away; re-check after any restore or upscale step.
- Crowd scenes swap identities between characters; QC each named character separately.
## Acceptance criteria
- Every approved shot passes trait checklist and continuity check; scores, if used, are calibrated and logged.
- Drift failures are categorised and fed back into prompts or reference sheet version.
- No identification of non-consented real people performed.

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
