# Chapter 7: Edit Workflow, Assembly and Project Hygiene

## Purpose
SKILL.md section 13 gives the build order. This chapter adds how an edit is assembled in passes, how to place and trim material, what protects a project from loss, and how to make the setup repeatable so each video removes decisions rather than adding them. Evidence labels: primary-source, platform-statement, vendor-benchmark, practitioner, general. Menu names, shortcuts and defaults vary by editor and version; verify them.

## 7.1 A repeatable sequence: structure before detail
- **Principle**: A repeatable edit follows a fixed sequence in which structure comes before detail. (practitioner; two guides agree on the order, it is not a mandatory flow)
- **How it works**: Organise the material, make a rough cut, then a fine cut with B-roll and J/L cuts, lock the picture after feedback, add effects and transitions, then audio and music, colour, and titles and graphics last. Skip the steps you do not need. Select the useful parts of the raw footage before building the sequence, since most of a shoot is discarded: mark in and out points on the source, insert, then reorder and trim.
- **Moves**: Work in passes: first the structure (main speech or story), then coverage (B-roll and inserts), then audio, titles, colour and transitions. For short vertical clips, remove dead air first, then add supporting visuals for context, then polish with captions, cover and brand elements. Use one or two templates and reuse the same transitions and caption style to keep a series consistent. Show the rough cut to someone early, when feedback costs least.
- **Evidence**: practitioner.
- **Trade-off**: Strict passes slow down tiny jobs.
- **Does not hold when**: the piece is a single graphic or a one-clip trim.
- Sources disagree: SKILL.md says to grade early when the look drives creative choices or one LUT spans clips, while the sequence above puts colour and graphics after the picture is locked. Both are used in practice: grade early only when the look is part of the creative decision, and expect to redo graphics and colour if the cut still changes.
- **Risk**: Graphics or colour finished on a cut that is still changing multiply rework. Safe alternative: lock the structure first, then polish.

## 7.2 Cover (B-roll) goes on a finished structure
- **Principle**: Cover shots are placed over a finished main structure, not before it. (practitioner)
- **Moves**: Close the structure of the main speech first, then search the footage for covers, mark in and out, and insert where each cover should begin. Overwrite places a clip over what is there without moving the rest; insert pushes everything after it; replace swaps a portion in place. Place covers on a track above the main one with overwrite so the main timing does not move; use insert only when the main sequence should shift. When a cover sits over speech, keep the voice from the main track and mute the cover's audio.
- **Evidence**: general for the edit modes (names vary between editors); practitioner for track behaviour, which depends on the editor and version.
- **Trade-off**: Overwrite can hide an error under a cover; check beneath.
- **Does not hold when**: the story is built from the pictures first (a montage with no speech).

## 7.3 Remove errors first, then refine rhythm
- **Principle**: Remove obvious errors and dead air first, then refine the rhythm; fine trimming matters most when there are many tracks. (practitioner; complexity threshold is a rule of thumb)
- **Moves**: Cut mistakes and pauses first, then fine-tune timing with the trim tools that adjust both sides of an edit (roll, slip, slide, ripple). A cut that removes a hesitation often leaves a visible jump; hide it with a B-roll cover or a light zoom.
- **Evidence**: practitioner. Simple edits with one video and one audio track need little trimming.
- **Trade-off**: Heavy trimming can erase natural breath.
- **Does not hold when**: a deliberate pause is part of the delivery (see SKILL.md section 4).

## 7.4 Hard cuts, handles and rhythm
- **Principle**: Hard cuts are the default and transitions are used only when place or time changes; dynamic content is cut often, while slower formats such as interviews need longer shots. (general; consistent with SKILL.md section 9)
- **Moves**: Start with straight cuts; add a transition only for a change of place or time. A transition needs extra frames beyond each cut (handles); without them the editor cannot build it, so check both clips have handles, trim the clip or skip the transition. Use a dissolve only for a jump in time or place and keep transitions short.
- **Evidence**: general and practitioner. The right rhythm depends on content and audience; no figures are given here, and typical defaults vary by version.
- **Trade-off**: Fewer transitions can feel plain; compensate with sound and framing.
- **Does not hold when**: a stylised piece builds its identity on transitions (see SKILL.md section 9, motivated transitions).

## 7.5 Frame rate, then media
- **Principle**: Decide the timeline frame rate before the first footage is imported, because the project keeps it afterwards; the editor stores references to media files, not the media itself. (practitioner)
- **Moves**: Use the frame rate planned in pre-production, which usually matches the delivery format; for web video decide from the platform where it will be published. If a clip has a different frame rate, interpret the clip to the project rather than changing the project for it. Keep one folder per project with subfolders by type (footage, music, sound effects, images), keep media off the system disk, and create bins for each shooting day, audio and music before the first import. Moving or renaming files outside the editor makes clips offline.
- **Evidence**: practitioner. Newer versions allow timelines with different frame rates in one project; check your version. Defaults and ceilings given in guides are unverified.
- **Trade-off**: Strict folder discipline costs minutes at the start and saves hours later.
- **Does not hold when**: a throwaway sketch with one clip.

## 7.6 Protect the project
- **Principle**: Automatic saving overwrites the latest version, so project backups should be enabled from the start. A project file holds the structure of an edit (timelines, bins, settings) but not the media, so it cannot restore the media on its own. (practitioner)
- **Moves**: Turn on automatic project backups as soon as the project is created, with an interval you choose; backups are snapshots of earlier states created only when there are changes. Also export a project file regularly as a second copy and keep copies on external or cloud storage, not only in the editor's own database, because backups on the same system fail together with it. Make a working copy of the timeline before any operation that cannot be undone (for example flattening a multicam clip), and name versions clearly. When a received project shows offline clips, relink the media. The project database is an organisational container and must not be changed by hand: group projects into folders inside a library, and do not move or rename database folders outside the editor. A local database suits a single freelancer; a server database suits teams or central backups.
- **Evidence**: practitioner; backups may be off by default and menu locations change; the daily-export habit is one editor's testimony.
- **Trade-off**: More copies mean more to keep in order.
- **Does not hold when**: nothing in the project is irreplaceable.

## 7.7 Archive correctly
- **Principle**: A full project archive contains the project and the media it uses, but copies only what the editor can find, so offline media must be resolved first. (practitioner)
- **Moves**: Create the archive on a disk separate from the media after fixing offline clips. Optionally remove unused clips, or use media management with a short handle around each used clip. After creating it, restore the archive under a temporary name and check nothing is offline before deleting the originals. Unused media left out of the archive is lost.
- **Evidence**: practitioner; archive formats and options differ between sources and versions, verify what yours produces.
- **Trade-off**: Trimming media saves space but removes re-edit room.
- **Does not hold when**: the client keeps the camera originals.
- **Risk**: Deleting originals before testing a restore. Safe alternative: restore under a temporary name first.

## 7.8 Copying attributes in bulk
- **Principle**: Before applying a bulk attribute copy, test it on one clip and check the result. (general)
- **Moves**: Copy the source clip (confirm it is actually copied), select the destination clips, paste attributes, tick only the properties needed (transform, crop, speed, blend mode, stabilisation, effects). Apply to one clip, check, then apply to all. If a shortcut is not assigned by default, assign it in the keyboard settings.
- **Evidence**: general. Sources disagree on whether keyframes are copied (unverified); test before relying on it.
- **Trade-off**: Testing adds a step; failure on fifty clips costs more.
- **Does not hold when**: you can undo cleanly and the batch is small.

## 7.9 A template project and a final checklist
- **Principle**: A repeatable setup removes repeated decisions from each video: a template project, standard names and folders, and a final checklist. (general; practical additions, adapt to your tools)
- **Moves**: Keep a template project with tracks, subtitles and graphics already set up. Use the same naming and folder pattern for every video. Finish with a checklist: levelled audio, subtitles, format, thumbnail, title.
- **Evidence**: general.
- **Trade-off**: A template can lock in habits that no longer suit a project.
- **Does not hold when**: each project has radically different needs.

## 7.10 Pick the editing mode by the task: fast assembly or precise control
- **Principle**: Some editors offer two working modes over the same project: a fast-assembly mode and a precise multi-track mode. Choose the mode by the task, not by habit. (practitioner)
- **How it works**: Fast assembly suits the structure pass of 7.1: rough cuts, vertical clips, first assemblies where speed matters. The precise mode suits several tracks, fine trimming (7.3), effects and multicam. Both modes act on the same timeline and the same media, so moving from one to the other does not rebuild the edit.
- **Moves**: Start in the fast mode to get a rough cut on screen. Switch to the precise mode when the cut needs several tracks, tight trims, effects or multi-camera work. Before the first switch on a real project, test it on a copy of the timeline (see 7.6) and check that the edit, audio levels and effects arrived intact. For the broader choice between in-app and external editors see ch12.
- **Evidence**: practitioner; one editor's workflow, offered as a working rule.
- **Trade-off**: Two modes add a decision and a switch; one mode all the way avoids it but may be slow for simple jobs or cramped for complex ones.
- **Does not hold when**: Your editor has a single mode, or the features of the two modes have converged in newer versions; then the split is only a working rule, not a hard limit.
