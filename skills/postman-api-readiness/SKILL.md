---
name: postman-api-readiness
description: Analyze any API for AI agent compatibility: scan OpenAPI specs across 8 pillars (48 checks), score agent-readiness 0-100, and provide prioritized fix recommendations. Use when asked if an API is agent-ready or to scan an API spec.
---

# Postman API Readiness

## When to use
- "Is my API agent-ready?", "Scan my API", "Score this OpenAPI spec".
- Before exposing an API to AI agents / MCP tools.
- Prioritizing spec fixes that most improve machine usability.

## What to scan (8 pillars)
1. **Discoverability**: servers, tags, operationIds present and unique.
2. **Descriptions**: summaries/descriptions on operations, parameters, fields;
   agents rely on text, not tribal knowledge.
3. **Schemas**: typed request/response bodies, required fields marked,
   enums instead of free-text, examples for every payload.
4. **Errors**: documented 4xx/5xx with a consistent error schema.
5. **Auth**: security schemes declared per operation, scopes explained.
6. **Pagination/filtering**: consistent params, documented defaults and limits.
7. **Idempotency & safety**: which operations mutate, idempotency keys,
   confirmation-worthy destructive endpoints flagged.
8. **Versioning & stability**: version in path/header, deprecation markers.

## Scoring approach
- Run the checks against the OpenAPI document (local file or Postman spec).
- Score 0-100 overall, with per-pillar sub-scores; a high average must not
  hide a zero on auth or errors.
- Output: score, top failures with exact locations (path + operation),
  and fixes ordered by impact/effort, each with a concrete spec snippet.

## Example fix snippets
```yaml
# Before: no operationId, no description, untyped response
/users:
  get:
    responses: { '200': { description: OK } }
# After
/users:
  get:
    operationId: listUsers
    summary: List users, newest first
    parameters:
      - name: limit
        in: query
        schema: { type: integer, default: 50, maximum: 200 }
    responses:
      '200':
        description: Page of users
        content:
          application/json:
            schema: { $ref: '#/components/schemas/UserPage' }
      '401': { $ref: '#/components/responses/Unauthorized' }
```

## Honesty notes
- A readiness score measures spec quality, not runtime behaviour; verify
  against the live API before promising agent compatibility.
- Works on a local OpenAPI file with no Postman account; Postman workspace
  features (sync, mocks, monitors) need a free account and have quotas.

## Source
Condensed text-only recovery from Postman-Devrel/agent-skills skills/postman-api-readiness (235 lines, official, text-only recovery). Verify tool limits on the vendor's official pricing/docs pages before quoting them.
