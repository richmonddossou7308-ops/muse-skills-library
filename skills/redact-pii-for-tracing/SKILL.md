---
name: redact-pii-for-tracing
description: Add LLM/agent observability to an app handling sensitive data (finance, healthcare, PII) without shipping raw prompts/PII to a third-party tracing backend. Use when the user says "redact traces", "PII in observability", "can we self-host tracing for compliance", "GDPR/HIPAA/SOC2 and LLM logging", or is instrumenting a regulated app. Not for scrubbing PII from arbitrary user text outside tracing, or general privacy/compliance program design.
---

# PII-safe / compliant LLM tracing

Source: ContextJet-ai/awesome-llm-observability (skills/redact-pii-for-tracing, CC0-1.0), retrieved text-only 2026-12-11.

## When to use this skill

- Instrumenting a regulated or sensitive-data app (finance, healthcare, legal) with LLM tracing.
- Prompts/completions may contain account numbers, SSNs, PHI, or other PII.
- Choosing between self-hosted tracing, SaaS with redaction, or metadata-only capture.

## When NOT to use this skill

- Redacting PII from documents/text in general, outside the tracing pipeline.
- Designing the whole GDPR/HIPAA compliance program.
- Apps with no sensitive data in prompts — standard tracing is fine.

Observability captures prompts and completions — which, for a finance or healthcare app, means you may be shipping account numbers, SSNs, or PHI to a third-party SaaS. That's a compliance incident waiting to happen. This skill adds tracing **without** the leak.

## Decision order (most-compliant first)

1. **Self-host the backend.** For regulated data, prefer an OSS platform you host: Langfuse (MIT), Arize Phoenix, Comet Opik, Helicone. Data never leaves your VPC.
2. **If using a SaaS backend, redact before export.** Strip/mask PII in the span-processor pipeline so raw values never leave the process.
3. **Or don't capture content at all.** Many SDKs let you record *metadata only* (tokens, latency, model, span structure) and omit prompt/completion text. You lose content-level debugging but keep full cost/perf/shape observability.

## Redaction pipeline (SaaS path)

Insert redaction **between span creation and export** so it always runs:

1. **Detect** PII with a real detector — Presidio or a domain ruleset (account/card/IBAN/SSN patterns for finance). Don't rely on ad-hoc regex alone.
2. **Transform** — mask (`****1234`), hash (for join-ability without exposure), or drop the field. Choose per field: costs need amounts, but not the account holder.
3. **Apply on the OTel span processor / SDK hook** (e.g. an `on_end` span processor, or the platform's masking callback) so no code path bypasses it.
4. **Redact both directions** — user input *and* model output (models echo PII back).

## Governance to layer on

- **Retention** — set TTLs on trace storage; regulated data shouldn't live forever.
- **Access control** — restrict who can read traces; content view separate from metrics view.
- **Audit** — log who accessed traces (observability of your observability).
- **Data-processing agreements** — if any content leaves your boundary, ensure the vendor DPA covers it.

## Verify

- Feed a request containing synthetic PII (fake SSN/card/account). Confirm the exported trace shows **masked** values, not raw ones — check the backend, not just local logs.
- Confirm redaction runs on the *export* path (disable the backend and it should still redact, proving it's not backend-side).
- Confirm output/echoed PII is also masked.

## Anti-patterns

- Turning on "log full prompts" in a finance app and pointing it at a SaaS backend. (Direct leak.)
- Redacting only inputs, not model outputs.
- Regex-only PII detection for high-stakes data (misses formats, context-dependent PII).
- Redacting client-side *after* the SDK already sent the span — redact **before** export.

## Success criteria

- Synthetic PII appears masked in the backend for both input and output; raw values never leave the process.
- Redaction sits on the export path (span processor/hook) so no code path bypasses it.
- Retention TTL, access control, audit logging, and DPA coverage are in place for whatever content is captured.

## Worked example

A banking assistant traces to a SaaS backend; prompts contain account numbers.

1. Decision: SaaS backend kept, so redaction before export is mandatory.
2. Presidio plus a domain ruleset (account, card, IBAN patterns) runs in the span processor on input and output.
3. Account numbers are masked to last 4, names dropped, amounts kept (cost analysis needs them, identity does not).
4. Synthetic-PII test: a fake account number in the prompt appears masked in the backend; echoed PII in the answer is masked too.
5. Disable the backend and confirm spans are still redacted locally, proving redaction is on the export path.
6. Retention TTL 30 days, content view restricted to compliance role, trace access audit-logged.

## Field-by-field policy to document

- For each captured field: keep, mask, hash, or drop — and why.
- Detector used per PII type, and its known miss modes.
- Who can view content vs metrics, and the DPA covering any exported content.
