---
name: cloudflare-registrar
description: "Cloudflare Registrar: domain availability, prices, registration via mcporter."
---

# Cloudflare Registrar

## When to use this skill

Check Cloudflare Registrar availability and at-cost pricing, list registrations, and register only after explicit confirmation. Use for the cheapest legitimate long-term .com route and registrar API workflows. Not for free domains: Cloudflare charges registry/ICANN cost with no markup, and registration is billable/non-refundable.

**Important:** Never register, renew, or transfer without explicit user confirmation of the exact domain, term, and current price. A Cloudflare account, payment method, and appropriately scoped API token are required for API use; the upstream mcporter/OpenClaw names may need adaptation.


Use for Cloudflare Registrar domain availability, pricing, listing, and registration.

## Defaults

- MCP: `cloudflare-openclaw`
- Account: `OPENCLAW_CLOUDFLARE_ACCOUNT_ID`
- Token: `OPENCLAW_CLOUDFLARE_API_TOKEN`
- Secrets: follow the root secret rule; export only needed Cloudflare vars for one command.

## Guardrails

- Always run `domain-check` immediately before registration.
- Registration is billable/non-refundable. Ask the user for explicit confirmation before `POST /registrar/registrations`.
- Do not print tokens.

## Commands

Check availability/pricing:

```bash
npx mcporter call cloudflare-openclaw.execute code='async () => {
  return cloudflare.request({
    method: "POST",
    path: `/accounts/${accountId}/registrar/domain-check`,
    body: { domains: ["example.com"] }
  });
}'
```

Register after confirmation:

```bash
npx mcporter call cloudflare-openclaw.execute code='async () => {
  return cloudflare.request({
    method: "POST",
    path: `/accounts/${accountId}/registrar/registrations`,
    body: { domain_name: "example.com", auto_renew: false, privacy_mode: "redaction" }
  });
}'
```

List registrations:

```bash
npx mcporter call cloudflare-openclaw.execute code='async () => {
  return cloudflare.request({
    method: "GET",
    path: `/accounts/${accountId}/registrar/registrations`
  });
}'
```
