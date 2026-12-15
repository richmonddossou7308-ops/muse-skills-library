---
name: realtime-voice-agent
description: >-
  Build a low-latency speech-to-speech conversational voice agent with barge-in, natural turn-taking a
  nd mid-call tool calls. Use when asked for a voice agent, voice bot, phone agent, Pipecat, LiveKit A
  gents or OpenAI Realtime. Not for one-shot text-to-speech voiceover files or batch transcription of 
  recordings.
---

# Realtime Voice Agent (Pipecat / LiveKit)

## When to use this skill
- Use when live two-way spoken conversation must respond in well under a second.
- Use when barge-in: user talks over the agent and it stops and listens.
- Use when mid-call function tools, telephony (Twilio/Daily/SIP) or WebRTC room wiring.
- Use when choosing cascaded STT-LLM-TTS versus a single speech-to-speech model.

## When NOT to use this skill
- Not for one-shot TTS or voiceover file - use a plain TTS skill.
- Not for batch transcription - use Whisper/Deepgram directly.
- Not for text-only chat agent with no audio.

## Source and freshness
- Source: sebduffy-prog/SebDuffy skills/voice-agents/realtime-voice-agent/SKILL.md (updated 2026-07-10).
- Recovered text-only via browser reading after clone risk-control block; condensed faithfully, not a verbatim copy.
- Provider models, prices, endpoints and licences are volatile: verify in live official docs before spending or shipping.
- Never hardcode secrets; use environment variables. No automatic installer is part of this skill.

## Workflow
1. Require Python 3.10+ in a venv; Pipecat and LiveKit drop 3.9. Keys live in .env, never in code.
2. Choose topology: cascaded STT to LLM to TTS (swappable, transcripts, ~800ms-1.5s) versus speech-to-speech realtime model (~300-500ms, pricier, less introspectable).
3. Use only streaming STT/TTS services; batch services add seconds and kill the illusion.
4. Pipecat path: pipeline transport.input, STT, user aggregator, LLM, TTS, transport.output, assistant aggregator; Silero VAD on the transport and allow_interruptions=True drive barge-in.
5. LiveKit path: AgentSession with STT/LLM/TTS/VAD plus a semantic turn detector; barge-in is VAD-triggered by default.
6. Register mid-call tools with explicit schemas; run them without blocking the audio stream and speak a short acknowledgement if latency exceeds ~300ms.
7. Prompt for one or two short spoken sentences and stream tokens so TTS starts on the first clause.
8. Match audio sample rates: phone is 8kHz mu-law, browser is 48kHz; verify resampling instead of assuming defaults.
9. Verify: syntax parse, imports and keys, live hello under ~1.2s cascaded or ~0.5s S2S, barge-in stops within ~200-400ms, mid-sentence pause does not trigger a false turn, tool call result is spoken.

## Example
- Ask 'check my order 42' mid-call: the agent calls check_order, speaks the status, and stops immediately when the user interrupts with a correction.
- Deliverable includes the output artifact plus a manifest: source inputs, model/settings, cost or runtime, and QA notes.

## Success criteria
- Output matches the brief and was checked by a human on representative samples, not only by tool success status.
- Cost, duration/resolution or latency stayed inside the approved budget, or overruns were approved before spending.
- Rights, consent and synthetic-media disclosure are documented where people, voices or likenesses are involved.
- The job is reproducible from the manifest: inputs, model/version, settings and prompts are recorded.
- Failures are reported honestly with the stage that failed; no silent substitution of a different tool or quality.

## Pitfalls
- Python 3.9 venv that cannot install the frameworks.
- VAD so aggressive the bot interrupts itself or the user.
- Long monologue replies that feel laggy.
- Realtime model IDs drifting - pin versions and re-verify names.
- S2S audio billing surprises at high call volume.

## Handoff
- Report what was produced, where it is, measured specs, cost/runtime, QA performed and remaining risks.
- If a required account, key, GPU or consent is missing, stop and name the exact blocker instead of inventing a workaround.

## Pre-flight checklist
- Brief restated in one sentence, with format, duration/resolution or latency target and deadline.
- Inputs inventoried with rights/consent status; missing or unlicensed inputs named before any generation.
- Account, key, GPU or local runtime verified present without printing secret values.
- Current model names, pricing and licence rechecked in live official documentation.
- Budget cap and maximum number of paid attempts agreed before the first paid call.
- Proof/audition step defined: smallest cheap test that can fail the approach early.
- Output path, naming and manifest location decided before rendering or running.

## QA checklist
- Human checked representative samples at final size, speed and listening/viewing conditions.
- Start, middle and end inspected; joins, cuts and transitions inspected separately.
- Text, names, numbers and dates proofread character by character where they appear or are spoken.
- Loudness, duration, resolution, frame rate or latency measured, not assumed from settings.
- Artefacts checked: identity drift, hands/faces, flicker, clipped audio, duplicated or missing chunks.
- Synthetic-media disclosure and consent records attached where a person, voice or likeness is involved.
- Manifest complete enough for another agent to reproduce or debug the job without asking questions.
- Remaining defects listed honestly with severity instead of being hidden behind a success claim.
