# Cheatsheet — UX/UI Research & Design

## Sample Size Quick Reference
| Method | Sample Size |
|---|---|
| Usability testing (per design) | 5 minimum ("magic number five" = ~80-85% of issues); recruit 6-8 for buffer |
| Card sort — moderated | 10-15 |
| Card sort — unmoderated | 20-30+ |
| Any percentage-based claim | n ≥ ~30 (Central Limit Theorem rule of thumb) |

## Small-Sample Quantity Words (pair with raw number always)
| Fraction (of 8) | Word | Fraction (of 20) | Word |
|---|---|---|---|
| 0/8 | None | 0/20 | None |
| 1-3/8 | A few | 1-4/20 | A few |
| 4/8 | Half | 5-8/20 | Several |
| 5-6/8 | Some | 9-11/20 | About half |
| 7/8 | Most | 12-16/20 | Some |
| 8/8 | All | 17-19/20 | Many/Most |
| — | — | 20/20 | All |

## Strategic vs. Tactical Research Map
| | Strategic (= Foundational = Generative) | Tactical (= Evaluative) |
|---|---|---|
| Focus | Big-picture, long-term, exploratory | Implementation, specific design |
| Timing | Before concepts exist | After a prototype/idea exists |
| Sub-types | — | Formative (pre-launch) / Summative (post-launch) |
| Use with leadership | Say "strategic" | Say "tactical" |

## Usability Issue Triage
Ask all three — all "yes" = high priority:
- **Prevalence**: how many users affected?
- **Frequency**: how often does it occur?
- **Severity**: how bad is the impact if it happens?

## Belmont Report — 5 Principles
1. Respect for Persons — autonomy, informed consent, debrief
2. Beneficence — do no harm, maximize benefit
3. Justice — fair distribution of costs/benefits
4. Fidelity and Responsibility — build trust, own repercussions
5. Integrity — honesty and accuracy, never fabricate data

## Manipulation vs. Coercion vs. Persuasion vs. Influence
| | Direction | Timeframe | Ethical? |
|---|---|---|---|
| Manipulation | One-sided, selfish | Short-term | Bad |
| Coercion | Forced | Short-term | Worst (unethical) |
| Persuasion | One-directional | Short-term | Neutral ("something you do") |
| Influence | Mutual, cooperative | Long-term | Best ("something you earn") |

## Goleman's Six Leadership Styles
Good defaults: **Affiliative** (build harmony), **Visionary** (rally around a goal), **Coaching** (develop people), **Democratic** (build consensus).
Situational only: **Coercive/Commanding**, **Pace-Setting**.

## Between-Subjects vs. Within-Subjects
| | Between-Subjects | Within-Subjects |
|---|---|---|
| Each participant sees | 1 condition | All conditions |
| Main risk | Individual differences | Order effects |
| Fix | Random assignment | Counterbalancing (n! orderings; avoid Latin Square) |
| Sample size need | Larger | Smaller |
| Comparison data | No | Yes |

## Card Sort: Open vs. Closed
- **Open**: no predefined categories → use to *build* new IA.
- **Closed**: predefined categories → use to *validate* existing IA.

## Communication Styles (diagonal pairs clash most)
Direct ↔ Considerate | Spirited ↔ Systematic

## UX vs. UI vs. CX
| | Scope | Example fix belongs here if... |
|---|---|---|
| UX | Perceptions/responses from using or anticipating a product | The task flow or interaction is confusing/frustrating |
| UI | Visible layer: visual design, layout, branding | The look, color, or layout is the problem |
| CX | Full journey: compare → buy → support | The gap spans multiple touchpoints (e.g., sales to support handoff) |

## UX Iceberg (bottom-up priority, top-down visibility)
1. Strategy (users, objectives) — base, do first
2. Functional specs / content requirements
3. Interface design (structure, navigation, IA)
4. Visual design — visible tip, ~10% of the work

## 5 UCD Design Principles
1. Design for your target audience
2. Account for the organization's goals
3. Make it easy to learn and use
4. Make it satisfying and pleasant
5. Prioritize the human experience above all

## ROI of UX — Quick Formula
Payback period = fix cost ÷ recovered daily/monthly loss.
Fixing post-development costs ~100x fixing pre/during-development.
Metrics to attach a UX fix to: conversion rate, abandonment/drop-off rate, support-desk call volume, training time, error rate, development time saved.

## Top-3 UX-Relevant Project Failure Causes
1. Badly defined requirements
2. Poor communication among customers, developers, and users
3. Stakeholder politics

## Double Diamond — 4 Phases
| Phase | Direction | Focus |
|---|---|---|
| Discover | Go wide | Problem space: qual + quant data, competitive analysis |
| Define | Go narrow | Synthesize, prioritize, t-shirt size |
| Develop | Go wide | Sketch multiple solution directions |
| Deliver | Go narrow | Test, iterate, cross-functional review, ship |

## Research Project Cycle — 6 Steps
1. Surface knowledge gap
2. Define the question
3. Define the research plan
4. Recruit + guided script
5. Facilitate
6. Synthesize + present

## User Flow Notation
| Symbol | Meaning |
|---|---|
| Circle | Start / end |
| Solid line | Preferred path |
| Dotted line | Alternative path |
| Diamond | Decision point |

## 7+1 Beginner UI Mistakes
1. Unplanned user flow (missing edge cases)
2. Overusing effects (shadows/gradients)
3. Poor spacing
4. Inconsistent components
5. Weak icon system
6. Redundant elements
7. Missing interactive feedback
+ Overdesigned charts (legibility lost)

## 60-30-10 Color Proportion Rule
| Role | Proportion | Purpose |
|---|---|---|
| Dominant | 60% | Neutral/low-saturation base (white/gray, or near-black for dark themes) |
| Secondary | 30% | Supporting color, often from imagery/illustration |
| Accent / focus point | 10% | Reserved for the primary CTA — never reuse it in the other two roles |

Can be reapplied per section as a **micro-palette**, each with its own trio, instead of one global palette for the whole page.

## Color Wheel: Analogous vs. Complementary
| | Position on wheel | Contrast | Best for |
|---|---|---|---|
| Analogous | Adjacent hues | Lower, harmonious | Dominant + secondary pairing |
| Complementary | Opposite hues | Higher | Isolating the 10% accent |

## HSL for Color Variants
Fix **Hue**, vary **Saturation** and **Lightness** → reliable same-family variants (tints for backgrounds, shades for emphasis/hover) without guessing.

## Semantic Color Design Tokens
Name by role, not hue: `--color-accent`, `--color-surface`, `--color-tertiary`. Components reference the role; update the token's value (not each component) when the palette changes.

## Free Color Tools
| Tool | Use |
|---|---|
| Coolors.co | Template or custom palette generation |
| Adobe Color | Analogous/complementary colors from one starting color |
| Tailwind-syntax generator (e.g. uicolors.app) | Full shade scale + ready-to-paste code |
| Browser DevTools | Extract exact colors from a reference site |
| Contrast checker | Verify WCAG 4.5:1 minimum (Ch21) |

## European Accessibility Act (EAA)
Mandatory for private businesses (exempt: micro-enterprises under 10 employees or €2M revenue). Non-compliance fines in Italy: €5,000–€40,000 per violation. ~87M people in Europe have some form of disability. Never convey required information through color alone.

## Semantic Color Convention
| Color | Meaning |
|---|---|
| Blue | Trust |
| Red | Danger / urgency |
| Yellow | Warning |
| Green | Success |

## Minimum Component State Set
Default → Hover → Active/Pressed → Disabled (+ Loading when relevant)
Inputs also need: Focus, Error, sometimes Warning

## Typography Quick Rule
1 typeface is enough. ~6 font sizes max for landing pages/websites; narrower range (rarely >24px) for dense dashboards. Tighten letter-spacing ~-2 to -3% and line-height ~110-120% on large headlines.

## The 9 UI/UX Typography Laws
| # | Law | Rule of thumb |
|---|---|---|
| 1 | Hierarchy | Size/weight/color contrast decides what's read first |
| 2 | Spacing (proximity) | Close = related; far = separate — fix ambiguous grouping with gap, not labels |
| 3 | Line height | Scale down as size goes up: body ~1.4-1.5×, subhead ~1.3×, large heading ~1.1-1.2× |
| 4 | Chunking | Short paragraphs + sub-headers + white space, not one dense block |
| 5 | Serial position effect | Front-load context, middle = support, end = decision/CTA |
| 6 | Font choice/pairing | 1 family default; 2 max with shared x-height/proportions; 3 only if you know why |
| 7 | Line length (measure) | 45-75 characters/line, sweet spot ~60-65 (~600-700px at 16px body) |
| 8 | Alignment | Left-align body text by default; center only for ≤3-4 lines |
| 9 | Contrast (WCAG) | 4.5:1 normal text, 3:1 large text (≥24px regular / ≥18px bold) — check manually |

## UX Writing — 3 C's
Clear (understood on first read) → Concise (fits the space) → Useful (gives a next action). Revise in that order: "Something went wrong" is clear+concise but not useful.

## Widows vs. Orphans
| | Which line | Where it lands | Mnemonic |
|---|---|---|---|
| Widow | Last line of paragraph | Alone at start of next page/column | "Has a past, no future" |
| Orphan | First line of paragraph | Alone at end of previous page/column | "Has a future, no past" |

Baseline fix for long text: `orphans: 2; widows: 2;` + `text-wrap: pretty` (paragraphs) + `text-wrap: balance` (headings); sparing `&nbsp;` or `<span style="white-space:nowrap">` on a heading's last two words for the rest. Matters most in paginated/print/column layouts; in continuous-scroll web it mainly shows up as a stranded last word in a reflowed heading.

## Spacing Rule
Use a base-unit system (4px or 8px multiples) for all spacing values — keeps every measurement evenly divisible and consistent.

## Psychology Mechanisms — Quick Reference
| Mechanism | Effect | Use with caution when... |
|---|---|---|
| Cognitive overload | Too much info at once stresses the brain | Any dense screen |
| Processing fluency | Less/simpler often reads as higher quality | Comparing two working layouts |
| Color psychology | Red=alert, blue/green=calm | Choosing alert vs. background colors |
| Classical conditioning | Sound/haptic cues trigger involuntary checking | Designing notification tones |
| Positive reinforcement | Immediate reward increases repeat behavior | Any "like"/action feedback |
| Intermittent reinforcement | Unpredictable reward = strongest engagement driver | Feed refreshes — highest compulsive-use risk |
| Hedonic adaptation | Static experiences lose appeal over time | Planning content/feature refresh cadence |
| Dopamine-driven design | Reward mechanisms funnel toward "feel good → use more" | Any engagement-optimization decision — check user wellbeing tradeoff |
| Goal gradient effect | Motivation spikes as the perceived finish line nears | Any multi-step flow with a completion-rate problem |
| Peak-end rule | Only the peak moment and the ending are remembered, not the average | Deciding where to invest limited design polish |
| Labor illusion | Visible effort/time increases perceived value of an outcome | Sensitive/high-stakes actions that are technically instant |
| Von Restorff effect | An item that stands out from a uniform set is disproportionately remembered | A list/menu where nothing is differentiated and nothing sticks |
| Choice overload | Too many simultaneous options causes anxiety/decision paralysis | Navigation/menus dumping every option at once |

## Research Buy-In (MVR)
Interview sceptic > name live metric > mine analytics/support/reviews > one narrow test on biggest drop-off > insight first, video as proof > ask for the next study (ch26).

## Participant Sources (in order)
Communities > niche influencers > competitor reviews > social search > screener post > own users incl. drop-offs. Not: friends, family, street tests (ch27).

## Top-Tasks Benchmark
10-12 tasks | 15-18 users | 1 hour moderated | time + success | target >= 80% | repeat after redesign (ch27).

## Interview Guide Order
Warm-up > topic behaviour > last-time stories > product narration > reaction. A 30-question guide gets about half done (ch27).

## Prioritisation Quick Pick
Many ideas vs effort: value/difficulty matrix. Fixed release: MoSCoW. Stakeholder goals: obtainability x desirability 1-10 (ch29).

## Job Search 5 Steps
Needs (like/loathe) > criteria > sources > JD study > tracker (ch25).

## Anticipatory Design Principles
Do not invade | keep control | be transparent | curate with context | trust before data (ch31).

## Atomic Design Levels
Atoms > molecules > organisms > templates > pages; extract after 10-20 page variants (ch33).

## Token Layers and Component Matrix (ch33)
Raw (`lime-500`) > semantic (`color-accent`) > component (`button-bg`); components read only their own layer. Matrix example: 3 variants x 3 sizes x 5 states = 45 combinations, defined once in the component. Build concepts with real content; start accessible behaviour from a headless library.

## Professional Page Signals (ch42)
One goal per surface | CTA above the fold and sticky | accent reserved for the action | real content | restrained effects | honest option comparison.

## Redesign Audit Order (ch34)
Purpose > hierarchy > consistency > navigation (one path per action) > colour meaning > layout/grouping > platform guidelines. Goal first: design, strategy or usability.

## Signals Must Mean Something (ch35)
Shadow = tappable | primary colour = one primary action | red = error/danger, destructive is secondary | shape = content type | text inside the control | contrast checked on translucent surfaces.

## Survey Zones (ch27)
Current reality | obstacles | desired future. Screener first, first-person prompts, obstacle question, "anything else", categorise one question at a time.

## Content Model (ch36)
Per type: purpose, audience, size range, source, owner. Test layouts with shortest, longest and missing content.

## Premium Traits (ch37)
Anticipate | pace transitions | delight at peaks | no motion on critical moments | invisible consistency (one icon family, 4/8 scale) | empty states never dead-end | reward discovery | errors say the fix.

## Ten Trust Levers (ch37)
People in front | verified badges | borrowed trust (Apple/Google, known payments) | no hidden fees | clear cancellation | explicit consent | visible pending states | a real person reachable | who uses you | friction at important moments.

## Onboarding Numbers (ch38)
4-5 screens before the app | progress always visible | pre-permission screen before every system prompt | one "where did you find us" question | collect only what is used | paywall: hard after onboarding for low ticket or running costs, freemium for higher ticket.

## Retention Tactics (ch39)
Personalization | aha moment | habit loops | community | switching cost. Loop: trigger, action, variable reward, investment. Ethics test: would the user endorse it on reflection? Streaks need recovery; stopping cues where harm is plausible.

## AI UI Rules (ch40)
Context in text, one visual reference, one screen per prompt, state prohibitions, measurable corrections, new session near 80% context. Check hierarchy, relevance, consistency, polish.

## Ship vs Polish and Audit (ch41)
Polish only conversion screens with measurable traffic. Audit: state, goal, five lenses (clarity, flow, hierarchy, consistency, density), package, impact-effort 2x2. Closed beta 25-30 users, capacity screen, tracking from day one.

## Contrast and Accessible Markup (ch43; snapshot 2026-12-04, verify the current text)
Normal text 4.5:1, large text (18 pt, or 14 pt bold) 3:1, non-text parts 3:1; never round (4.499:1 fails). Check the weakest area (gradient, image, blur) and every state. Second cue besides colour. Focus-visible wherever hover exists; HTML in logical order. Fallback font list, rem sizing, unitless line height, ~60ch measure. Informative image = content image with alt; heading levels only for real sections. Breakpoints where the content breaks.

## Microcopy Method (ch44)
Brief: goal, audience, constraints, states; hard states first. Every text has a function and an outcome. Button names the outcome. Visible label, placeholder only for examples. Error: what happened + how to fix, next to the field, no blame, keep input. Validate on leaving the field; clear on correction. Empty state: status, purpose, next step. Link text names its destination. Help on demand; explain a permission before asking; ask only for needed data.

## Chat, Voice, Prompt (ch45)
Prompt UI: examples, templates, preview. Bot: say it is a bot, list tasks, clickable options, exit to a human at every step. Voice: rephrase, give examples, close after two errors. Phone menu: short, number after option, human route.

## Design System Foundations (ch46)
Roles not brand colours; scale from a rule; one base unit; few breakpoints; few aspect ratios. Component = states + properties + when-to-use + maturity tag. Token by meaning. Semver: rename = major, new variant = minor, fix = patch. Deprecate, then remove in a major. Adoption signals: shadow components, partial use.

## Design File and Prototype (ch47)
Sized containers, groups only collect. Fill needs a parent with a defined size. Test by resizing, long content, removal. One component with properties; no detached copies. Prototype = path, not behaviour: test on real tasks.

## Agent-Built Pages (ch48)
Sections, then copy, then look. Real copy and two colours/one typeface first. Direction saved as persistent instructions plus a "do not change" list. References described, never copied. Check at three widths. Same criteria for every version; one motion effect.

## Findability (ch49)
Outsider can say what is sold; count clicks on a phone. Categories in top nav, distinct labels. Subcategories = what type, filters = which features. Cards carry deciding facts. Visible search; review zero-result queries. Reviews attributable and filterable. Redesign: inventory (keep/merge/delete) and tasks before layout.

## Usability Study Details (ch50)
Objective = a question; method from the question. Mix say/do and why/how many. Existing data first. Tasks are goals, prompts neutral and about past episodes. Rank by severity and number affected; counts not percentages on small samples. Five usability components: learnability, efficiency, memorability, errors, satisfaction; never trust one measure. Plan three rounds.

## Load, Manipulation, Microinteractions (ch51)
Keep intrinsic effort, cut extraneous (clutter, unfamiliar patterns, work offloaded to the user). Flow test: could the person understand and leave as easily as they came in? Microinteraction = trigger + feedback + purpose (status, error prevention, tone). Buttons keep shape and edge; icons get visible labels.

## Navigation, Motion, Scroll (ch52)
Top bar: few items. Tab bar: about five, shows location. Hamburger: many, hides location, two taps. About four visible links on mobile. Honour reduced motion; short, unstacked entrance animation; pausable keyboard-operable carousel; keep native scroll.

## Accessibility Principles and Input (ch53; snapshot 2026-12-04, verify the current text)
Perceivable, operable, understandable, robust. 2.2 adds target 24 by 24 CSS px, focus not hidden by sticky elements, non-drag alternative. Dark pairs recalculated. Overlay on photos, measured after. Pattern by input capability, never hover-only. Breakpoints where content breaks; every variant costs maintenance.

## Hierarchy Checks (ch54)
Squint test on desktop and mobile with real content. Levers: contrast, scale, grouping. Content hierarchy before visual. One base spacing unit; named elevation levels; type styles named by function. Line length is a range (45-90, 70-80, 45-75): start near 70 and test.

## Artefacts and Fidelity (ch55)
Flow: steps. Wireframe: priority on screen. Mock-up: look. Prototype: behaviour. Sitemap before style; fixed system versus variable content. Fidelity = interactivity, look, content; start low, neutral style while open. References: copy the sequence and the reason, close them, then draw.

## Shop and Homepage Details (ch56)
Test themes on real products, product page, search and phone. No widget over add-to-cart. Service pages one click away. Homepage answers where, what, next. Variants as swatches, three or more thumbnails, unit price, multi-select filters with applied summary, bar only up to about ten filters. Guest checkout, autocomplete, validate while typing, disable submit after click.

## Images, Media, Translucency (ch57)
Images that answer a question; real people, product in use, real interface; enlargement clearly larger than thumbnail; no essential text in images; alt text. Cover (crop, centred) for atmosphere, contain (plus fallback colour) when the whole image must show. Translucent panel = alpha in the colour, not element opacity; measure contrast after. Video: description, preview frame and duration beside it.

## Briefing Tools and Small Sites (ch58)
Token folder: short brand description plus named tokens with one-line usage rules. First prompt: goal, audience, format, binding content, references, what to avoid, two variants; positive and negative rules (sources disagree, test both). Revisions: one comment per element, minimal fixes by hand, say what must not change. Personal site: reader, single action, feeling; one real page first. Builder: list pages, blog, search fields, commerce, forms, analytics, domain, export and test each in the current version. Eye-tracking maps show gaze only (ch34).
