---
name: transactional-email
description: "Set up, diagnose and unify transactional email across projects — SPF/DKIM/DMARC, MX and inbound mail, Spamhaus/blocklist checks, provider choice (Brevo, Resend, SMTP, Postmark, SES), a single sendEmail() module with one env schema, and per-tenant reputation isolation for multi-tenant SaaS. Use whenever email is being added to a project, when mail is not arriving or landing in spam, when a domain is on a blocklist, or when a product needs to send mail on behalf of its customers."
---

> Note d'installation (récupération texte seule, 2026-12-11) : seuls le texte de ce SKILL.md a été récupéré depuis la source. Les références et scripts amont cités ci-dessous (`scripts/diagnose.py`, `scripts/send_test.py`, `references/*.md`, `templates/mailer.ts`, `templates/env.example`) n'ont PAS été récupérés ni installés ; ne pas supposer leur contenu ni tenter de les exécuter. Appliquer les principes ci-dessous avec les outils disponibles (requêtes DNS, envoi de test via le fournisseur choisi).

## Transactional Email

Email breaks in ways the code never shows you. A send can return `delivered: true` and still be refused three hops later. **Diagnose before you change anything** — run `scripts/diagnose.py` first, every time. Most "our email is broken" reports are a DNS or reputation fact, not a bug.

## The one thing to internalise

**Sending and receiving are two different systems.** A relay (Brevo, Resend, SES, Postmark) sends and cannot receive. A mailbox or forwarder (Google Workspace, Zoho, ImprovMX, Cloudflare Email Routing) receives. A domain that only sends looks disposable to filters, and you cannot complete a blocklist-removal request without a working `postmaster@`.

Nearly every "which provider should we use?" question is really two questions.

## Start here

```
python scripts/diagnose.py example.com                      # DNS + blocklists
python scripts/diagnose.py example.com --sending-ip 1.2.3.4 # also check the sending IP
python scripts/diagnose.py example.com --scan ./src         # also scan code for stub leaks
```

It reports, in severity order: blocklist listings, missing/duplicate SPF, SPF lookup overflow, missing DKIM/DMARC, no MX, missing `postmaster@`/`abuse@`, and dev-stub credential leaks in code.

Read `references/interpreting-results.md` for what each finding means and the exact fix.

Then **prove it with one real send** — a clean `diagnose.py` does not mean mail arrives:

```
python scripts/send_test.py --to you@example.com --provider brevo --from "App <no-reply@example.com>"
```

The key comes from `EMAIL_API_KEY` or a hidden prompt, never argv. It sends through the provider's API, then polls the provider's event log. Exit 0 = delivered, 1 = rejected / bounced / blocked (with the reason), 2 = accepted but no final outcome yet.

## Choosing providers

Full comparison with the trade-offs: `references/providers.md`.
Receiving mail specifically: `references/inbound.md`.

Short version — **outbound**:

| Need | Use |
| --- | --- |
| Best deliverability, transactional only, willing to pay | Postmark |
| Cheapest at volume, you'll manage reputation | Amazon SES |
| Good DX, generous free tier, sane default | Resend |
| Already on it / EU-hosted | Brevo |
| Existing corporate mailbox must be the sender | SMTP relay of that mailbox — **low limits, not for bulk** |

**Inbound** — cheapest that works: ImprovMX or Cloudflare Email Routing (both free, forward to an existing inbox). A real mailbox (Google Workspace, Zoho Mail) only when someone must *work* in that inbox.

> Never run your own SMTP server on a cloud VM. Cloud IP ranges sit on Spamhaus PBL by default and outbound port 25 is usually blocked. `diagnose.py --sending-ip` will show you this.

## Wiring it into a project

Copy `templates/mailer.ts` and `templates/env.example`.

One `sendEmail()`, one env schema, three adapters (Brevo / Resend / generic SMTP). Switching provider is a one-line env change, not a refactor.

**The rule that matters:** in production, a missing API key must **fail at startup**, never silently fall back to logging the message. A "dev stub" that returns the verification code to the caller turns email verification into a no-op — `--scan` exists because this has shipped before.

## Blocklists

If `diagnose.py` reports a listing, **stop**. No provider change fixes it: the block is on your domain, and even your own forwarder will refuse your mail. Follow `references/blocklists.md` — it covers what each return code means, what must be true *before* you request removal, and how to fill the request.

## Sending on behalf of customers (multi-tenant)

If your product sends mail for other organisations, reputation isolation is a **schema decision**, not an ops detail — retrofitting it is painful. Read `references/multi-tenant.md` before designing the tenant model.

The red line: never put tenants on subdomains of your own sending domain. One complaint-heavy tenant gets the parent domain listed and every other tenant — including you — stops delivering.

## What this skill does not do

- **Does not change DNS.** It has no registrar credentials and should not have any. It tells you the exact records to add; a human adds them.
- **Does not file blocklist removals.** Those need a human ticket and are rejected over VPN.
- **Does not promise deliverability.** It removes the known, checkable causes of failure.
