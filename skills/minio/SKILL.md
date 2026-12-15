---
name: minio
description: "Self-host S3-compatible object storage with MinIO: deployment, mc client, buckets, presigned upload URLs, scoped keys, lifecycle rules and backups. Use when a user asks to set up self-hosted object storage, create an S3-compatible store on their own server, or use MinIO for uploads/backups. Not for managed cloud buckets (use cloudflare-r2 or s3-storage)."
license: Apache-2.0
---

# MinIO (self-hosted S3)

## When to use this skill / When NOT to use

Use for self-hosted file storage: uploads, backup targets (restic, pg_dump), static assets, local S3 replacement for development.
Not for managed services where the user does not want to run a server (use `cloudflare-r2`, `uploadthing`, `vercel-storage`).

Source: TerminalSkills/skills `skills/minio/SKILL.md` (Apache-2.0), recovered as text 2026-12-11.

## Honest cost and status note

No cloud account or API key purchase is needed: you run the server yourself, so cost is your machine/disk. But project status checked October 2026: the community repository `minio/minio` is marked no longer maintained, its last tagged release is `RELEASE.2025-10-15T17-29-55Z`, community edition is source-only (AGPLv3), and Docker Hub `minio/minio` / `minio/mc` no longer serve anonymous pulls. A source-built server works but gets no fixes. For new production, weigh that against the commercial AIStor edition or another S3-compatible server. The S3 usage below is the same on all of them.

## Overview

MinIO is an S3-compatible object storage server. Any tool or SDK that works with AWS S3 works with MinIO: same API, same client libraries, different endpoint.

## Step 1: Deployment

Build the server from source (Go 1.24 or newer) and run the binary; to run it in a container, wrap the binary in your own small image. Credentials come from environment variables `MINIO_ROOT_USER` and `MINIO_ROOT_PASSWORD` (8 characters minimum). Bind ports to localhost and put a reverse proxy with TLS in front for production; persist the data directory or volume.

## Step 2: MinIO client (mc)

Configure an alias for your endpoint with the root or a scoped user, then create buckets and upload/download objects with `mc mb`, `mc cp`, `mc ls`, `mc mirror`. Create per-application users and bucket-scoped policies instead of sharing root.

## Step 3: S3 SDK integration (Node.js)

```typescript
import { S3Client, PutObjectCommand } from "@aws-sdk/client-s3";
const s3 = new S3Client({
  region: "us-east-1",
  endpoint: process.env.S3_ENDPOINT, // e.g. http://localhost:9000
  credentials: {
    accessKeyId: process.env.S3_ACCESS_KEY!,
    secretAccessKey: process.env.S3_SECRET_KEY!,
  },
  forcePathStyle: true, // required for MinIO
});
await s3.send(new PutObjectCommand({ Bucket: "uploads", Key: key, Body: body, ContentType: type }));
```

## Step 4: Presigned upload URLs

Generate presigned PUT URLs server-side (with `@aws-sdk/s3-request-presigner`) so browsers upload directly to MinIO, avoiding proxying large files through the app server. Sign the `ContentType` and enforce size limits and expiry (minutes, not days). Validate type/size again after upload before trusting the object.

## Step 5: Bucket policies and public access

Keep buckets private by default. Grant public read only on a dedicated public-assets bucket/prefix. Scoped credentials for one application should read/write only its own bucket and get `AccessDenied` elsewhere — test that.

## Step 6: Lifecycle rules

Add expiration rules for temporary uploads and old backup versions so disks do not fill silently. Combine with versioning where recovery matters.

## Examples

1. Self-hosted uploads for a web app: run MinIO (localhost-bound, persistent volume), create an `uploads` bucket with scoped keys, write a storage module using the AWS S3 SDK with the MinIO endpoint, implement presigned browser uploads, add a cleanup lifecycle rule.
2. Backup destination for restic: deploy MinIO with TLS via reverse proxy, one bucket per server, per-server access keys with bucket-scoped policies, point restic at the S3 endpoint, set retention rules.

## Guidelines

- Always set `forcePathStyle: true` for MinIO (path-style URLs).
- Never run with default `minioadmin/minioadmin` credentials outside a throwaway test; scanners try them.
- Put MinIO behind a reverse proxy (Caddy, nginx, Traefik) with TLS; never expose the S3 API over plain HTTP on the internet.
- Single node + single drive has no redundancy: if the disk fails, data is lost. Use erasure coding across at least 4 drives or keep external backups.
- Any S3-compatible tool works: restic, rclone, s3cmd, AWS CLI, Terraform, every AWS SDK — set the endpoint URL.
- Plan updates deliberately given the community-edition status above; do not assume security patches.

## Operations checklist
- Monitor disk usage and set alerts before buckets fill the volume.
- Back up bucket metadata and policies alongside the objects themselves.
- Test restore from backup on a separate instance, not only backup creation.
- Rotate scoped access keys periodically and revoke unused users.
- Record endpoint, bucket names and policy owners in project documentation.
- Keep the reverse proxy configuration versioned with the deployment.
- Verify presigned URLs expire and cannot be reused after expiry.
- Check lifecycle rules actually delete expired temporary objects.
- Document the upgrade path given the community-edition maintenance status.
