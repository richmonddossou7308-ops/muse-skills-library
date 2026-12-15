---
name: postman
description: Full API lifecycle management through Postman: sync OpenAPI specs to collections, generate typed client code, run API tests, create mock servers, publish documentation, audit security against OWASP Top 10, and discover APIs across workspaces. Requires the Postman MCP Server or API key for cloud features.
---

# Postman Agent Skill

## When to use
- Sync an OpenAPI spec to a Postman collection and keep them in step.
- Generate typed client code/SDKs from a spec, run collection tests.
- Create mock servers, publish API documentation, audit API security.
- Discover existing APIs/collections across Postman workspaces.

## Free tier honesty
- Postman has a free plan (account required, no card) aimed at individuals;
  team collaboration, higher mock/monitor quotas and governance are paid.
  Verify current limits on postman.com/pricing before quoting numbers.
- Cloud features need a Postman account and, for automation, an API key
  (`POSTMAN_API_KEY`) or the Postman MCP Server with OAuth/API key.
- Local-only alternatives with no account: Bruno (git-native files),
  Hoppscotch (browser/self-hosted), Insomnia (local vault). Prefer them when
  the user wants no cloud account.

## Setup check
1. Confirm the Postman MCP Server is configured, or `POSTMAN_API_KEY` is set
   in the environment (never hardcode or commit the key).
2. Verify identity/workspace access with a read-only call first
   (authenticated user, list workspaces) before creating anything.
3. Pick the target workspace explicitly; do not guess between personal/team.

## Core workflows
- Spec sync: import/update the OpenAPI file, regenerate the collection,
  preserve saved examples and test scripts where possible, report diffs.
- Collections: folders per resource, environment variables for base URL and
  tokens (`{{baseUrl}}`, `{{authToken}}`), never literal secrets in requests.
- Tests: `pm.test(...)` assertions on status, schema and key fields;
  pre-request scripts only for signing/token refresh, kept small.
- Mocks: create a mock server from saved examples; share the mock URL, note
  that free-plan mock call quotas apply.
- Docs: publish collection documentation; check examples do not leak real
  credentials or personal data.
- Security audit: check auth on every endpoint, error responses that leak
  stack traces, missing rate limiting, OWASP API Top 10 issues (broken object
  level authorization first).

## Running tests in CI
- Newman runs exported collections headlessly:
  `newman run collection.json -e staging.json --reporters cli,junit`.
- Export collection + environment JSON from Postman, commit them (secrets
  removed), and inject tokens as CI secret variables.
- Postman CLI (`postman collection run`) is the newer alternative; check
  which one the project already uses before switching.

## Guardrails
- Confirm before deleting collections, overwriting specs, or publishing docs.
- Mask tokens in logs and reports; rotate any key that was pasted in chat.

## Source
Condensed text-only recovery from Postman-Devrel/agent-skills skills/postman (566 lines, official, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.

## Environments and variables
- Scopes, narrowest wins: local/data, environment, collection, global.
- Use `{{variable}}` everywhere; initial values are shared, current values
  stay local — put secrets only in current values or a vault.
- Dynamic variables (`{{$guid}}`, `{{$timestamp}}`, `{{$randomEmail}}`)
  help generate unique test data without scripts.
- Chain requests by saving tokens/IDs from a response into environment
  variables in test scripts, then reuse them in later requests.
- Document each collection folder: purpose, auth needed, example flow.
