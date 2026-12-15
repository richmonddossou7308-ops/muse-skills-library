---
name: c2pa-provenance-verify-sign
description: Read, verify and plan signing of Content Credentials manifests on generated video and images, interpreting assertions, signer trust and broken chains without removing provenance. Use when checking origin history of a media file or adding credentials to own synthetic exports. Not for stripping metadata, forging manifests, or judging whether depicted events are true.
---

# C2PA Provenance Verify and Sign

## When to use this skill

checking origin history of a media file or adding credentials to own synthetic exports.

## When NOT to use this skill

Not for stripping metadata, forging manifests, or judging whether depicted events are true.

## Principle
- Content Credentials are a cryptographically bound provenance record: assertions wrapped in a claim, signed by a claim generator (C2PA explainer, spec.c2pa.org).
- A valid manifest proves the record is well-formed, untampered and bound to that asset; it does not prove the depicted event, statement or identity claim is true.
- Absence of a manifest is inconclusive: screenshots, recompression and platforms often drop it. Never conclude human-made from absence.
- Never strip, forge, transplant or edit a manifest to hide AI origin. That is out of scope and refused.
## Verify workflow
1. Obtain the original file at highest quality; note source, date received and hash (SHA-256) before any conversion.
2. Inspect with a Content Credentials viewer (for example contentcredentials.org verify) or c2patool if already available; do not upload confidential client media to a public viewer without owner agreement.
3. Record: signer/issuer, claim generator (tool/model), creation time if present, assertions and actions (created, edited, cropped), ingredients (parent assets) and digitalSourceType value.
4. Interpret digitalSourceType carefully: trainedAlgorithmicMedia indicates fully AI-generated; composite values indicate mixed origin. Quote the exact value, do not paraphrase into certainty.
5. Check validation status: signature valid, certificate chain, trust-list status, hard binding to asset bytes, and any validation errors verbatim.
6. If invalid or missing, try the parent/original export and the generating platform export; a social download is weak evidence.
7. Cross-check with visible disclosure, caption, project files and SynthID check where relevant; provenance is one evidence layer.
8. Report in three buckets: verified facts from manifest, reasonable inferences, unknowns. Separate them explicitly.
## Signing own exports (planning)
1. Decide signer identity: studio/brand certificate via a conforming tool or service; self-signed test credentials are not trusted publicly, label them as test.
2. Capture assertions at production time: tool/model, AI generation or edit actions, ingredients (consented reference photos by internal ID, not personal data), and edit steps.
3. Keep personal data out of assertions: no home address, no biometric templates, no consent document scans embedded in public files.
4. Sign after final edit (720p export, captions burned or sidecar decided), because later re-encoding can break the hard binding.
5. Verify the signed final file again and archive the verification report with the master.
6. If a platform strips credentials on upload, keep the signed master and visible AI label; do not re-upload tricks to evade platform labelling.
## Pitfalls
- EXIF is unsigned and editable; do not present EXIF as provenance proof.
- A trusted signer can sign a false caption; provenance attests origin history, not truth.
- Ingredients can leak source filenames; rename sources to neutral IDs before signing.
- Time stamps depend on signer clock unless a timestamp authority is used; treat as claimed time.
## Acceptance criteria
- Verification note lists file hash, tool used, signer, actions, digitalSourceType, validation status and unknowns.
- Signed export re-verifies as valid after final encode; visible disclosure remains present.
- No provenance was removed or altered to conceal synthetic origin.
## Licences and sources
- C2PA specification is an open standard from the Coalition for Content Provenance and Authenticity; implementing tools carry their own licences, check each tool before commercial use.
- Sources consulted Dec 2026: spec.c2pa.org explainer; contentcredentials.org verify described in search results. Re-check current spec version before citing a version number.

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
