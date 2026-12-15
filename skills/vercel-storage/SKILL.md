---
name: vercel-storage
description: "Vercel storage expert guidance: Blob for file uploads, Edge Config for global configuration, and Marketplace storage (Neon Postgres, Upstash Redis). Use when choosing, configuring, or using data storage with Vercel applications, adding avatar/file uploads to Vercel Blob, or migrating off sunset @vercel/postgres and @vercel/kv. Not for non-Vercel hosting (use s3-storage or cloudflare-r2)."
license: Apache-2.0
---

# Vercel Storage

## When to use this skill / When NOT to use

Use to pick storage for files, config or a database on Vercel; provision Neon/Upstash via the Marketplace; upload/list/delete files in Vercel Blob; avoid sunset packages.
Not for apps hosted elsewhere (use `s3-storage`, `cloudflare-r2`, `uploadthing`).

Source: official vercel/vercel-plugin `vercel-storage` (Apache-2.0), recovered as text 2026-12-11.

## Honest cost note

A skill does not replace the service. Vercel Blob needs a Vercel account/project and a Blob store token (`BLOB_READ_WRITE_TOKEN`, injected by Vercel). The Hobby plan includes a small free allowance (about 1 GB storage / 10 GB transfer at time of writing) and is non-commercial; beyond that Blob is billed per GB stored and transferred. Verify current pricing and plan terms.

## Provisioning order

1. Preferred: Vercel-managed Neon/Upstash through the Vercel Marketplace (`vercel integration add ...` or dashboard) — auto-provisions resources and injects env vars into the linked project.
2. Fallback: provider CLI/manual provisioning only when Marketplace is unavailable or an existing external account must be used. Then sync env vars yourself and re-run `vercel env pull .env.local --yes`.

## Vercel Blob — file storage

Fast, scalable storage for unstructured data (images, videos, documents, any files).

```bash
npm install @vercel/blob
```

```typescript
import { put, del, list, get } from '@vercel/blob'

// Upload from server (public)
const blob = await put('images/photo.jpg', file, { access: 'public' })
// blob.url -> public URL

// Upload private file, read it back server-side
const privateBlob = await put('docs/secret.pdf', file, { access: 'private' })
const privateFile = await get(privateBlob.url)

// Client upload (large files) via a token endpoint
import { upload } from '@vercel/blob/client'
const uploaded = await upload('video.mp4', file, {
  access: 'public',
  handleUploadUrl: '/api/upload',
})

// List, conditional get with ETags, delete
const { blobs } = await list()
const response = await get('images/photo.jpg', { ifNoneMatch: previousETag })
if (response.statusCode === 304) { /* not modified */ }
await del('images/photo.jpg')
```

Private access is for files that must not be publicly accessible. Do not use private access for files served publicly: delivery slows and egress costs climb. Blob delivery uses Fast Data Transfer (many cities, latency-optimized) and Blob Data Transfer (fewer hubs, volume-optimized for large assets); the system routes automatically.

Use Blob for media files, user uploads, documents and generated artifacts (PDFs, OG images) — anything you would otherwise put on S3 in a Vercel app. Validate file type/size and authenticate in the token endpoint for client uploads; add random suffixes or unique pathnames to avoid collisions and guessing.

## Edge Config — global configuration

Ultra-low-latency key-value store for application configuration, read at the edge. Not a database: built for reads, not frequent writes or user data.

```bash
npm install @vercel/edge-config
```

```typescript
import { get, getAll, has } from '@vercel/edge-config'
const isFeatureEnabled = await get('feature-new-ui')
const config = await getAll(['feature-new-ui', 'ab-test-variant', 'redirect-rules'])
const exists = await has('maintenance-mode')
```

Use for feature flags, A/B test config, redirect rules, maintenance toggles.

## Marketplace storage

`@vercel/postgres` and `@vercel/kv` are sunset; use Marketplace replacements.

Neon Postgres (replaces @vercel/postgres): serverless Postgres with branching and pooling, driver `@neondatabase/serverless` (Node.js 19+). Beware build-time crashes: `neon()` throws if `DATABASE_URL` is unset and Next.js evaluates top-level module code at build time, so initialize lazily:

```typescript
import { neon } from '@neondatabase/serverless'
let _sql: ReturnType<typeof neon> | null = null
export function getDb() {
  if (!_sql) _sql = neon(process.env.DATABASE_URL!)
  return _sql
}
```

Do not wrap the DB client in a JavaScript `Proxy`; it breaks libraries that inspect the adapter object. Drizzle Kit and tsx do not auto-load `.env.local`; source env vars or use dotenv-cli. Vercel-managed Neon CLI operations require a Neon API key.

Upstash Redis (replaces @vercel/kv): serverless Redis with Vercel billing integration, client `@upstash/redis`, provisioned via Marketplace for automatic env vars.

## Guidelines

- Files go to Blob, edge config to Edge Config, relational data to Neon, cache/queues to Upstash; do not shoehorn one into another.
- Prefer Marketplace provisioning; manual setup means you own env-var sync.
- Keep Blob tokens server-only; client uploads go through your authenticated token endpoint.
- Watch transfer costs on public media; consider a zero-egress store (`cloudflare-r2`) for read-heavy large assets.
