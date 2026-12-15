# Chapter 45: Conversational, Voice and Prompt Interfaces

## Purpose
Text-first interfaces change who holds control: the person describes an outcome and the system decides how. This chapter covers prompt-based interfaces, chatbots, voice assistants and telephone menus. Evidence here is mostly practitioner guidance and a few research summaries; treat it as design guidance to test in your own product. Wording basics are in ch44; oversight of automation is in ch31.

## 45.1 Prompt-based interfaces reverse the menu
**Principle.** In a prompt-based interface the user describes the outcome and the system decides how, which reverses the control of a classic menu. Users then struggle with writing, errors are hard to spot, and iteration is poorly supported.
**How it works.** A blank text box hides what is possible and asks the user to author the request before getting any value.
**Moves.**
- Offer example requests to click, starting templates and guided inputs (fields, selections) instead of a blank page.
- Show a preview of the result and make correction easy.
- Aim for a useful first result within minutes.
**Evidence.** practitioner (from a usability-research summary of conversational interfaces; a strong claim in the same source about population skills was not verified and is not used).
**Trade-off.** Templates narrow the visible range of what is possible; keep a free-text route.
**Does not hold when.** Users are expert and prefer typing; keep shortcuts for them.

## 45.2 Chatbots: say what it is, what it does, and always offer an exit
**Principle.** A chatbot should say it is a bot, state its tasks clearly and avoid false expectations, so people ask simpler, more direct questions. People prefer a bot that admits it did not understand over one that answers confidently and wrongly.
**How it works.** Honest scope lowers the number of failed turns; an exit at every step keeps a failed turn from becoming a lost customer.
**Moves.**
- Declare that the person is talking to a bot and list the tasks it can do; keep it to simple tasks. A name and a personal touch are fine; claiming to be a person is not.
- Offer clickable options alongside free text, for example "check an order, make a return, or talk to a person".
- When the bot does not understand, say so and offer a route to a person or another channel at each step. Do not make the person restart from the beginning.
- Welcome message: say what the bot is, what it can do and how to reach a human, with a short first step and two or three clickable shortcuts. Place concrete examples at the moment the person chooses a task. Test the welcome with a few people who read only the first message and say what they think they can ask.
**Evidence.** practitioner (one research organisation's chatbot guidance, not a measured result); vendor-benchmark (a vendor summary of an academic study, no figures, not read directly).
**Trade-off.** Declaring the limits can lower the apparent power of the bot; it also lowers wrong answers.
**Risk.** A bot that answers wrongly with confidence and offers no exit destroys trust. Safe alternative: admit the gap and hand over.
**Sources disagree:** one source says the bot's functions should be shown early, another says long examples in the welcome are skipped and should move to the task. Keep the welcome short and move examples to the task step, then test it.
**Does not hold when.** The bot handles a single closed task where a form would do better.

## 45.3 Voice interfaces: recovery is part of the dialogue
**Principle.** In voice the user cannot re-read, so recovery must be built into the dialogue: rephrase, give examples and offer a way out.
**How it works.** Repeating the same sentence after a failure repeats the failure.
**Moves.**
- After a "not understood", rephrase the question with different words rather than repeating it.
- On a second failure, offer options or example phrases that show what to say.
- After two errors close gracefully and offer another way to finish the task; never let errors run past three in a row.
- For silence, rephrase rather than "I did not hear you". For system faults, explain without technical detail and propose a next step.
**Evidence.** platform-statement (guidance for voice assistants).
**Trade-off.** More recovery branches mean more dialogue to write and test.
**Does not hold when.** Applied unchanged to telephone menus: the guidance targets voice assistants, so adapt it with care.

## 45.4 Telephone menus
**Principle.** Telephone menus are short and give one piece of information at a time so the caller can follow.
**How it works.** Spoken options are held in memory, not on a page.
**Moves.**
- Use short sentences and put the number after the option ("for your balance, press 1").
- Offer few options per menu, always keep a route to a human operator, and confirm what the system understood before acting.
- Test menus with real callers.
**Evidence.** general (the maximum number of options per menu was not verified in a source).
**Trade-off.** Fewer options per menu means more menu levels; test the depth.
**Does not hold when.** The caller base is so experienced that a direct code entry is faster; keep it as an optional shortcut.

## Checklist
- [ ] Prompt box has examples, templates and a preview.
- [ ] The bot says it is a bot, lists tasks, offers clickable options.
- [ ] Every failure has an exit to a person; no restart from zero.
- [ ] Voice dialogue rephrases, gives examples, closes after two errors.
- [ ] Phone menu: few options, number after the option, human route.

## Connects To
ch31 (automation and human control), ch39 (companion-style AI), ch44 (wording), ch40 (generating with AI tools).
