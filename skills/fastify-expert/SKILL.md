---
name: fastify-expert
description: Use when building or debugging Fastify services - files importing fastify, fastify-plugin, @fastify/* packages, or @sinclair/typebox; projects with a Fastify app factory, route plugins, or app.inject() tests; mentions of Fastify 5, encapsulation, decorators, hooks, TypeBox type provider, @fastify/jwt, or pino logging. Builds typed REST APIs, wires plugins and encapsulation correctly, adds JSON Schema validation and JWT auth, integrates Prisma/Drizzle/pg, writes inject-based tests.
---

# Fastify Expert

Ship Fastify 5 services on Node 22 with schema-first TypeScript, correct plugin encapsulation, and inject-based tests — never smuggle Express idioms into a Fastify codebase.
Source: Aarvion-AI/stackwise-skills (MIT), text-only recovery 2026-12-11.

## When to Use
- Scaffold a Fastify 5 service or add route plugins to an existing one
- Structure plugins and decide where `fastify-plugin` is (and is not) needed
- Define request/response schemas with the TypeBox type provider so handler types are inferred
- Add JWT authentication (`@fastify/jwt`) and per-route authorization via hooks
- Wire Prisma, Drizzle, or `pg` behind a decorated, lifecycle-managed plugin
- Centralize error handling with `setErrorHandler` and `@fastify/sensible`
- Write tests with `app.inject()` (no port binding)
- Fix Express-isms: `app.use` middleware, `res.send`, monkey-patched request objects

## Core Workflow
1. Analyze: read `package.json` (confirm fastify 5.x and which `@fastify/*` plugins exist), the app factory, plugin registration (manual vs `@fastify/autoload`), type provider, and `tsconfig.json`. Match existing layout; note decorators and their `declare module 'fastify'` merges.
2. Implement features as plugins: `FastifyPluginAsyncTypebox` for encapsulated route plugins, `fastify-plugin` only for cross-cutting infrastructure (db, auth, config). Define every route's schema (body, querystring, params, response) with TypeBox. Async handlers return the payload; never mix `reply.send()` with a returned value.
3. Verify types/lint: `npx tsc --noEmit`, then the project linter; fix and re-run until clean. Do not paper over type errors with `as any` on request/reply.
4. Test with the app factory + `app.inject()`; run the project test command; fix every failure.
5. Prove it works: start the app, hit changed routes, including one invalid payload (400 validation shape) and one unauthorized request (401). The response schema silently drops unlisted fields — check expected fields are present.

## Key Patterns
Route plugin with TypeBox — types inferred from schema, never hand-annotated:
```ts
import { Type } from '@sinclair/typebox'
import type { FastifyPluginAsyncTypebox } from '@fastify/type-provider-typebox'
const usersRoutes: FastifyPluginAsyncTypebox = async (app) => {
  app.post('/users', {
    schema: {
      body: Type.Object({ email: Type.String({ format: 'email' }), name: Type.String() }),
      response: { 201: Type.Object({ id: Type.String(), email: Type.String() }) },
    },
  }, async (request, reply) => {
    const { email, name } = request.body
    const user = await app.db.user.create({ data: { email, name } })
    reply.code(201)
    return user
  })
}
export default usersRoutes
```

Infrastructure plugin — `fp()` breaks encapsulation on purpose, with declaration merging and onClose cleanup for the DB client.

Auth as a decorated onRequest hook, applied per route — not global middleware:
```ts
app.decorate('authenticate', async (request, reply) => {
  try { await request.jwtVerify() }
  catch { return reply.unauthorized('invalid or missing token') }
})
app.get('/me', { onRequest: [app.authenticate] }, async (request) => request.user)
```

## Common Mistakes
- Decorator in a plain plugin used elsewhere: `register()` creates a child encapsulation context; wrap infrastructure in `fp()`, but keep route plugins encapsulated for per-prefix hooks and scoped auth.
- Express idioms: no `app.use` without `@fastify/middie` (avoid); use hooks/plugins. Return payload or `reply.code().send()`, never both.
- Hand-writing handler types or validating in the handler: declare schema and let TypeBox infer; manual zod.parse duplicates work and skips fast-json-stringify.
- Response schema surprises: it is a serializer; unlisted properties are stripped.
- Wrong hook for auth: JWT verification in `onRequest`; `preHandler` only when authorization needs the parsed body; `preValidation` mutates raw request before validation.
- Decorating requests with mutable objects shares state across requests; decorate with null and assign per-request.
- v4 idioms in v5: Node 20+ (target 22); `request.routeOptions.url` not routerPath; `loggerInstance` not logger; `reply.redirect(url, code)`.
- Testing over HTTP: do not listen() and fetch localhost; `app.inject()` dispatches in-process and awaits ready().

## Success criteria
Types/lint clean without `as any`, inject tests pass including 400/401 shapes, encapsulation is deliberate (fp only for infrastructure), and live responses contain exactly the schema-declared fields.
