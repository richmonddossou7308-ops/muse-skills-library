---
name: claude-collider
description: Use when live coding music with SuperCollider via ClaudeCollider MCP server.
---

# SuperCollider Live Coding with ClaudeCollider

This skill enables live music synthesis using SuperCollider via the ClaudeCollider MCP server.

## Related Skills

- **Always load `/songwriting`** when composing or improving musical parts (bass lines, chords, melodies, drums). It contains music theory principles and genre conventions that produce better-sounding patterns.
- Use `/play-tape` to play a tape file.
- Use `/record-tape` to save a session as a replayable tape.
- Use `/arrange-tape` to compose an arrangement for a tape.

## Quick Reference

1. **Pitch drums with `\tune`** — drums ignore `\freq`, `\degree` and `\midinote`, so they sound right with no pitch keys at all
2. **Use Pdef for rhythms** — patterns that repeat
3. **Use Ndef for continuous** — pads, drones, textures
4. **Symbols not strings** — `\kick` not `"kick"`
5. **Semicolons between statements** — no trailing semicolon
6. **NEVER Synth() inside Ndef** — causes infinite spawning

## Composition Rules

1. **Melodies use CCMotif + CCPhrase** — never a flat pitch Pseq longer than 8 steps. Motifs are 2–6 notes; phrases are 1–4 bars. See [songwriting/melody.md](../songwriting/melody.md).
2. **Songwriting files by part** — bass → `bass.md`, chords/stabs/pads → `chords.md`, melody/hook/lead → `melody.md`, drums → `rhythm.md`, breaks → `breakbeats.md`.
3. **Song structure uses CCArrangement** — see [patterns.md](patterns.md).

## Reference Docs

- [ClaudeCollider README](../../../ClaudeCollider/README.md) — Full ~cc API reference with usage examples
- [synths.md](synths.md) — All prebuilt synths with type, description, and key params
- [songwriting/melody.md](../songwriting/melody.md) — CCMotif, CCPhrase, CCMelody
- [patterns.md](patterns.md) — CCArrangement, CCBreakbeat

## Bundled references (read the one that matches the task)

## Tape workflow (bundled references)

A tape is a single `.scd` file capturing a musical idea: header docs (tempo, key, elements, effects, arrangement overview), definitions (Pdefs/Ndefs/effects/routing, defined but not played), and an optional `CCArrangement` orchestrating sections. Playback is arrangement mode when the tape defines `~arrangement`, otherwise jam mode (all elements at once). Read the matching reference before acting:

- `references/arrange-tape.md` — arrange tape
  - Arrange Tape
  - What is an arrangement?
  - Process
  - Step 1: Understand the tape
  - Step 2: Plan the arrangement with the user
  - Step 3: Write the arrangement
  - Step 4: Update the tape's header comment
  - Arrangement (<total bars> bars, ~<duration>)
- `references/play-tape.md` — play tape
  - Play Tape
  - When to use
  - What's in a tape
  - Process
  - Step 1: Read the tape
  - Step 2: Ask the user how they want to play
  - Step 3: Load the tape
  - Step 4: Play
- `references/record-tape.md` — record tape
  - Record Tape
  - What is a tape?
  - Recording process
  - Step 1: Gather session state
  - Step 2: Write the tape
  - <Title>
  - Chord Progression
  - Elements

## MCP tools

| Tool | Role |
|---|---|
| `cc_execute` | Execute SuperCollider code (auto-boots) |
| `cc_status` | Status, routing, synths, effects |
| `cc_reboot` | Reboot audio server / list devices |
| `cc_control` | Stop/clear, get/set tempo |
| `cc_fx` | Effects: load, params, bypass, sidechain, chain |
| `cc_midi` | MIDI devices, connect, play synth |
| `cc_sample` | Inspect/load/play/free samples |
| `cc_recording` | Start/stop/check recording |
| `cc_output` | Hardware output routing |

## Muse installation note

Source: jeremyruppel/claude-collider (MIT). Text only, with tape skills kept as references; SuperCollider, Node.js and the MCP server are not installed here.
