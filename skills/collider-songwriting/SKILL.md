---
name: collider-songwriting
description: Music theory and songwriting reference for composing better patterns, melodies, bass lines, and chord voicings in SuperCollider.
---

# Songwriting Reference

Load this skill when composing or improving individual musical parts. Read the relevant topic file for the part you're writing:

- **bass.md** — Bass line theory, patterns, genre conventions
- **breakbeats.md** — CCBreakbeat slicing, rearrangement, genre applications
- **chords.md** — Voicing, voice leading, progressions, extensions
- **melody.md** — Contour, motif, phrasing, tension/resolution
- **rhythm.md** — Drum patterns, swing, ghost notes, genre grooves
- **scales.md** — Scales, modes, when to use each, SC usage

## Universal Principles

These apply to every part, every genre, every session.

### 1. Repetition with variation
The #1 rule of music. Repeat a phrase, then change one thing — a note, a rhythm, an octave, a rest. Listeners need patterns to latch onto and surprises to stay engaged.

### 2. Space is musical
Use `Rest()` liberally. Don't fill every subdivision. The silence between notes defines the groove as much as the notes themselves.

### 3. Register separation
Keep parts in their own frequency range so they don't fight:
- Bass: octave 2–3
- Chords/pads: octave 3–4
- Melody/leads: octave 4–5

### 4. Complementary rhythms
If one part is on the beat, another should syncopate. If the kick is steady, the bass should move around it. Parts that hit at the same time collapse into mush.

### 5. Contrast
If one section is dense, the next should be sparse. If one part is staccato, pair it with something sustained. Contrast creates structure.

### 6. No axis progressions
Never use Am-F-C-G (I-V-vi-IV) or any rotation. Use more interesting harmony — modal interchange, chromatic mediants, suspended chords, minor progressions with color.

## Bundled references (read the one that matches the task)

- `references/bass.md`
  - Bass Lines
  - Beyond Root Notes
  - Root-5th alternation
  - Octave jumps for energy
  - Approach notes
  - Passing tones
- `references/breakbeats.md`
  - Breakbeats
  - CCBreakbeat Basics
  - Slice count choices
  - Rearrangement Techniques
  - Swap halves
  - Stutter
- `references/chords.md`
  - Chord Voicing & Progressions
  - Voicing Rules
  - No 3rds below C3 (MIDI 48)
  - Pad voicing — open and spread
  - Keys/stabs — close voicing OK
  - Drop-2 voicing
- `references/melody.md`
  - Melody & Lead Lines
  - Rule: Use CCMotif and CCPhrase
  - CCMotif — Transformable Melodic Fragment
  - CCPhrase — Motif Development Sequencer
  - CCMelody — Common Structures
  - Call and response
- `references/rhythm.md`
  - Drums & Rhythm
  - Velocity and Dynamics
  - Mechanical vs humanized
  - Accent principle
  - Swing and Shuffle
  - Ghost Notes
- `references/scales.md`
  - Scales & Modes
  - Common Scales
  - Using Scales in Pbind
  - Chord Tones vs Tension Notes
  - Chromatic Approach Notes
  - Mode Selection Guide

## Muse installation note

Source: jeremyruppel/claude-collider songwriting skill (MIT). Text and topic references only.
