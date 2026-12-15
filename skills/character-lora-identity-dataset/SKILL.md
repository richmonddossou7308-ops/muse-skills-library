---
name: character-lora-identity-dataset
description: Build a consented or fictional character LoRA dataset with controlled variation, captions that teach identity not wardrobe, checkpoint evaluation and drift tests for series production. Use when a recurring character needs stronger lock than reference prompting. Not for cloning a real person without documented consent or scraping their photos.
---

# Character LoRA Identity Dataset

## When to use this skill

a recurring character needs stronger lock than reference prompting.

## When NOT to use this skill

Not for cloning a real person without documented consent or scraping their photos.

## Consent and rights first
- Train only on yourself, a fictional character you own, or a person with documented consent covering AI training, commercial use, territory and duration.
- Every dataset image needs a rights basis: own capture, licensed stock, or generated from an approved reference with identity verified. No scraped social photos.
- Store dataset and LoRA as biometric-adjacent assets: restricted folder, named owner, deletion path on revocation.
## Dataset design
1. Start with 15 to 30 strong images as a practical range; consistency beats quantity. Mixed ages, hairstyles or identities weaken the lock.
2. Vary what should stay flexible: angle (front, three-quarter, profile), framing, expression, lighting, clothing, background and camera distance.
3. Keep constant what defines identity: facial proportions, age impression, hairline, and fixed traits written in the character bible, for example clean-shaven, no beard or goatee.
4. Include close-ups where the face is large and sharp, plus medium shots for body proportions; drop tiny, blurred or heavily filtered faces.
5. Synthetic expansion only from verified identity-preserving generations; check each against the reference and against each other, because near-similar faces teach style, not identity.
6. Balance wardrobe: if every image wears the same outfit, the LoRA fuses outfit to identity.
## Captioning
- Use a unique trigger token first, then describe changeable elements: clothing, pose, setting, lighting, expression, framing.
- Do not caption defining identity traits in detail; the trigger should absorb them. Captioning skin, hair and face shape lets text do the work and weakens the token.
- Keep caption structure consistent across the set and manually review auto-captions.
## Training and evaluation
1. Choose base model and trainer whose licences allow the intended commercial use; record versions.
2. Save checkpoints at intervals and evaluate all with identical prompts and seeds, including hard angles and speaking frames for video stills.
3. Score: identity recognition, trait compliance (no beard drift), wardrobe flexibility, background flexibility, artefacts, and overfit signs such as identical pose or lighting.
4. Pick the earliest checkpoint that locks identity without freezing composition; stronger is not always better.
5. Test at production strength range and note the sweet spot in the character bible; combine with reference sheet for video clips.
6. Generate 720p test clips in 5-second image-to-video segments and check identity across cuts, not only stills.
## Pitfalls
- Training on generated near-duplicates creates a generic face that drifts episode to episode.
- Over-training bakes in background, outfit and expression; under-training needs heavy prompting and drifts.
- A LoRA does not grant rights: consent, base licence and disclosure still apply.
## Acceptance criteria
- Dataset manifest lists source and rights for every image; consent filed.
- Checkpoint chosen by scored tests, with trigger, strength, base model and seed policy documented.
- Series test clips hold identity and fixed traits across angles and lighting.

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
