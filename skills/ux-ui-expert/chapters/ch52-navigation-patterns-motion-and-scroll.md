# Chapter 52: Navigation Patterns, Motion and Scroll Behaviour

## Purpose
How to choose a navigation pattern by the number of destinations, and how to keep motion, carousels and scroll effects from taking control away from people. Menu labels and categories for shops are in ch49, bottom-bar fixes in ch34, accessibility rules for motion and keyboard in ch43 and ch53.

## 52.1 Navigation patterns trade priority against findability
**Principle.** Every navigation pattern trades content priority against how easy navigation is to find and use, so the choice depends on how many destinations there are.
**How it works.** A top bar fits only a few items. A persistent bottom tab bar works with about five destinations or fewer and shows the current location. A hamburger menu holds many options but hides the current location and usually needs two taps. A navigation hub that lists everything on the home screen wastes space but suits apps built around single tasks.
**Moves.**
- Count destinations first, then pick the pattern; on mobile keep up to about four main links visible, and avoid hidden navigation on desktop where space exists.
- Follow each platform's placement convention (tab bars sit at the bottom on some platforms and the top on others).
- Plan information architecture before layout: group content as users expect (test groupings with card sorting), keep hierarchies shallow (guidance suggests fewer than about five levels), keep mobile menus under about ten clear entries, and check each page by asking which question it answers and where the visitor goes next.
**Evidence.** primary-source (patterns and the hidden-navigation finding, from one usability study of lower use and lower content discoverability: test on your own product); general (levels and entry counts, guidance not thresholds).
**Trade-off.** Visible navigation costs space; hidden navigation costs discoverability.
**Risk.** A hamburger menu as the only navigation hides options. Safe alternative: show the main destinations and keep secondary items in the menu.
**Does not hold when.** The product has one task and few screens; a hub or no menu may be enough.

## 52.2 Motion should guide, and respect the reader
**Principle.** Motion should guide attention, and it must respect the user's reduced-motion preference.
**How it works.** Large motion (scaling or panning big objects) can cause discomfort for people with vestibular disorders; the reduced-motion setting tells the page to tone it down. Slow or layered entrance animations make a site feel slower.
**Moves.**
- Honour the reduced-motion media query; replace scaling and panning with a gentler change such as a fade for users who asked for less.
- Keep entrance animations short and not stacked; limit delays; do not combine several effects on one element; animate content above the fold with care, since it can delay the main message.
- Carousels must be operable by keyboard, announce changes to screen readers and let users pause the rotation. Avoid fast autoplay, give visible controls with accessible names, and keep content readable from the first slide alone. On a homepage a single clear image often carries the message better.
**Evidence.** primary-source (reduced motion, carousel accessibility); general (animation timing, heuristic).
**Trade-off.** Less motion means less delight; reserve it for meaning (ch51.3).
**Does not hold when.** Motion is the content and an equivalent static version exists.

## 52.3 Scroll effects that take control
**Principle.** An effect that takes over scrolling makes it hard to skip ahead, which harms navigation and accessibility.
**How it works.** Scroll-driven storytelling is justified only where it helps tell a story. Critics point to mismatches between continuous scrolling and discrete steps, unclear length, scroll-jacking that takes control from the reader, and no way to replay animations.
**Moves.**
- Keep native scrolling on long pages, and offer a static or user-paced version of any scroll-driven story, plus previous and next controls.
- Prototype scroll effects only where they carry the narrative; state that the real effect is built in code, and ask the developer to confirm feasibility before promising it.
**Evidence.** practitioner (one practitioner's critique; the format still has supporters); general (native scrolling).
**Trade-off.** Controlled sequences give authors pacing and take it from readers.
**Risk.** Locking or hijacking scroll to force a sequence. Safe alternative: a static or user-paced version of the same content.
**Does not hold when.** A short, optional effect leaves all content reachable.

## Checklist
- [ ] Destinations counted before choosing the pattern; current location visible.
- [ ] Hierarchy shallow; menu entries few.
- [ ] Reduced-motion version exists; entrance animations short.
- [ ] Carousel pausable, keyboard-operable.
- [ ] Native scrolling kept.

## Connects To
ch34 (navigation fixes), ch43 (focus, markup), ch49 (shop navigation), ch51 (microinteractions), ch53 (input context).
