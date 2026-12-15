# Chapter 51: Cognitive Load, Deceptive Patterns, Microinteractions and Interaction Cues

## Purpose
Four small review lenses for any screen: how much effort the interface adds, whether a flow steers people against their interest, whether each small response has a purpose, and whether clickable things still look clickable. Behavioural psychology of engagement is in ch20, retention ethics in ch39, states and feedback in ch18.

## 51.1 Intrinsic and extraneous load
**Principle.** Cognitive load has two parts. Intrinsic load is the effort of learning content that is new; it cannot be removed when people come to learn. Extraneous load is processing that uses mental resources without helping understanding, and it should be minimised.
**How it works.** The interface should carry the effort the content requires and nothing more.
**Moves.**
- Review a screen in two passes: what effort does the task itself demand, and what effort does the interface add?
- Reduce extraneous load in three ways: remove visual clutter (redundant links, irrelevant images, decorative type with no meaning), rely on mental models people already have (familiar labels and layouts), and offload work from the user (show images, reuse data already entered, set sensible defaults).
**Evidence.** primary-source.
**Trade-off.** Familiar patterns lower load and lower distinctiveness (ch19).
**Does not hold when.** The effort is the point, as in a learning product where struggle is the content (ch31).

## 51.2 Deceptive patterns and the leave-as-easily test
**Principle.** Deceptive (dark) patterns push people toward actions they would not otherwise choose. A published catalogue lists about eighteen types, among them hidden costs, pre-selected options, false urgency, confirmshaming, nagging and making comparison difficult.
**How it works.** The pattern works through the interface, not through a better offer, so it is judged by what the person can understand and undo.
**Moves.**
- Check any flow against the catalogue, then ask: could the person understand what is happening and leave as easily as they entered? If not, the flow carries risk.
- Review pre-selected boxes, costs revealed late and exit paths with that question.
**Evidence.** primary-source (catalogue; its count and categories change and it is not a legal finding). The consumer-protection position on such patterns in Italy and the EU is a dated, evolving area: verify the current text.
**Trade-off.** Removing a pattern can lower a short-term metric; judge by cancellations, complaints and refunds too (ch39).
**Risk.** Making cancellation much harder than sign-up. Safe alternative: a cancellation path with about as many steps as sign-up (ch38).
**Does not hold when.** A default is genuinely in the user's interest and easy to change; then say so on the screen.

## 51.3 Microinteractions: a trigger and a response with a purpose
**Principle.** A microinteraction is a trigger paired with feedback. The trigger is a user action, or a system change that meets set conditions; the feedback is a targeted reaction, often a subtle visual change.
**How it works.** Static elements and multi-step flows are not microinteractions. Each one needs a purpose: show system status, help prevent an error, or reflect the brand's tone.
**Moves.**
- Use undo, real-time validation and progress indicators where they prevent or explain a problem.
- Keep animations short and subtle so they draw attention without distracting; do not animate everything in a prototype, because decorative motion adds noise and slows testing.
- For each microinteraction ask what error it prevents or which doubt it resolves; imagine removing it to see what is lost (ch37, ch52).
**Evidence.** primary-source (definition and purposes).
**Trade-off.** Polish costs build time; spend it where a doubt is real.
**Does not hold when.** The motion is the product itself (a game, a creative tool).

## 51.4 Keep interactive things looking interactive
**Principle.** Removing shadows and gradients can make clickable items harder to recognise, because their visual cues disappear.
**How it works.** A flat style may drop the 3D effect, but shape and a subtle edge or fill are what say "press me".
**Moves.**
- Keep the rectangular shape of buttons plus a subtle border or fill; test that people find the controls.
- Add a visible text label next to each icon, not only a hover label: only a few icons have a universal meaning. If a simple icon cannot be drawn in about five seconds it will probably not communicate; check that it means the same in the target culture, and pair colour with text.
- Soft shadows (small vertical offset, wide blur, dark colour at low opacity) read as more natural than default hard dark ones; save one as a style so all cards match, and check it against the real background. A few named elevation levels beat ad hoc shadows (ch54.3).
**Evidence.** practitioner (cues, icon heuristic); general (shadow taste). Applies to interfaces, not posters.
**Trade-off.** More cues add visual weight; keep them light.
**Risk.** Stripping every cue from buttons. Safe alternative: keep a shape and a subtle edge.
**Does not hold when.** Context makes the control obvious and testing shows people find it.

## 51.5 Simplicity moves complexity, it does not hide it
**Principle.** Simplicity means placing complexity where it belongs, not hiding it arbitrarily.
**Moves.**
- Count the visible elements on the main screen and how many the task needs; check one primary action is clearly most prominent; note what was hidden and where it went.
- Choose the input method to suit the people who use the product, then remove everything not needed. If a feature depends on a device such as a camera, say what the user must do and, if true, that processing happens on the device (check against current privacy rules).
**Evidence.** general.
**Trade-off.** Hidden elements reduce discoverability (ch52.1).
**Risk.** A feature that requires a webcam or microphone excludes some users. Safe alternative: another input path for the same task.
**Does not hold when.** The product is a single-task tool with one control.

## Checklist
- [ ] Intrinsic effort kept, extraneous effort removed or offloaded.
- [ ] Flow passes the leave-as-easily test; no pre-selected costs.
- [ ] Each microinteraction has a trigger, a feedback and a purpose.
- [ ] Buttons keep shape and edge; icons have visible labels.
- [ ] One primary action; hidden items accounted for.

## Connects To
ch18 (states, feedback), ch19 (conventions), ch20 (psychology), ch31 (automation), ch35 (signals), ch37 (premium feel), ch38 (cancellation), ch39 (ethics), ch52 (navigation, motion).
