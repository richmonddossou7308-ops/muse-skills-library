# Chapter 8: Workflow, Files, Presets and Export

## Purpose
How a set of photos moves from card to delivery without losing files, edits or consistency: import and backup, selection, catalogues and metadata, raw versus processed files, presets and series editing, and export. Evidence labels: **general**, **practitioner**, **platform-statement**.

## 8.1 Import and backup
- **Principle**: Choose the import mode by where the files are, and keep the originals until the copy and a backup are verified.
- **Moves**: Copy from memory cards, verify the copy and a backup, then format the card. Keep files in place when they are already organised and avoid moving them outside the editor afterwards. Move only when files should leave the source.
- **Evidence**: practitioner (one workflow; others are valid).
- **Trade-off**: Safety costs time at the end of a shoot.
- **Does not hold when**: a single throwaway test shot.
- **Risk**: Formatting a card before the copy is verified. Safe alternative: keep originals until both copy and backup are checked.

## 8.2 Catalogue, folders and groups
- **Principle**: Keep physical storage separate from virtual grouping, and know that a catalogue stores references and edit history, not the image files.
- **How it works**: Folders mirror files on disk; collections are labels that can point to the same photo many times. Removing a folder from the editor's view does not delete files, but a file moved outside the editor is reported as missing. Losing the catalogue loses edits and groups, not the original files.
- **Moves**: Keep a stable folder structure on disk; use virtual groups for selections and deliveries; create one group per project named with client and date, plus a client-selection group to export from. Keep the catalogue in a known location and back it up on a different disk from the photos. Keep a written list or keywords too, because groups live in the catalogue and other programs do not see them.
- **Evidence**: practitioner and general (behaviour of catalogue-based editors; check the specific tool).
- **Trade-off**: Flexibility of virtual groups against dependence on the catalogue.
- **Does not hold when**: you use only a file browser with no catalogue.
- **Risk**: Deleting files because the catalogue cannot find them, or relying only on virtual groups. Safe alternative: locate the catalogue and check its last modification date first; keep folders and keywords.

## 8.3 Metadata at import
- **Principle**: Apply copyright and keyword metadata once, at import, so every file carries it.
- **Moves**: Create one metadata template with author name, copyright status and contact details; add keywords per job (client, trip, event) to the whole batch; use the same labels every time.
- **Evidence**: practitioner (consistency matters more than any naming scheme).
- **Trade-off**: A little work up front against finding images years later.
- **Does not hold when**: privacy rules or client agreements limit what metadata may be carried (see chapter 9).

## 8.4 Culling: select strictly before editing
- **Principle**: Editing time grows with the number of photos kept, so cull in separate passes that each make one decision.
- **Moves**: First reject clearly unusable frames, then rate the keepers, leave doubtful ones unrated, and raise the threshold on each pass. Compare similar frames side by side for sharpness and expression; avoid zooming to 100 percent until a shot has been chosen. For segmented work choose the best shot per segment among those with the same light and alignment, not the most beautiful image overall. Keep one culling system for a long period and time the phases on a few real jobs.
- **Evidence**: practitioner.
- **Trade-off**: Sources disagree on method: one suggests pick and reject flags first with stars only when several outputs need different selections; another says assigning stars straight away is most common. Published time estimates come from vendors and were not checked.
- **Does not hold when**: reportage where the one decisive frame may be the unsharp one.
- **Risk**: Permanent deletion of rejected files. Safe alternative: remove them from the catalogue first and delete from disk only after the edit is finished and backed up.

## 8.5 Raw, bit depth and open containers
- **Principle**: A raw file keeps far more tonal levels than an 8-bit JPEG, so corrections tolerate stronger changes before banding or posterization appear; never overwrite the original raw.
- **Moves**: Keep the raw as the source of truth, work in higher bit depth with a layered working file, and export an 8-bit flattened copy for screen or print. Eight-bit editing accumulates rounding errors that can show as banding after several corrections. Do heavy tonal and colour decisions on the raw data before converting to pixels. Converting raw to an open container is a trade-off: smaller and more readable files against possible loss of access to new processing features.
- **Evidence**: general; practitioner (16-bit advice, a precaution, not a law).
- **Trade-off**: Sources disagree: one prefers converting on card import for smaller, universal files; another says new features first work only on the original raw files and that open-format support arrives later. Some raw formats are proprietary and use lossy compression, which can cause posterization; check the format. Bit-depth figures come from a general format reference; check the camera's own specifications.
- **Does not hold when**: edits are light; the practical difference between bit depths is then small.

## 8.6 Editing a series
- **Principle**: For a large set with changing light, cull first, edit one representative photo, sync the result and correct exposure shot by shot.
- **Moves**: Select strictly, edit the first photo of a group that shares the same light, sync to the group, decide one look for the whole series, and deliver consistent, resized files. Mixed light, such as flash plus ambient, needs its own handling. For event series, fix skin colour once when the light is the same, then refine single photos. Raw files allow white-balance correction without loss; JPEG leaves less margin.
- **Evidence**: practitioner.
- **Trade-off**: Light changes change exposure; no automation replaces the eye.
- **Does not hold when**: each photo has different light; sync gives little.

## 8.7 Presets as recipes
- **Principle**: A preset is a saved set of settings; treat it as a recipe for a look, not a final filter, because each photo has different light.
- **Moves**: Build a style preset from look settings (curves, selective colour, grading, grain, calibration) and leave out scene-dependent ones (exposure, white balance, crop, local corrections). Start from a neutral, well-exposed photo; name it with a descriptive pattern including the light it suits (genre, tone, light); keep variants (indoor and outdoor, stronger and softer); save edited versions as new presets rather than overwriting; back them up. A useful preset resets everything except exposure after automatic adjustment. Test on five to ten varied photos (hard and soft light, portrait and landscape) checking skin, neutral whites and shadows and highlights; if it works only on its source, it has too many scene-dependent settings, so build variants. Check on a second device.
- **Evidence**: practitioner (the number of test photos is a suggestion, not a threshold; building your own look often matches intent better than a generated preset).
- **Trade-off**: Consistency against one-size-fits-all rendering.
- **Does not hold when**: light varies widely and no preset adapts to it by itself.

## 8.8 Repeating steps in batches
- **Principle**: A recorded sequence repeats on many files and repeats every mistake made while recording.
- **Moves**: Record once on a single file, test on another, then run as a batch on a folder with clear output naming; check each step.
- **Evidence**: practitioner.
- **Trade-off**: Speed against copied errors.
- **Does not hold when**: menu names and dialogs change between versions; confirm the steps on your own version.

## 8.9 Layered and flat formats
- **Principle**: Keep a layered format while the file will still be edited; flattened formats merge layers and remove masks.
- **Moves**: Export layers, masks and effects in a layered format when work continues elsewhere (layered formats keep names, opacity, visibility and blend modes). JPEG, PNG and PDF merge layers; a layer-by-layer export gives separate images.
- **Evidence**: platform-statement (support varies by software and version).
- **Trade-off**: Layered files are large and less portable.
- **Does not hold when**: only a final delivery is needed.

## 8.10 Export
- **Principle**: Every lossy export recompresses the image, so work on copies, keep the source separately and export once to the final format; make two versions: high-resolution for archive or print, reduced for the web.
- **Moves**: Do not save a JPEG repeatedly after each edit; keep a lossless working file. Keep the aspect ratio the platform requires, keep web files small without visible compression artefacts, and preview on a phone before publishing. Sharpen for the output size at export time.
- **Evidence**: general (platform dimension and file-size limits change; re-check them).
- **Trade-off**: Smaller files against detail.
- **Does not hold when**: a platform recompresses on upload; supply the best file it accepts.

## 8.11 Judging your own work
- **Principle**: Tool-independent self-review keeps a workflow honest.
- **Moves**: Look at each result against the brief, compare before and after, view small and on a second screen, and take a break before final approval. Photographs that are the same story should share a temperature, a tone and a crop logic.
- **Evidence**: general.
- **Trade-off**: Review time.
- **Does not hold when**: deadline forces a first-pass only.

## Checklist
1. Verify copy and backup before formatting a card.
2. Folders on disk, metadata at import, catalogue backed up elsewhere.
3. Cull in passes; delete from disk only after delivery and backup.
4. Raw preserved; layered master; one export per output.
5. Preset tested on varied photos before a real job.
