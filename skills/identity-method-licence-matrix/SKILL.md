---
name: identity-method-licence-matrix
description: Choose between reference-sheet prompting, IP-Adapter, PhotoMaker, InstantID and character LoRA for consistent identity, checking code, weights, face-encoder and base-model licences before commercial use. Use when planning a recurring character or consented presenter pipeline. Not for training on a real person without documented consent.
---

# Identity Method Licence Matrix

## When to use this skill

planning a recurring character or consented presenter pipeline.

## When NOT to use this skill

Not for training on a real person without documented consent.

## Decision principle
- Licence stack rule: code licence, adapter weights, face-encoder models, base model and training data each carry terms; the most restrictive component governs commercial use.
- A repository badge saying Apache-2.0 does not automatically clear every checkpoint or third-party face model it downloads.
- Re-verify licences on the official repository and model card at project start; record URL, date and licence text hash in the project file.
## Method comparison (verified Dec 2026)
- Reference-sheet prompting: no extra weights; identity held by detailed character sheet attached each generation. Weakest lock, strongest licence safety, works in hosted tools.
- IP-Adapter (Tencent AI Lab): image-prompt adapter, repository Apache-2.0. Base and plus-face variants use CLIP image embeddings. FaceID variants use InsightFace face-recognition embeddings and their weights are described as research-only in model documentation; treat FaceID as non-commercial unless you hold separate rights.
- PhotoMaker (TencentARC): stacked ID embedding from a few references, Apache-2.0 for code and weights except listed third-party components. V2 adds an InsightFace-based encoder; InsightFace pretrained models are non-commercial research only, so V2 commercial use needs separate clearance. V1 avoids that encoder.
- InstantID (InstantX): single-image identity with adapter plus IdentityNet landmark ControlNet. Code Apache-2.0, but the project states released checkpoints are research-only and InsightFace face models are non-commercial research only. Do not use checkpoints commercially on the code licence alone.
- Character LoRA: strongest recurring lock when trained well; licence depends on base model, trainer and dataset rights. Consent for the person and rights to every training image are mandatory.
## Selection workflow
1. Define need: one-off, series of episodes, paid ads, client delivery, or resale of the character asset.
2. List candidate stack components and licence for each; flag research-only or non-commercial parts in red.
3. Prefer the simplest cleared stack: reference sheet first, then Apache-2.0 adapter without restricted face encoder, then LoRA on a commercially cleared base.
4. Test identity on hard shots: profile, speaking, wide shot, backlight, crowd. Score drift before committing.
5. Lock parameters: model version, adapter weight, seed policy, reference IDs, negative traits such as beard for a clean-shaven character.
6. Document consent, licences and disclosure in the production bible.
## Pitfalls
- Hosted APIs add their own terms and may prohibit face replacement or require labelling; API access does not cure a restricted checkpoint.
- Community fine-tunes and merges inherit restrictions; a new name does not reset licence.
- Face embeddings are biometric-adjacent data: store encrypted, limit access, delete on revocation.
## Acceptance criteria
- Licence matrix table completed with source and date for every component.
- No research-only component in a paid deliverable without written separate licence.
- Consent and disclosure plan attached before generation.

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
