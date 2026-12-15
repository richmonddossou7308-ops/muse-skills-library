# Web Building for Marketers: Cheatsheet

Thresholds are dated platform statements (snapshot 2026-12-04); verify the current text. Syntax and defaults change by version.

## Order of Work
Plan content and structure (ch02) -> markup -> styles (ch03) -> behaviour (ch04) -> server-side or service for anything stored (ch01, ch06) -> security pass (ch07) -> preview deployment -> live path test on phone and desktop -> keep rollback ready.

## Where Does It Belong?
| Need | Layer or place |
|---|---|
| Meaning, order, links, forms | HTML |
| Look, spacing, layout, breakpoints | CSS |
| Reaction to clicks, small updates | JavaScript in the browser |
| Stored data, login, payment, secret keys, trusted validation | Server or external service |
| Repeated chore on files or exports | Local script with checks |

## Decision Rules
| Situation | Rule |
|---|---|
| Layout in one dimension | Flexbox |
| Rows and columns together | Grid |
| Page structure | Flex and grid, not absolute positioning |
| Text size | `rem`, never viewport units alone |
| Full-height section on mobile | Small or dynamic viewport units |
| Heading looks too big | Change CSS, not the level |
| Image purpose | Informative: describe meaning; in a link: destination; decorative or repeated: empty `alt` |
| Form value needed | Control has `name`; form has action and method; server validates |
| Default value in JavaScript | `??` unless every falsy value should be replaced |
| Variable declaration | `const`, then `let`, never `var` |
| Money in a script | Decimal arithmetic from strings, explicit rounding |
| Output file | New dated name, compare before replacing |
| Pulling data | Read totals, paginate, pause between batches, compare rows with total |
| Credential for a data job | Read-only scope, outside the code |
| Public table | Rules on every table and operation, two-account test |
| Third-party tag | Inventory with owner and reason; prefer templates with permissions |
| Sensitive data, payments, long-lived tool | Developer involved from the start |
| New feature request on a CMS | Native setting, theme feature, app, custom code, in that order |
| Page builder and theme | One builder, light theme, one place per setting |
| Page cache | One layer, simplest mode, measure before and after |
| Shared component or platform update | Backup, change on a copy, then publish |
| Template or kit import | On an empty or test copy, with a backup; test with varied content |
| Template missing on live page | Conditions, publish status, layout, responsive hiding, cache, in that order |
| Speed work | One change, same device, several runs |
| First visible image | Never lazy-load; lazy-load below the fold |
| Page to keep out of search | `noindex` or password, never robots rules alone |
| Duplicate addresses | Redirect, then canonical, then sitemap; links to the canonical |
| Row-level rule | Compare user with row owner; two-account test |
| Payment key | Restricted, server-side; test keys in previews, one live purchase at go-live |
| Package install | Check maintenance and install scripts; commit the lockfile |
| Submitted text going into a sheet | Neutralise a leading `=`, `+`, `-`, `@` |
| Scheduled job | Accept a time window; make runs repeatable |
| "Fix it" keeps failing | Revert, state the cause, one change |

## Page-Experience Orientation (platform states, 75th percentile of real visits)
| Metric | Good |
|---|---|
| LCP | up to 2.5 s |
| INP | up to 200 ms |
| CLS | up to 0.1 |
Poor: above 4 s, 500 ms, 0.25. All three must pass; lab runs are estimates; field data uses a rolling window of about 28 days.

## Going Live (ch10, ch11)
Fresh backup stored off the server, restore tested -> DNS and propagation -> HTTPS and one www version -> clear all caches -> test forms and the consent banner on the real domain -> redirects in place, sitemap submitted -> watch status codes.

## Before Publishing
1. No secret in code, prompts, shared files or repository.
2. Logged-out and second-user tests pass.
3. Forms submit and the message arrives.
4. Several widths and real devices checked; live address tested.
5. Previous version available for rollback; data changes planned separately.
6. Debug mode off; spend limits set.

## Debugging Order
Reproduce -> read the exact error (last line first) -> change one thing -> rerun -> keep a copy that works. Layout: container, then card, then responsive behaviour.
