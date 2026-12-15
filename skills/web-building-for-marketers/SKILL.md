---
name: web-building-for-marketers
description: "Theory for people who build and maintain websites and small web projects without being full-time developers: how a site works (HTML, CSS, JavaScript, static versus server, hosting, deployment, Git), semantic HTML, accessibility basics and forms, CSS layout and responsive design, JavaScript essentials, scripting for marketers, APIs, webhooks and scraping limits, security basics, building with AI agents and app builders, page-experience metrics, content management systems (themes, page builders, templates, plugins, caching, going live) and builder-level crawl hygiene (status codes, robots, canonicals, sitemaps). Use when the user builds, edits, debugs, hosts or reviews a site, form, landing page, small tool or data script, or asks what is safe to delegate to an AI builder. Theory only, no tool walkthroughs; audits and SEO strategy go to seo-practice, interface design to ux-ui-expert, agent mechanics to coding-with-agents."
allowed-tools:
  - Read
argument-hint: [site, page, script, form, hosting or security question, or chapter number]
---

# Web Building for Marketers
**Chapters**: 11 | **Corpus**: practitioner and platform-documentation theory on HTML, CSS, JavaScript, scripting, APIs, security and AI-assisted building | **Generated**: 2026-12-04

## Role and Boundaries

This skill **explains how the web layers work and which mistakes small projects make most**, so a marketer, designer or founder can build, check and maintain a site or script, and knows when to stop and bring in a developer. The person owns the site, the data and the release decision.

| This skill decides | This skill hands off |
|---|---|
| Which layer does what, where code runs, what a host can do | Architecture of large systems, databases internals -> `software-architecture` |
| HTML, CSS, JavaScript concepts and typical bugs | Interface and interaction design, usability -> `ux-ui-expert` |
| Small scripts, data pulls, report checks | Language and CS fundamentals -> `computer-science-fundamentals`; engineering practice (tests, pipelines, review culture) -> `software-engineering-practice` |
| Basic security habits and a launch review | Agent mechanics (context, tokens, tool use, specs) -> `coding-with-agents` |
| Page-experience metrics and their usual causes | Crawling strategy, indexing programmes, structured-data programmes, audits -> `seo-practice` (builder-level hygiene stays in ch11) |

**Stay in lane.** No tool walkthroughs, no prices or plan limits, no product-specific click paths. Figures (metric thresholds, limits) are dated platform statements, orientation only. Legal, data-protection, accessibility-duty and tax questions are named as risks with "snapshot 2026-12-04, Italy/EU; verify the current text"; this skill gives theory, not legal advice. Systems with health data, payments or legal consequences go to a developer (ch08).

## Facts vs Positions: how evidence is labelled

- **primary-source**: language, protocol or platform specification and vendor reference documentation.
- **platform-statement**: a platform's own guidance or best-practice document; dated, check the current text.
- **vendor-benchmark**: a vendor's own speed or quality claim; treated as marketing unless the method is published.
- **practitioner**: repeated field experience, no controlled test.
- **general**: broadly accepted engineering practice.

## How to Use This Skill

Diagnose first: what is being built or fixed, who uses it, what data it touches, who maintains it, what happens if it fails. Then pick the layer.

| Task | Start with | Then |
|---|---|---|
| A page loads wrongly, paths, hosting, deploy, undo a change | [ch01](chapters/ch01-how-a-site-works-hosting-and-version-control.md) | ch09 |
| Page structure, headings, links, images, forms | [ch02](chapters/ch02-html-structure-semantics-accessibility-and-forms.md) | ch03 |
| Layout, spacing, responsive behaviour, sticky header | [ch03](chapters/ch03-css-cascade-box-model-layout-and-responsive.md) | ch02, ch09 |
| A script does nothing, a form value is wrong, events | [ch04](chapters/ch04-javascript-for-the-page-and-language-essentials.md) | ch07 |
| A script for cleaning data or building a report | [ch05](chapters/ch05-scripting-for-marketers-python-data-and-reports.md) | ch06 |
| Pulling data, webhooks, bots, scraping | [ch06](chapters/ch06-apis-data-pulls-webhooks-and-scraping.md) | ch07 |
| Keys, access rules, user input, tags and scripts | [ch07](chapters/ch07-security-secrets-access-rules-and-third-party-code.md) | ch08 |
| Building with an AI agent or app builder | [ch08](chapters/ch08-building-with-ai-agents-and-app-builders.md) | ch07, ch01 |
| Speed, layout shift, page-experience metrics | [ch09](chapters/ch09-performance-and-page-experience.md) | ch02, ch03, ch10 |
| CMS, theme, builder, template, plugin, cache, hosting, going live | [ch10](chapters/ch10-content-systems-page-builders-templates-and-hosting-operations.md) | ch09, ch07 |
| Redirects, robots, canonicals, sitemap, crawl findings | [ch11](chapters/ch11-technical-discoverability-and-crawl-hygiene-for-builders.md) | ch10, `seo-practice` |
| Quick rules and checklists | [cheatsheet](cheatsheet.md) | glossary |

## The Core Principles

1. **Three layers, two places.** Structure, style, behaviour; browser or server.
2. **Anything in the browser is public.** Keys, rules and validation belong where the visitor cannot change them.
3. **Meaning before looks.** Real headings, labels, landmarks and alt text come before CSS.
4. **Check the live address, not only the local copy.**
5. **Keep a way back:** commits, a test version and a rollback route.
6. **Convert and verify data before arithmetic;** compare totals with declared totals.
7. **Least privilege:** read-only keys, test projects, one account per person.
8. **Access rules live in the data layer;** sign-in alone is not protection.
9. **Small steps with a check after each,** especially with AI help.
10. **Measure on real visits** at the 75th percentile, not on one test run.

## Chapter Index

| # | Chapter | Covers |
|---|---|---|
| 01 | [How a Site Works, Hosting, Deployment and Version Control](chapters/ch01-how-a-site-works-hosting-and-version-control.md) | Layers, static versus server, paths, rollback, Git, secrets in repositories |
| 02 | [HTML Structure, Semantics, Accessibility Basics and Forms](chapters/ch02-html-structure-semantics-accessibility-and-forms.md) | Skeleton, landmarks, headings, links, alt text, labels, form submission |
| 03 | [CSS, the Cascade, the Box Model, Layout and Responsive](chapters/ch03-css-cascade-box-model-layout-and-responsive.md) | Specificity, border-box, flex, grid, mobile-first, units, positioning |
| 04 | [JavaScript for the Page and Language Essentials](chapters/ch04-javascript-for-the-page-and-language-essentials.md) | Loading, events, types, equality, scope, control flow, validation |
| 05 | [Scripting for Marketers: Python, Data and Reports](chapters/ch05-scripting-for-marketers-python-data-and-reports.md) | Environments, numbers and money, collections, spreadsheets, checks |
| 06 | [APIs, Data Pulls, Webhooks, Bots and Scraping](chapters/ch06-apis-data-pulls-webhooks-and-scraping.md) | Pagination, capacity, webhooks, content-system API, terms of data |
| 07 | [Security Basics](chapters/ch07-security-secrets-access-rules-and-third-party-code.md) | Keys, access rules, escaping, debug mode, tags |
| 08 | [Building with AI Agents and App Builders](chapters/ch08-building-with-ai-agents-and-app-builders.md) | Fit, limits, control loop, brief, review before publishing |
| 09 | [Performance and Page Experience](chapters/ch09-performance-and-page-experience.md) | LCP, INP, CLS, build choices that move them |
| 10 | [Content Systems, Page Builders, Templates and Hosting Operations](chapters/ch10-content-systems-page-builders-templates-and-hosting-operations.md) | Layer choice, hosting baseline, hardening, themes, builders, templates, kits, plugins, caching, speed experiments, going live, video delivery |
| 11 | [Technical Discoverability and Crawl Hygiene for Builders](chapters/ch11-technical-discoverability-and-crawl-hygiene-for-builders.md) | Crawlable links, status codes, robots versus noindex, canonicals, sitemaps, structured data, crawl triage |

## Topic Index

- **Where code runs, static hosting**: ch01 (1.1, 1.2). **Rollback, build-time values**: ch01 (1.4). **Git**: ch01 (1.5).
- **Headings, landmarks, alt text**: ch02 (2.3 to 2.6). **Forms**: ch02 (2.7), ch04 (4.9).
- **Cascade, box model**: ch03 (3.2, 3.3). **Flex versus grid**: ch03 (3.4). **Responsive**: ch03 (3.6). **Sticky header**: ch03 (3.8).
- **Script loading, events**: ch04 (4.2, 4.3). **Falsy, equality, `??`**: ch04 (4.5).
- **Money and floats, collections**: ch05 (5.3, 5.5). **Report checks**: ch05 (5.9).
- **Pagination**: ch06 (6.1). **Webhooks**: ch06 (6.5). **Scraping terms**: ch06 (6.8).
- **Keys and secrets**: ch07 (7.1). **Access rules**: ch07 (7.3). **Tags and third-party code**: ch07 (7.8).
- **When not to build alone**: ch08 (8.2). **Pre-publication review**: ch08 (8.9).
- **Core Web Vitals**: ch09 (9.1, 9.3). **LCP parts, hero image, lazy loading**: ch09 (9.4, 9.5). **Fonts**: ch09 (9.6).
- **Async, modules, typed JavaScript, frameworks**: ch04 (4.11 to 4.14). **HTTP methods, scheduled jobs**: ch06 (6.9, 6.11).
- **Owner rules, payments, packages, formula characters**: ch07 (7.9 to 7.14). **Generated-app sequence, AI features, shared repositories**: ch08 (8.10 to 8.15).
- **Hosting baseline, hardening, roles**: ch10 (10.2, 10.3). **Theme, builder, plugins, cache**: ch10 (10.4, 10.9, 10.10). **Templates, display conditions**: ch10 (10.6 to 10.8). **Going live**: ch10 (10.13).
- **Robots versus noindex, canonicals, sitemaps, redirects**: ch11 (11.3 to 11.6).

## Related Skills

- `seo-practice`: crawling, indexing, redirects, sitemaps, audits, structured data.
- `ux-ui-expert`: usability and accessibility beyond the basics.
- `coding-with-agents`: context, specs, verification of AI-written code.
- `software-engineering-practice`, `software-architecture`, `computer-science-fundamentals`: engineering practice, system design, theory.

## Scope & Limits

Built from practitioner notes and platform documentation, dated 2026-12-04. Syntax, set-up commands, limits, thresholds and defaults change with versions; use the chapters for reasoning and verify specifics in current documentation. Tools are named only as mechanisms. Regulated topics (data protection, accessibility duties, scraping terms, payments) are theory with a snapshot date for Italy and the EU; verify the current text. Not a security audit, not legal advice.
