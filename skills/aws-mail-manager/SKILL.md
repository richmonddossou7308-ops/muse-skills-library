---
name: aws-mail-manager
description: Process, route, filter, and archive inbound email with Amazon SES Mail Manager. Use when building email ingress pipelines, spam/IP filtering, compliance archiving, SMTP relay forwarding, address allow/block lists, or any inbound email processing workflow. Covers ingress points, traffic policies, rule sets, relays, archives, and address lists.
---

# Amazon SES Mail Manager

Amazon SES Mail Manager is an email processing service for inbound email. It receives email via SMTP ingress points, applies traffic policies and rule sets, then routes messages to archives, relays, S3, SNS, WorkMail, or drops them.

Source: amazon-ses/skills (official Amazon SES skills), retrieved as text only. The upstream skill also ships `references/` guides and examples that are not included in this local copy; consult the upstream repository / AWS docs for those files. Requires an AWS account with SES Mail Manager access and AWS credentials (IAM user, role, or environment variables); Mail Manager is a paid AWS service, not a free unlimited mailbox.

## Key Capabilities

- **Ingress Points** — SMTP endpoints (OPEN, AUTH, or MTLS) that receive email. Point your MX records here. Configurable TLS policy: `REQUIRED`, `OPTIONAL`, or `FIPS`.
- **Traffic Policies** — Connection-level filtering by sender IP, recipient, or TLS version. Evaluated before message body is received.
- **Rule Sets** — Message-level processing with conditions (SPF/DKIM verdicts, headers, size, IP) and actions (archive, bounce, relay, S3, SNS, Lambda, drop).
- **SMTP Relays** — Forward email to external SMTP servers with optional authentication.
- **Archives** — Durable email storage with async search and export. Configurable retention from 3 months to permanent.
- **Address Lists** — Managed allow/block lists used in rule conditions. Supports bulk CSV/JSON import.
- **Add-ons** — Third-party integrations (spam filtering, threat analysis) attachable to rule sets.

## When to Use This Skill

- Setting up an inbound email processing pipeline
- Walking a developer through Mail Manager configuration decisions step by step
- Filtering spam or blocking senders/IP ranges before email reaches your systems
- Archiving email for compliance, legal hold, or eDiscovery
- Routing email to different destinations based on recipient, sender, or content
- Forwarding email to on-premises or third-party SMTP servers
- Building allow/block lists for email filtering
- Enforcing TLS requirements on inbound connections

## What This Skill Does NOT Cover

- **Outbound email sending** — Use the Amazon SES V2 API (`sesv2` client) for sending email.
- **SES core features** — Identity verification, DKIM/SPF/DMARC setup, configuration sets, suppression lists. See the `aws-ses` skill.
- **WorkMail setup** — Mail Manager can deliver to WorkMail mailboxes, but WorkMail provisioning is a separate service.

## Common Mistakes (Quick Reference)

| Mistake | Fix |
|---------|-----|
| Using `ses` or `sesv2` client | Use `boto3.client('mailmanager')` |
| Creating ingress point first | Create traffic policy + rule set first |
| `RecipientCondition` in traffic policy | Use `StringExpression` with `Attribute: RECIPIENT` |
| `Values` in TlsExpression | Use singular `Value` for TLS expressions |
| Missing `DefaultAction` on traffic policy | Always set `DefaultAction: ALLOW` or `DENY` |
| `SOURCE_IP` in traffic policy | Traffic policies use `SENDER_IP`; rule sets use `SOURCE_IP` |
| Updating rule set without fetching first | `update_rule_set` replaces ALL rules — fetch first |
| DNS before ingress point is ACTIVE | Poll `get_ingress_point` until `Status == ACTIVE` |
| `Evaluate` field in DmarcExpression | DmarcExpression has no `Evaluate` — just `Operator` + `Values` |
| Archive ARN in `TargetArchive` | Use archive ID (`a-xxxx`), not ARN — 66-char limit enforced by API |
| CFN `!GetAtt Archive.ArchiveId` returns ARN | Extract ID: `!Select [1, !Split ["/", !GetAtt Archive.ArchiveArn]]` |
| Archive name collision after rollback | Append `${AWS::AccountId}` — names persist through `PENDING_DELETION` |
| FIPS TLS policy can't be changed | `FIPS` is immutable after creation — delete and recreate to change |
| TLS policy default varies by region | `FIPS` in US/CA, `REQUIRED` elsewhere — set explicitly |

See `references/agent-instructions.md` in the upstream skill for detailed explanations, full condition/action syntax, and the complete common mistakes list.

## Resource Links

Upstream references (not bundled in this local copy):

- `references/agent-instructions.md` — Full workflow patterns, condition/action reference, agent instructions
- `references/setup/getting-started.md` — Getting Started Guide
- `references/traffic-policies/traffic-policy-guide.md` — Traffic Policy Guide
- `references/rule-sets/rule-set-guide.md` — Rule Set Guide
- `references/archives/archive-guide.md` — Archive Guide
- `references/relays/relay-guide.md` — Relay Guide
- `references/address-lists/address-list-guide.md` — Address List Guide
- `references/cleanup/cleanup-guide.md` — Cleanup Guide
- `references/troubleshooting/troubleshooting-guide.md` — Troubleshooting Guide
- `references/workflows/guided-setup.md` — Guided Setup Decision Tree
- `references/workflows/event-driven-ai-pipeline.md` — Event-Driven AI Pipeline
- `references/api/ses-api-index.md` — SES v2 + Mail Manager API Index
- `examples/README.md` — Examples
- Mail Manager Developer Guide: https://docs.aws.amazon.com/ses/latest/dg/mail-manager.html
- API Reference: https://docs.aws.amazon.com/ses/latest/APIReference-V2/API_Operations_Amazon_SES_Mail_Manager.html

## Summary

This skill provides the context AI agents need to work with Amazon SES Mail Manager correctly — the right API client, condition/action syntax, resource dependency order, and common pitfalls. Start with the upstream Agent Instructions reference for the full reference, or use the Guided Setup for an interactive walkthrough.
