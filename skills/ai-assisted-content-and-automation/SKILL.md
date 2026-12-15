---
name: ai-assisted-content-and-automation
description: "Practical theory for producing and distributing content with AI assistants safely: prompts and context for writing, brand voice and reusable instructions per client, research before drafting and source verification, content pipelines with human approval gates and quality checks, no-code automations (triggers, webhooks, messaging windows), queues, scheduled reports and agents for publishing, avatars, synthetic voice, images and video with consent and rights, security of keys, data and access, and the main errors and risks (platform rules, over-automation, regulated topics, self-reported success claims), claim checks, monitoring and clip review. Use when the user writes with an AI assistant, builds a content workflow or publishing automation, sets up client instructions or voice, generates media, or asks whether an automation or a claim is safe. Labels practitioner consensus versus positions and flags unverified figures. Gives no legal, tax, medical or financial advice."
allowed-tools:
  - Read
  - Grep
argument-hint: [situation, topic, or chapter number]
---

# AI-Assisted Content and Automation
**Chapters**: 14 | **Corpus**: practitioner notes and platform statements on writing with AI assistants, client voice and instructions, content pipelines, no-code publishing automations, generated media and consent, reports and unattended runs, platform policy, and security and risk | **Generated**: 2026-11-30 | **Extended**: 2026-12-04

## Role and Boundaries

This skill **decides how to produce, check and distribute content with AI help**: how to brief and cut the work, where reusable voice and instructions live, how to research and verify, where the human approval gates sit, how far to automate, what may be generated about real people, and which risks to design against. It gives methods, checklists and decision rules; the user (or client) owns the content, the accounts and the consequences.

| This skill decides | This skill hands off |
|---|---|
| Brief shape, step-by-step drafting, test method for prompts | Context engineering, token cost, model mechanics, evals and building agents in code -> `coding-with-agents`; how models work -> `ai-ml-concepts` |
| Voice document, per-client instructions, skills and memory use | Brand positioning and tone substance -> `brand-strategy-storytelling`; concept, headline and idea quality -> `creative-director` |
| Research order, source checks, verification routine | How to judge evidence and study quality -> `scientific-thinking`; being cited by answer engines -> `geo-ai-visibility` |
| Pipeline stages, approval gates, pre-publication checks, classifier gates | What each platform rewards, hooks, retention, organic funnels -> `social-algorithm`; market, offer and funnel logic -> `marketing-mba` |
| Workflow versus agent, queues, async jobs, error paths, autonomy ladder | Rolling AI out in a company: training, company knowledge, customer and sales assistants, return on investment -> `ai-adoption-in-organizations`; boundaries and storage -> `software-architecture` |
| Consent, rights and disclosure checks for avatars, voice, images, video | Model-specific prompts -> `image-gen-prompts`, `seedance-prompts`; editing craft -> `video-editor`, `filmcraft-expert`; visual direction -> `art-director`, `graphic-designer`; decks -> `presentation-design`; site UX -> `ux-ui-expert` |
| Keys, data classes, permissions, third-party code, account terms | Pricing and contracting content or automation services -> `pricing-and-sales-negotiation`; running a freelance practice -> `freelance-designer-ops` |

**Stay in lane.** No legal, tax, medical, financial or regulatory advice: where copyright, likeness, personal data, advertising or sector rules apply, the skill says to check the current text and ask a professional. Platform rules, tool names, prices and limits change every few months; every dated figure is a snapshot to re-check at the source. Practices that platforms treat as spam or that break terms are described **only as risks with a safe alternative**, never as instructions.

## Facts vs Positions: how evidence is labelled

Chapters label claims:
- **Fact**: documented mechanism (for example, anything shipped to a browser is readable; models do not count reliably).
- **Practitioner consensus**: taught the same way by several independent practitioners, no controlled test.
- **Position**: one practitioner's rule or forecast, written as such.
- **Contested**: practitioners disagree; the chapter gives variants and a decision rule.
- **Unverified**: a figure or claim with no primary source (income, reach, savings, ranking theories). Never used as a promise.

Read **Does not hold when** before applying a rule.

## How to Use This Skill

Diagnose first: what is being produced (text, images, audio, video), for whom (self, client, public), which accounts and data are involved, what a mistake would cost, and who approves.

| Task | Start with | Then |
|---|---|---|
| Write or revise with an assistant, get better drafts | ch01 | ch02, ch03 |
| Set up voice and instructions for a client | ch02 | ch07 section 7.2, ch01 |
| Research a topic and make sure facts hold | ch03 | ch04, ch08 section 8.6 |
| Design an editorial or social pipeline | ch04 | ch05, ch02 |
| Build or review a publishing automation or agent | ch05 | ch07, `coding-with-agents` ch09-ch10 |
| Make an avatar, voice, image or video piece | ch06 | ch08 section 8.2, ch07 |
| Store keys, decide where data may go, grant permissions | ch07 | ch05 section 5.7 |
| "Is this safe or against the rules?", read a success story, quote a service | ch08 | ch07, `pricing-and-sales-negotiation` |
| Make marketing images, compare generation methods, control cost | ch09 | ch06, ch07 |
| Build a client report, extract tasks from transcripts, schedule an unattended run | ch10 | ch05, ch07 |
| Wire triggers, webhooks, filters, email parsing or a message bot; choose what to automate | ch11 | ch05, ch10 |
| Generate ideas, plan a calendar, publish under platform policy, disclose synthetic media | ch12 | ch04, ch06, ch08 |
| Decide whether AI fits a decision; predictive models, CRM messages, recommendations | ch13 | ch05, ch11 |
| Check profile or sales copy for invented claims, price monitors, text read from images, auto-cut clips | ch14 | ch07, ch08, ch10 |
| Write an image prompt, set style strength | ch09 section 9.11 | `image-gen-prompts` |
| Quick lookup | [cheatsheet.md](cheatsheet.md), [glossary.md](glossary.md) | |

## The Core Principles

1. **Input beats prompt.** Research, examples and constraints decide quality.
2. **Cut the work.** Outline approved, then sections; one task per prompt.
3. **Exact things need exact tools.** Count, calculate and compare outside the model.
4. **Voice from real texts,** stored per client; rules that can be counted run as checks.
5. **Verify at the primary source.** Small fluent details are the ones that are wrong.
6. **A person approves anything sent or published** in your name or a client's; verify on the live account.
7. **Fixed workflow, model at named points;** agents only where mistakes are cheap.
8. **Raise autonomy only after evidence:** read-only, draft, sandbox, then low-risk reversible actions.
9. **Consent and rights before generation** for faces, voices, music and brands.
10. **Secrets and data out of content, chats and shared links;** per-client separation.
11. **Read claims as claims.** Re-measure figures; prefer your own small pilot.

## Chapter Index

| # | Title | Key frameworks |
|---|---|---|
| [ch01](chapters/ch01-prompts-and-context-for-writing-with-ai.md) | Prompts and Context for Writing with AI | context beats formula, clarifying questions, chain by section, examples, stop/go line, exact tools, prompt testing |
| [ch02](chapters/ch02-brand-voice-and-reusable-instructions.md) | Brand Voice and Reusable Instructions | voice from real texts, instruction containers, four-part instructions, rules in code, skills, memory, human voice |
| [ch03](chapters/ch03-research-first-and-source-verification.md) | Research First, Then Draft; Verifying Sources | one question per piece, source extraction, hallucination profile, verification routine, synthetic research, test sets |
| [ch04](chapters/ch04-content-pipelines-with-human-approval.md) | Content Pipelines with Human Approval | stages, approval gates, pre-publication checks, classifier gates, reuse, measurement, cadence |
| [ch05](chapters/ch05-no-code-automations-and-agents-for-distribution.md) | No-Code Automations and Agents for Publishing | workflow vs agent, queue table, async polling, errors, testing, autonomy ladder, loops, costs |
| [ch06](chapters/ch06-avatars-voice-images-and-video-with-ai.md) | Avatars, Synthetic Voice, Images and Video | phased approvals, clip prompts, consent, rights, image hygiene, safe zones, provenance |
| [ch07](chapters/ch07-security-of-keys-data-and-access.md) | Security of Keys, Data and Access | secrets, data classes, third-party code, permissions, external text as data, account terms |
| [ch08](chapters/ch08-errors-risks-and-claims.md) | Errors, Risks and Claims | quality failures, platform-rule risks, over-automation, regulated sectors, reading numbers, selling services, incidents |
| [ch09](chapters/ch09-generated-images-for-marketing-cost-method-and-review.md) | Generated Images for Marketing | concept first, method grid, cost per approved image, real product over empty scene, text in an editor, enlargement review, seed |
| [ch10](chapters/ch10-reports-extraction-and-unattended-runs.md) | Reports, Extraction and Unattended Runs | per-client report agents, rendered check, source-sentence extraction, folder structure, status line, time zone, structured message fields |
| [ch11](chapters/ch11-no-code-automation-mechanics-and-messaging-flows.md) | No-Code Mechanics and Messaging Flows | trigger and action, operation counting, signed webhooks, filters, backfill, branches, run history, what to automate first, email parsing, message windows |
| [ch12](chapters/ch12-ideas-plans-and-platform-policy-for-ai-content.md) | Ideas, Plans and Platform Policy | post archive, mother note, plan sequence, idea grid, variety loss, simulated respondents, scaled-content policy, disclosure, public replies |
| [ch13](chapters/ch13-where-ai-belongs-predictive-models-and-customer-messages.md) | Where AI Belongs | screening questions, predictive vs generative, model lifecycle, offers from rules, limits in code, recommendations and cold start |
| [ch14](chapters/ch14-client-drafts-claims-monitoring-and-clip-review.md) | Client Drafts, Claim Checks, Monitoring and Clip Review | claim list, product-sheet check, objection handover, price-monitor freshness, proofreading extracted text, clip review |

## Topic Index

- **Alt text, image formats, generated image text** -> ch06
- **Approval table, "ready" status, human-in-the-loop** -> ch04, ch05
- **Automated messages, scraping, fake reviews, link schemes (risk only)** -> ch08
- **Avatar, voice clone, consent, disclosure** -> ch06
- **Brand voice, instruction files, skills, memory** -> ch02
- **Checks before publishing, banned words, rubrics** -> ch02, ch04
- **Clarifying questions, meta-prompts, few-shot** -> ch01
- **Classifier gates, confidence, routing to a person** -> ch04
- **Hallucinations, verifying figures and links** -> ch03
- **Keys, spend limits, server-side calls** -> ch07
- **Loops, autonomy, stop criteria** -> ch05
- **Polling, retries, JSON failures** -> ch05
- **Prompt injection, third-party skills and extensions** -> ch07
- **Regulated topics (health, law, finance)** -> ch03, ch08
- **Reading income and growth claims** -> ch08
- **Repurposing and per-platform versions** -> ch04
- **Subscriptions versus API terms** -> ch07
- **Image cost, method grid, product compositing, seed** -> ch09
- **Reports, transcript extraction, status line, time zone** -> ch10
- **Webhook signature, filters, backfill, branches, run history, email parsing** -> ch11
- **Message windows, templates, delivery status** -> ch11
- **Idea selection, editorial plan, post archive** -> ch12
- **Scaled-content policy, disclosure of synthetic media, review replies** -> ch12
- **Predictive model, offers from rules, recommendations, when not to use AI** -> ch13
- **Invented claims in profile or sales copy, objection handover** -> ch14
- **Price monitoring, cached pages, extracted text from images, auto-cut clips** -> ch14
- **Image prompt anatomy, negation, style strength** -> ch09

## Related Skills

- `coding-with-agents`: building, verifying and operating agents and automations; context, tokens, evals, hooks, skills.
- `ai-adoption-in-organizations`: company-wide rollout, training, company knowledge, customer and sales assistants, measuring return, tool comparison.
- `ai-prompting-and-agents-practice`: prompting craft, agent and tool design.
- `copywriting-and-email-marketing`, `seo-practice`, `lead-generation-and-crm`: copy and email craft, search practice, lead flows and CRM.
- `social-algorithm`: platform dynamics, hooks, retention, organic acquisition and funnels.
- `geo-ai-visibility`, `marketing-mba`, `brand-strategy-storytelling`: visibility in answer engines, market and offer logic, positioning and voice substance.
- `creative-director`, `art-director`, `graphic-designer`, `image-gen-prompts`, `seedance-prompts`, `video-editor`, `filmcraft-expert`, `presentation-design`, `ux-ui-expert`: concept, visual direction, model prompts, editing, decks and site UX.
- `scientific-thinking`, `behavior-and-decision-science`, `ai-ml-concepts`, `llm-wiki`, `pricing-and-sales-negotiation`, `software-architecture`: judging evidence, how models work, wiki-style knowledge, quoting services, system boundaries.

## Scope & Limits

Practical theory distilled from practitioner commentary by small-agency operators, freelancers, creators and automation builders; much of it comes from people who also sell tools, courses or services, so promotional bias is likely. All figures (income, followers, views, hours saved, conversion, prices, limits, test results) are **self-reported snapshots**, are not reproduced as facts and are never promises. Tool and product names are omitted on purpose because they change quickly and many were promotional. Opinions about platforms' ranking, markets and the future of work are positions, not facts. The skill gives no legal, compliance, tax, financial or clinical advice, does not guarantee that any output, automation or agent is correct or secure, and describes risky practices only to help avoid them.
