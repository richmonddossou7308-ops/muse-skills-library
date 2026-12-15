---
name: s3-storage
description: "Manages S3-compatible object storage across providers (AWS S3, MinIO, Cloudflare R2, DigitalOcean Spaces, Backblaze B2, Wasabi, Supabase Storage): buckets, upload/download, presigned URLs, multipart uploads, lifecycle, versioning, CORS and access control with AWS SDK v3. Use when the user wants to create buckets, upload files, configure presigned URLs or build file management on an S3-compatible API. Not for media transformations (use cloudinary)."
license: Apache-2.0
---

# S3-Compatible Storage

## When to use this skill / When NOT to use

Use for bucket operations, file upload/download, presigned URLs, multipart uploads, lifecycle policies, versioning, CORS and event notifications on any S3-compatible endpoint.
Not for image/video transformation (use `cloudinary` / `imagekit-upload`), not for a typed upload UI service (use `uploadthing`), and see `aws-s3` for AWS-specific administration, `cloudflare-r2` for R2 specifics, `minio` for self-hosting.

Source: TerminalSkills/skills `skills/s3-storage/SKILL.md` (Apache-2.0), recovered as text 2026-12-11.

## Honest cost note

A skill does not replace the service. Every managed provider needs an account and access keys. Free tiers vary: Cloudflare R2 and Backblaze B2 have permanent free allowances (about 10 GB), Supabase Storage about 1 GB on its free plan, while AWS S3 free storage is time-limited for new accounts and egress is billed per GB. Self-hosted MinIO avoids provider fees but you run the server. Verify current pricing per provider.

## Client setup (AWS SDK v3, works with any endpoint)

```typescript
import { S3Client } from '@aws-sdk/client-s3';

// AWS S3 (env vars or IAM role)
const s3 = new S3Client({ region: 'us-east-1' });

// MinIO (self-hosted)
const minio = new S3Client({
  region: 'us-east-1',
  endpoint: 'http://localhost:9000',
  credentials: {
    accessKeyId: process.env.MINIO_ACCESS_KEY!,
    secretAccessKey: process.env.MINIO_SECRET_KEY!,
  },
  forcePathStyle: true,
});

// Cloudflare R2: region 'auto', endpoint https://<ACCOUNT_ID>.r2.cloudflarestorage.com
```

Checksum gotcha: current AWS SDK for JavaScript v3 computes a CRC32 checksum on uploads by default (`requestChecksumCalculation` = `WHEN_SUPPORTED`). AWS accepts it; some compatible services reject or mishandle it. If PutObject/multipart fails on a compatible endpoint with checksum errors, set `requestChecksumCalculation: 'WHEN_REQUIRED'` and `responseChecksumValidation: 'WHEN_REQUIRED'`.

Python (boto3) works the same way with `endpoint_url` set for non-AWS providers.

## File operations

```typescript
import {
  PutObjectCommand, GetObjectCommand, DeleteObjectCommand,
  DeleteObjectsCommand, ListObjectsV2Command, CopyObjectCommand,
} from '@aws-sdk/client-s3';

await s3.send(new PutObjectCommand({
  Bucket: 'app-assets', Key: 'users/42/avatar.png', Body: buffer, ContentType: 'image/png',
}));
const list = await s3.send(new ListObjectsV2Command({ Bucket: 'app-assets', Prefix: 'users/42/' }));
await s3.send(new DeleteObjectCommand({ Bucket: 'app-assets', Key: 'users/42/avatar.png' }));
```

Always set `ContentType` explicitly; S3 defaults to `application/octet-stream`. Use server-generated keys (`{type}/{userId}/{fileId}{ext}`), never the client-supplied filename, to avoid collisions and path tricks.

## Presigned URLs

Generate presigned PUT URLs server-side after authentication and validation of type/size, with short expiry. The signed `ContentType` is part of the signature: the browser PUT must send the same `Content-Type` header or S3 returns `SignatureDoesNotMatch`. Sign `ContentLength` too when you must enforce an exact size. Presigned GET URLs serve private files temporarily; anyone with the link can use it until expiry, so keep expiries short for sensitive files.

## Multipart uploads

For large files use multipart (parts of at least 5 MiB except the last, max 10,000 parts) via `@aws-sdk/lib-storage` `Upload` for streams, or presigned part URLs for direct browser uploads with resume. Abort incomplete multipart uploads with a lifecycle rule so abandoned parts do not bill forever.

## Buckets, lifecycle, versioning, CORS

- Keep buckets private by default; public read only for dedicated public assets, ideally behind a CDN.
- Lifecycle rules: expire temp prefixes, transition cold data to cheaper classes (where supported), abort incomplete multipart uploads.
- Versioning protects against overwrites/deletes but bills for every version; pair with lifecycle expiration of noncurrent versions.
- CORS: allow only your app origins, methods (PUT/GET/HEAD) and headers actually used for browser uploads.
- Access control: least-privilege keys/policies per application and bucket; test that a scoped key cannot reach other buckets.

## Examples

1. Avatar upload system: presigned PUT with image type/size checks, key `avatars/{userId}/{fileId}.png`, store the key in the database, serve via CDN or presigned GET.
2. Local MinIO in development, real S3/R2 in production: one storage module, endpoint and credentials from env vars, `forcePathStyle` only where needed.

## Guidelines

- Always use `forcePathStyle: true` for MinIO and self-hosted stores.
- Test against the real endpoint: checksums, lifecycle and CORS differ between compatible services.
- Never expose secret keys to the browser; presigning happens server-side.
- Clean up on failure: if the database write fails, delete the object; if the upload fails, do not create the record.
- Watch egress pricing when choosing a provider for read-heavy public files.
