---
name: set-up-drift-alerts
description: Catch an LLM/agent app silently getting worse in production — quality dropping, cost creeping up, inputs shifting away from what was tested — with baseline-relative drift alerts. Use when the user says "monitor my LLM in production", "alert me when quality drops", "detect drift", "my app got worse and I didn't notice", or "set up monitoring/alerting for my AI app". Not for offline eval suites in CI (use build-eval-dataset / llm-as-judge) or generic infrastructure monitoring.
---

# Set up drift alerts

Source: ContextJet-ai/awesome-llm-observability (skills/set-up-drift-alerts, CC0-1.0), retrieved text-only 2026-12-11.

## When to use this skill

- An LLM/agent app is in production and quality, cost, latency, or inputs may drift silently.
- A provider model update, prompt change, or shifting user behavior could degrade the app unnoticed.
- Online eval scores exist (or can be sampled) and need alerting, not just dashboards.

## When NOT to use this skill

- Pre-release quality gating — that is offline evals in CI.
- Generic server/infrastructure alerting with no LLM signals.
- One-off incident diagnosis — use `debug-agent-from-traces`.

An LLM app that worked at launch degrades quietly: a model provider updates weights, users start asking different questions, a prompt change trades quality for cost. Drift alerting turns "we found out from an angry customer" into "we got paged when the metric moved." Alert on the signals that actually move, not vanity metrics.

## The four drifts worth alerting on

1. **Quality drift** — your online eval scores (faithfulness, relevance, hallucination rate) trend down. The one that matters most and the one people forget to watch. Requires online evals.
2. **Cost drift** — tokens/request or spend/day creeps up (context bloat, a retry bug, a prompt that grew). Cheap to track, common, expensive to ignore.
3. **Latency / error drift** — p95 latency or error rate rises (provider slowdown, rate limits, a slow retrieval).
4. **Input drift** — production inputs move away from your eval set (new topics, new languages, longer inputs). Your evals stop being representative, so quality can drop *without* your quality metric catching it. Detect via input length/embedding-distribution shift.

## How to set it up

1. **Emit the signals** as span attributes / metrics: per-request tokens, cost, latency, error, and online eval score.
2. **Baseline them** over a stable window (e.g. last 7–14 days) to know "normal."
3. **Alert on deviation, not absolute values** — page when a metric moves meaningfully vs its own baseline (e.g. quality score down >X%, cost/request up >Y%, error rate over threshold). Absolute thresholds age badly; relative-to-baseline survives growth.
4. **Route alerts** where the team actually looks (Slack/PagerDuty), with the trace/dashboard link attached so triage is one click.
5. **Sample, don't score everything** — online eval on a % of traffic is enough to see a trend and keeps cost sane.

Most observability platforms (Langfuse, Phoenix, Opik, Datadog LLM Obs) have built-in dashboards + alerting for these — wire the signals in and set the thresholds rather than building from scratch.

## Verify

- Deliberately regress a prompt in staging and confirm the quality alert fires.
- Confirm cost/latency/error alerts fire against a baseline, not a hard-coded number.
- Confirm the alert lands where the team sees it, with a link to the offending traces.

## Anti-patterns

- Alerting on cost/latency but never on *quality* (the app silently gets dumber while staying cheap and fast).
- Absolute thresholds that either page constantly or never (tie alerts to a rolling baseline).
- Scoring 100% of traffic with LLM-as-judge (expensive; sample instead).
- Alerts nobody sees, or with no link to the trace (they get muted, then ignored).

## Grounding

Drift/monitoring for ML has a long lineage (data & concept drift); the LLM-specific additions are online LLM-as-a-judge quality scoring (Zheng et al. 2023, arXiv:2306.05685) and token/cost/latency telemetry via the OpenTelemetry GenAI semantic conventions. Open-source drift/eval monitoring: Evidently.

## Success criteria

- Quality, cost, latency/error, and input drift each have a baseline and a deviation alert.
- A staged regression fires the quality alert; alerts carry trace links and land where the team looks.
- Online scoring is sampled, keeping alerting cost sane.

## Worked example

A support agent's quality quietly drops after a provider model update.

1. Online eval (sampled 10% of traffic) shows faithfulness trending down 8% vs the 14-day baseline.
2. Cost and latency stay flat — without a quality alert, nobody would notice.
3. The alert fires with a link to the lowest-scoring traces; triage shows answers ignoring retrieved policy text.
4. The team pins the previous model version, confirms scores recover, then re-tests the new model offline.
5. Input-drift check runs in parallel: new topics are not the cause this time, ruling out distribution shift.

## Alert tuning rules

- Page on sustained deviation vs baseline, not single-request spikes.
- Every alert links to example traces and the dashboard panel that fired.
- Review thresholds monthly; mute-and-ignore is a tuning failure, not a team failure.
- Input-drift alerts trigger a dataset refresh (`build-eval-dataset`), not just a dashboard note.
- Quality alerts sample enough traffic that the trend is signal, not sampling noise.
