# Chapter 2: Brand Voice and Reusable Instructions

## Core Idea
Typing the same context into every chat wastes time and produces uneven results. Put what does not change (who you write for, the voice, the rules, the examples) into **persistent, versioned, per-client instructions**, and keep what changes (the topic, the sources) in the request. Persistent instructions are also a risk surface: they mix data across clients if shared carelessly.

## 2.1 A voice comes from real texts
- **Principle**: Adjectives ("friendly, professional") describe nothing. A voice is derived from real texts the brand or author has already approved.
- **How it works / sequence**: Collect a handful of real samples -> have the assistant analyse them (sentence length, vocabulary, stance, what they avoid) -> write a voice document: role, task, tone, words to avoid, two or three before/after examples -> test with a deliberately bad sentence and see whether the assistant fixes it -> record corrections as new rules.
- **Moves**: One voice document per client or author; one master document read by every content task, so a fix is made once.
- **Evidence**: Practitioner consensus.
- **Trade-off**: A voice built from few samples is narrow; refresh it as the brand moves.
- **Does not hold when**: The brand has no real texts yet; then write a short positioning statement first (`brand-strategy-storytelling`) and treat the voice document as provisional.

## 2.2 Where reusable instructions live
Choose the container by how long the context must last and who may see it.

| Container | Persists | Good for | Watch out |
|---|---|---|---|
| Plain chat | No | One-off questions | Context lost; easy to paste sensitive data |
| Project or workspace with files | Yes, per project | A client's context, voice, personas, editorial plan | Not a shared bucket for several clients; verify what the assistant cites from files |
| Custom assistant (instructions + knowledge files) | Yes | One narrow, repeated task; sharing with a colleague | Sharing links and upload settings can expose data; check data-use settings before loading company material |
| Personal or global instructions | Yes, everywhere | Stable preferences (language, formatting) | Applies to every conversation; keep it short |
| Instruction file in a working folder | Yes, per folder | Agents that read local files: purpose, conventions, where keys live (names, never values) | Update at the end of each session or the next session will not know |
| Reusable skill (procedure with a trigger description) | Yes | A repeatable task with checks | The description decides when it fires; vague descriptions misfire |

- **Evidence**: Practitioner; product names, limits and plans change often, so check the current capabilities of your tool.
- **Rule**: One folder, project or assistant per client, with separate credentials and connectors. Never put one client's data into a skill or assistant used for another.

## 2.3 Instructions in four parts
- **Principle**: Role, need, what to do and how, rules and limits. Write them with the people who will use the tool, then revise after one or two weeks of real feedback.
- **Moves**: Put the rules the assistant must obey as "must / should / must not" and give each a short code or name so it can say which rule a draft would break. Shortcuts such as "q-plan" or "q-check" are conventions written in your own file, not built-in commands.
- **Evidence**: Practitioner.

## 2.4 Business context documents
- Before writing at scale, prepare: company profile (extractable from the site), two to four personas, a content-pillar plan, voice, and an editorial calendar. Write **for the persona**, not for yourself. For a small site, export its text into the knowledge files; for a larger one, link rather than paste. Treat every upload as a data decision (ch07).

## 2.5 Rules in text versus rules in code
- **Principle**: An instruction to a model ("never use long dashes") is followed most of the time; a script that **checks** the draft is followed every time.
- **Moves**: Keep a list of words and phrases to avoid and update it as you spot new tics. Enforce what can be counted with a deterministic check before publishing: banned words, dash style, character limits, emoji count, required image, number of hashtags. Use the model for judgment (tone, clarity), the script for rules.
- **Evidence**: Practitioner for the pattern; **Fact** that a script is deterministic and a prompt is not.
- **Trade-off**: Scripts need a person to write and maintain them.

## 2.6 Skills born from real work
- **Principle**: Do the task once with the assistant, correct it until the result is good, then ask the assistant to turn the procedure into a reusable skill; test it and rerun a scoring rubric after every change; if the score drops, revert.
- **Moves**: Keep few, specific skills (one task each), import them one at a time and adapt them instead of installing generic bundles. The description decides activation, so write it as "use when ..." with the real triggers. Pre-built bundles are read-only; duplicate before editing. Share a skill with colleagues only after it works for you.
- **Evidence**: Practitioner. **Contested**: how many skills to keep; the rule "few and specific" is the common thread.
- **Does not hold when**: The task is done once; just do it.

## 2.7 Memory features
- **Principle**: Built-in memory is useful for style and recurring preferences. It is not a safe place for confidential or client material, and what it stored can be wrong.
- **Moves**: Review and prune stored memory periodically. When moving between assistants, import only what is useful (rules, identity, active projects, preferences) using an extraction prompt, review it, and keep client work in a dedicated project rather than global memory. A full export is an archive, not something to import wholesale.
- **Evidence**: Practitioner.

## 2.8 Keeping the voice human
- **Principle**: Text the model wrote alone is recognisable and performs worse. The value you add is experience, an opinion, concrete data and a point of view.
- **Moves**: Write the opening and closing yourself, add a real example, read the text aloud. Style rules (short sentences, active voice, no cliches, no filler adjectives) help; they do not prove a text passes any detector, and a human should reread.
- **Evidence**: Practitioner. The claim that a style prompt defeats AI detectors is **Unverified**.
- **Contested**: whether to copy another creator's structure. Consensus for client work: take structure, format and hook type, fill with your own material, and compare side by side so no wording is copied.

## Common Mistakes
- Inventing a tone instead of deriving it from real texts.
- One shared assistant or project for several clients.
- Forgetting to record, in the instruction file, where the voice guide lives, so the next session ignores it.
- Relying on a prompt for rules that a script could check.
- Installing a pack of generic skills and never adapting them.
- Letting stored memory accumulate stale or sensitive facts.

## Checklist
- [ ] Voice document derived from real approved samples, tested with a bad sentence
- [ ] One project, assistant or folder per client; credentials separate
- [ ] Instruction file points to the voice guide and names (not values) of keys
- [ ] Banned-phrase list maintained; countable rules enforced by a check
- [ ] Skills have single tasks and trigger-style descriptions
- [ ] Memory reviewed; no confidential data in it

## Connects To
- ch01 (briefs), ch04 (quality gates), ch07 (what may be uploaded where).
- `brand-strategy-storytelling` for positioning and tone substance; `creative-director` for concept and headline; `coding-with-agents` ch07 and ch09 for instruction files, skills, hooks and memory in agent setups; `ai-adoption-in-organizations` ch03 for company knowledge layers.
