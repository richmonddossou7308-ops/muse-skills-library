# Chapter 53: Accessibility Principles, Input Context and Responsive Choices

## Purpose
The four principles behind the accessibility guideline and a few concrete criteria to check early in prototypes, then how to choose interaction patterns by input and responsive approaches by the kind of change. All figures are a dated snapshot (2026-12-04) taken from the guideline: verify the current text; legal duties are outside this chapter (ch22 gives the European framing). Contrast, focus and markup basics are in ch43.

## 53.1 Four principles and a few concrete criteria
**Principle.** Web accessibility rests on four principles: perceivable, operable, understandable and robust.
**How it works.** Perceivable: text alternatives, captions, adaptable layouts, sufficient contrast. Operable: everything works by keyboard, with enough time and no flashing content. Understandable: readable language, predictable behaviour, help to avoid and correct errors. Robust: works with current and future tools, including assistive technology. The current guideline version (2.2, recommendation of October 2023) adds concrete criteria, for example a minimum target size of 24 by 24 CSS pixels, focus that is not hidden by elements such as sticky banners, and an alternative to dragging actions.
**Moves.**
- Check these criteria in prototypes early: size targets, keep the focused element visible under sticky bars, offer a non-drag alternative for every drag interaction.
- At every width check text legibility and tap-target size; keep hierarchy the same at all widths.
- Recalculate dark-mode pairs as their own set instead of inverting: perceived contrast does not mirror cleanly. Re-check each text and control pair against the same thresholds.
- Check text contrast against the real colour behind it; over photos add a semi-transparent dark overlay and measure after it is applied, not on the raw photo (ch35 for translucent surfaces).
**Evidence.** primary-source (principles and criteria); general (dark-mode recheck, overlay).
**Trade-off.** Early checks cost design time and save rework.
**Does not hold when.** A newer version of the guideline changes the criteria: read the current list.

## 53.2 Choose interaction by input, not by screen size
**Principle.** Choose interaction patterns by input capability and context, not by screen size: large screens may be touch devices and small screens may use a mouse.
**How it works.** Hover and pointer features should be detected by capability; a pattern tied to a breakpoint misfires on hybrid devices.
**Moves.**
- On touch contexts use larger targets and place primary actions within thumb reach; on pointer contexts expanded menus, hover and shortcuts can work.
- Never make information available only on hover.
- Choose the product form from the context of use (who the user is, where, how much time), not from the technology; describe the setting before choosing screens or platform (ch35).
**Evidence.** platform-statement (capability detection); general (context first). Exact target sizes follow each platform's guidelines: check them for the platform you target.
**Trade-off.** Capability detection adds testing across device types.
**Does not hold when.** The environment is fixed and known, such as a kiosk with one input.

## 53.3 Responsive approach by kind of change
**Principle.** Choose the responsive approach by the kind of change: fluid layouts while they are enough, breakpoints or variants when the structure changes, and never draw every device.
**How it works.** Responsive layouts should not force horizontal scrolling and should use relative units and flexible widths, not fixed pixel widths tied to devices. Every extra version is one more place to update, so compare approaches by maintenance cost.
**Moves.**
- Design for the mobile range first, then add a breakpoint only where the layout breaks (for example where white space becomes excessive); the structure changes, for example, when a horizontal menu turns into a dropdown.
- Do not hide content only because it does not fit a small screen; keep text blocks readable (ch54.4).
- Link a variant to a variable only where a mode change should switch structure automatically (ch47).
**Evidence.** platform-statement (relative units, content-driven breakpoints); general (maintenance-cost criterion; no universal threshold).
**Trade-off.** Fewer variants are cheaper to maintain and tolerate less structural change.
**Does not hold when.** A fixed-size output is required, such as a print or an in-store display.

## Checklist
- [ ] Four principles used as a review frame; current criteria read.
- [ ] Targets, focus visibility and a non-drag path checked in the prototype.
- [ ] Dark pairs and text over images measured.
- [ ] No hover-only information; patterns chosen by input.
- [ ] Breakpoints only where content breaks.

## Connects To
ch22 (colour, EAA), ch35 (context of use), ch43 (contrast, focus, markup), ch47 (variables, variants), ch52 (motion).
