---
name: agent-interoperability
description: Standards for connecting AI agents to their tools and to each other — MCP for agent↔tool/context and Agent2Agent (A2A) for agent↔agent collaboration. Use when designing how agents expose or consume tools, integrating an MCP server/client, enabling cross-framework or multi-vendor agent collaboration, choosing MCP vs A2A, or reasoning about agent discovery, transports, and security. Not for building a single MCP server's tools (use mcp-builder) or in-process multi-agent orchestration patterns (use multi-agent-patterns). Specs evolve — details dated 2026-06; re-verify before building.
---

# Agent Interoperability (MCP & A2A)

Source: vezril/claude-toolkit (skills/agent-interoperability), retrieved text-only 2026-12-11. Distilled from the MCP spec revision 2025-11-25 and A2A protocol v1.0 (Linux Foundation).

## When to use this skill

- Designing how an agent exposes or consumes tools and context (MCP).
- Delegating to or collaborating with another autonomous agent from a different team, framework, or vendor (A2A).
- Choosing between MCP, A2A, or both for an integration.
- Reasoning about agent discovery (Agent Cards), transports, task lifecycles, and protocol security.

## When NOT to use this skill

- Implementing one MCP server's tool set — use `mcp-builder` / `fastmcp-server`.
- In-process multi-agent coordination inside one codebase — use `multi-agent-patterns`.
- Hardening a specific MCP server — use `mcp-server-security`.

The two open standards that let agentic systems stop being islands: **MCP** connects an agent to **tools and context**, and **A2A** connects an agent to **other agents**. The one-line mental model:

> **MCP = vertical** (model ↔ tools/data) · **A2A = horizontal** (agent ↔ agent).

They're complementary — an agent typically *uses MCP* to reach its tools and *speaks A2A* to collaborate with peer agents.

> **These specs move fast.** Versions, method names, and well-known paths have already changed once (A2A's early-2025 draft → v1.0). Treat every concrete detail here as **dated (2026-06)** and re-verify against modelcontextprotocol.io and a2a-protocol.org before building.

## MCP — Model Context Protocol (agent ↔ tool/context)

An open protocol for integration between LLM applications and external data sources and tools, inspired by the Language Server Protocol. **JSON-RPC 2.0**, stateful sessions, capability negotiation at init.

**Architecture: host / client / server.**

- **Host** — the LLM app; manages clients, enforces consent/security/authorization, coordinates the model.
- **Client** — created by the host, **1:1 with a server**, one stateful session, keeps servers isolated.
- **Server** — exposes capabilities; local process or remote service; focused and composable. Key isolation rule: *a server can't read the whole conversation or see into other servers.*

**Server-exposed primitives:** **Resources** (context/data), **Tools** (functions the model can execute — arbitrary code, so explicit user consent required), **Prompts** (templated messages/workflows).

**Client-exposed primitives:** **Sampling** (server asks the client's LLM to generate — 2025-11-25 adds tool-calling here), **Roots** (filesystem/URI boundaries), **Elicitation** (server requests structured input from the user — 2025-11-25 adds URL-mode).

**Transports:** **stdio** (client launches the server as a subprocess; newline-delimited JSON-RPC — prefer when possible) and **Streamable HTTP** (one endpoint, POST+GET, optional SSE; session via `MCP-Session-Id`, `MCP-Protocol-Version` header), which **replaces the deprecated HTTP+SSE transport**. Security: servers MUST validate `Origin` (anti DNS-rebinding) and bind to localhost when local.

**Notable in 2025-11-25:** experimental **Tasks** (durable requests + deferred retrieval — note: MCP's "Task" ≠ A2A's), tool-calling in sampling, icons metadata, elicitation overhaul + URL mode, OAuth/OIDC discovery and incremental consent, JSON Schema 2020-12 default.

## A2A — Agent2Agent (agent ↔ agent)

An open standard for communication and collaboration between AI agents from different frameworks and vendors. It lets an agent be exposed **as an agent** (autonomous, **opaque** — no exposure of internal logic/memory/tools), not crippled into a mere tool. Donated to the **Linux Foundation**; **v1.0** shipped.

**Actors:** **User** (defines the goal); **A2A Client / Client Agent** (initiates on the user's behalf); **A2A Server / Remote Agent** (an HTTP endpoint implementing A2A; an opaque black box).

**Agent Card** — a JSON metadata document describing an agent's identity, capabilities, endpoint, skills, and authentication requirements. Published at **`/.well-known/agent-card`** (early drafts used `/.well-known/agent.json`). Declares identity, service `url`, capabilities, `securitySchemes`, and skills.

**Communication elements:**

- **Task** — a stateful unit of work with a `taskId` and lifecycle (`input-required`/`auth-required` → terminal `completed`/`canceled`/`rejected`/`failed`). Terminal tasks are immutable; refinements start a **new task within the same `contextId`**.
- **Message** — one turn (role `user`/`agent`), for immediate exchanges or capability negotiation.
- **Part** — the content container: exactly one of `text` / `raw` bytes / `url` / structured `data`.
- **Artifact** — a tangible task output (id, name, Parts; can stream incrementally).
- **`contextId`** groups related tasks + messages into a session; `referenceTaskIds` links a refinement to a prior task; parallel tasks per context are allowed.

**Transport:** HTTP(S) with **JSON-RPC 2.0** as the core payload (v1.0 also has gRPC and REST/JSON bindings). Methods (v1.0): **`SendMessage`** (sync) and **`SendMessageStream`** (SSE) — early drafts used `tasks/send`/`tasks/sendSubscribe`. Three interaction modes: request/response polling, **SSE streaming**, and **push notifications** (webhook POST for long-running/disconnected work).

**Auth:** standard web security; requirements declared in the Agent Card `securitySchemes` (OIDC/OAuth/API keys); credentials in **HTTP headers, separate from A2A messages**; HTTPS throughout.

## Choosing / combining

- **Reaching a tool, data source, or capability** (database, code runner, SaaS API, file system) → **MCP**.
- **Delegating to another autonomous agent** (different team/framework/vendor; long-running, multi-turn, negotiated work) → **A2A**. Discover via Agent Card, exchange Tasks/Messages.
- **Both at once** is normal: an A2A remote agent internally uses MCP servers for its tools. Don't wrap a full agent as an MCP tool when it should be an A2A peer (you'd lose its autonomy and statefulness).

## Security (both)

- **Tools execute code / agents take actions** — require explicit **user consent** for consequential operations; keep a human in the loop.
- **Isolation** — MCP servers can't see the whole conversation or each other; A2A agents stay opaque. Preserve these boundaries.
- **Transport hardening** — validate `Origin` (MCP), HTTPS + header-based auth (A2A), OAuth/OIDC for delegated access; never put credentials in message bodies.
- **Treat tool descriptions / agent cards as untrusted input** — validate; don't let a malicious server/card drive dangerous actions.

## Anti-patterns

- Wrapping an autonomous agent as a plain MCP **tool** when it should be an A2A **peer**.
- Hard-coding the **old** well-known path (`agent.json`) or method names (`tasks/send`).
- Using the deprecated MCP HTTP+SSE transport instead of **Streamable HTTP**.
- Ignoring the consent/isolation model — auto-executing tools or letting a server see everything.
- Putting credentials in A2A message bodies instead of headers; skipping `Origin` validation in MCP.
- Building bespoke point-to-point agent integrations where A2A's discovery + standard messaging would do.

## Success criteria

- Every integration is classified MCP (tools/context), A2A (agent peer), or both, with the reason stated.
- Current paths/methods used (`/.well-known/agent-card`, `SendMessage`, Streamable HTTP) and spec versions re-verified at build time.
- Consent, isolation, Origin validation, and header-based auth are in place; no credentials in message bodies.
