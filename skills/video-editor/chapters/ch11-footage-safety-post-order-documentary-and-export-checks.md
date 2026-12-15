# Chapter 11: Footage Safety, Post Order, Editing Approaches, Documentary and Export Checks

## Purpose
Chapter 7 gives edit passes and project hygiene; chapter 4 gives delivery. This chapter adds what happens between the card and the cut: protecting the footage, finding meaning in the material, choosing an editing approach, building a documentary from interviews, mixing in a fixed order, and checking exports. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general. Menus and defaults vary by editor and version; verify. Encoding commands belong to `ffmpeg`.

## 11.1 Protect footage before touching it
- **Principle**: Footage is protected by the 3-2-1 rule: three copies, on at least two kinds of media, one in another place; and by one person who owns data management. (general)
- **How it works**: A copy is safe only once it is verified against the source. Connected backup drives can be overwritten by ransomware.
- **Moves**: Copy cards to two separate drives before formatting anything, and copy from the card, not from another copy. Use copy software that produces checksums and a report; check the file count matches; format only after verification. For a few short clips a file-count check is usually enough; for large sets use per-file checksums, not drag and drop. Disconnect backup drives when not in use and run integrity checks on stored backups. Keep a second local copy even when using cloud storage. Copy clips off a phone to a computer or disk before freeing space on the phone; keep originals untouched and edit copies. Keep backups separate from the working project.
- **Evidence**: general and practitioner (set routines described by users; software names deliberately omitted). Backup routines for a one-person project can be simpler; the rule is the reference.
- **Trade-off**: Verification costs minutes per card and storage.
- **Does not hold when**: nothing on the card is irreplaceable.
- **Risk**: Formatting the card before verifying the copy. Safe alternative: verify, then format.

## 11.2 Organise before the first cut, and make relinking easy
- **Principle**: Organising footage first protects against data loss and broken links. (general)
- **Moves**: Use the same folder structure in every project (footage, audio, music, graphics, exports; a subfolder per transition inside footage for seamless edits). Create bins by scene or type (A-roll, B-roll, interviews, audio, music) and mark best takes. Do not move or rename files outside the editing software after import; keep project and cache in stable places. Relinking is simple when sender and receiver keep the same folder structure and file names: copy the files exactly; if an archive option exists it carries the media and avoids relinking; otherwise select the offline clips, relink and point to the folder. Build the sequence at the resolution and frame rate of the main clip so footage is not resampled; mismatched frame rates can stutter. Set timeline resolution and frame rate for the delivery target before editing; a video platform's help page states that uploads should keep the frame rate of the original footage (platform-statement; re-check).
- **Evidence**: general; platform-statement for the frame-rate point. Relink behaviour depends on the editor version.
- **Trade-off**: Rigid structure costs minutes at the start.
- **Does not hold when**: a throwaway sketch.

## 11.3 Review, select, restructure, then cut
- **Principle**: Editing creates meaning through order and juxtaposition, not only through individual shots: the same face next to different images reads differently, even when each was filmed separately. (general)
- **How it works**: Because meaning depends on sequence, structure is decided after the shoot with the material you actually have.
- **Moves**: Watch all the footage; mark the best interview lines; rewrite the structure as cards on paper; then cut. If an empty timeline blocks you, place any material to start (one practitioner view). Post-production follows a fixed order: copy and check files with a backup; import and organise; rough cut; fine cut and rhythm; then audio, titles and graphics, colour, export, client review. Finish each phase before the next; on small jobs the risk is doing everything at once. Three passes: assembly (main interview or narration in the order of the rewritten structure, then cover cuts with B-roll); fine cut (cut before words and leave a few frames of breath); refinement. Watch the full timeline often and show it to someone who does not know the project.
- **Evidence**: general; the order is a practical sequence, not a standard.
- **Trade-off**: Strict phase order slows tiny jobs.
- **Does not hold when**: a single graphic or a one-clip trim (see 7.1).

## 11.4 Choose the editing approach by the goal
- **Principle**: The approach follows the project. (general)
- **Moves**: Continuity editing (the 180-degree rule, establishing shots, shot-reverse-shot, hidden cuts) suits interviews and corporate work. Juxtaposition and rhythmic cutting suit brand films set to music; cross-cutting shows simultaneous actions in different places; a montage with music condenses process or product footage; visible jump cuts remove pauses and repetition in talking-head video. A first cut is usually too slow. Choose one dominant style per video. J-cut (next audio before picture) and L-cut (previous audio after the cut) make dialogue cuts natural; overuse distracts. Short shots create urgency; long shots allow reaction. Corporate work often needs good correction rather than a heavy grade.
- **Evidence**: general; the classic techniques are historical and matching them to a project is judgement.
- **Trade-off**: Continuity hides the edit; visible cuts add personality but can tire.
- **Does not hold when**: found-footage or experimental forms.

## 11.5 Audio: a fixed mix order, room tone, and listen where viewers listen
- **Principle**: Mix in a fixed order: clean and level the dialogue first, then music that does not cover the voice, then effects and atmospheres, then the final mix. (general)
- **Moves**: Record about a minute of room tone at the location with the microphone in the dialogue position; use it to fill pauses and smooth cuts, because a fully silent track can suggest a fault. Measure the master against the client's delivery limits, not a remembered number; targets differ by platform and broadcast standard and must be looked up in the current text. Listen on cheap headphones and on a phone. Audio can change in the export, so export, then listen to the exported file with headphones for a doubled or echoing voice before publishing (one practitioner testimony; cause not established). Keep the voice clearly above the music.
- **Evidence**: general; practitioner for the export check. See chapter 4 for loudness orientation.
- **Trade-off**: A dry mix sounds flatter than a layered one.
- **Does not hold when**: a music-only piece.
- **Risk**: Publishing straight from the timeline without listening to the export. Safe alternative: export, listen, then publish.

## 11.6 Colour in one line: correct, then grade; primaries, then secondaries
- **Principle**: Correction brings exposure, white balance, contrast and colour matching between cameras to a neutral point; grading then creates the look. (general)
- **Moves**: Primary grading adjusts the whole frame (red, green and blue curves); secondary grading isolates a range of hue, saturation or luminance with masks, windows and keys, with tracking to keep the isolation on a moving subject. Setting white balance in camera distorts less than correcting afterward. The terms are often used as synonyms. For method and scopes see chapter 5.
- **Evidence**: general; tool names differ between software.
- **Trade-off**: A grade adds time for little gain on a quick corporate clip.
- **Does not hold when**: single-clip social work.
- **Risk**: Applying creative LUTs without judgement. Safe alternative: first decide whether the project needs a grade and whether the LUT suits how it was shot.

## 11.7 Documentary: a question, a person or place, a mode
- **Principle**: A documentary is built around one precise question and one real person or place. (general)
- **How it works**: Recognised modes shape every shot: poetic, expository, observational, participatory, reflexive, performative. In expository mode a commentary guides the topic and images illustrate; observational mode uses little or no off-camera voice. Films often mix modes.
- **Moves**: Name the mode before shooting; for each shot note type, duration, camera movement, narrative function, sound and the next cut. Pair the person or place with an interview and supporting images and edit along a story with a beginning, a turn and an ending. Decide before shooting where and how the result will be published. Abstract subjects (a supply chain, a material) become visible through places, processes and end objects; a map or place images show scale and geography; check figures in primary sources. In stories about a community, let residents' own viewpoint carry the narrative before any external voice; consent for minors and vulnerable people needs extra care and case-by-case checking, and image and data rights are regulated (Italy/EU, snapshot 2026-12-04): verify the current text.
- **Evidence**: general; the mode list is a common grouping, not a rule.
- **Trade-off**: A strict mode narrows what the film can do.
- **Does not hold when**: a short branded piece without a research question.

## 11.8 Documentary edit: interviews first, then B-roll with purpose
- **Principle**: Build a three-act structure from the interviews alone, then add B-roll. (general)
- **Moves**: Use B-roll to illustrate strong moments, replace spoken passages, create parallels between people and places, and cover interview cuts. Save a copy of the sequence at each milestone. B-roll must not be filler: film real moments and processes first and avoid obvious images that merely repeat what is said (practitioner). To analyse a reference video note who speaks, who looks, where the camera stands and how editing alternates faces and places; for a partnership between a brand and an organisation, also note how and when the brand appears, since credibility depends on it.
- **Evidence**: general; practitioner for the B-roll point.
- **Trade-off**: Interview-first edits can underuse place.
- **Does not hold when**: a montage with no speech (see 7.2).

## 11.9 Derive versions from the main one
- **Principle**: Edit the most important version first and derive the others, because a frame composed for one format fails in another. (general)
- **Moves**: Edit the master, duplicate the timeline per format, reframe subject and text for vertical, check safe areas and replace on-screen text. Do not simply shrink the picture: vertical needs its own rhythm and duration. Decide the output format before shooting. If a horizontal shot has the subject near the edge, a vertical version may not be possible without losing quality. Keep a clean version without graphics for reuse.
- **Evidence**: general.
- **Trade-off**: Extra timelines multiply feedback work.
- **Does not hold when**: one placement only.

## 11.10 Export once, from the original, then watch the file
- **Principle**: Platforms re-encode uploads, so each extra re-encode adds loss, and the exported file, not the preview, is what viewers get. (platform-statement)
- **Moves**: Export once from the original project with the target platform's preset, as H.264 in an MP4 container at the timeline's resolution and the capture frame rate; a platform upload guide states this with stereo AAC at 48 kHz and publishes bitrate figures, which change with updates, so re-check the current guide before each export. Vertical short video uses 9:16 at 1080x1920 or higher; export at the highest resolution the destination accepts and avoid repeated recompression. A clean, high-quality source matters more than a perfect bitrate; noise and grain compress badly, so reduce them at the source when possible. Check audio, then watch the whole exported file before upload; view the published result on a phone; keep master and project under 3-2-1. Sources disagree on bitrate and frame rate; test one setting and compare.
- Sources disagree: chapter 4.5 advises a high-quality intermediate master with delivery encodes made from it, while the upload-guide advice above is a single export straight from the project. Both avoid stacking lossy re-encodes: keep the master for archive and other targets, and make the platform file from the master or the project in one step, never from another delivery file.
- **Evidence**: platform-statement for the upload guidance; practitioner for the recompression effect (a user test; no official social specification reviewed).
- **Trade-off**: A single export leaves no flexibility; keep the master for other targets (see 4.5).
- **Does not hold when**: delivery to a broadcaster with its own specification.
- **Risk**: Uploading an export that was never watched in full can hide sync or audio errors. Safe alternative: play the whole file first.
