---
name: cloudflare-r2
description: "Manage Cloudflare R2 buckets, objects, lifecycle and signed URLs: S3-compatible object storage with zero egress fees. Use for low-egress object storage, media delivery, replacing AWS S3 for read-heavy workloads, Workers R2 bindings, or presigned uploads to R2. Not for image transformations (use cloudinary or imagekit-upload) or self-hosting (use minio)."
---

# Cloudflare R2

## When to use this skill / When NOT to use

Use for storing user uploads, media, backups or static assets on R2; serving files at the edge via Workers or public bucket access; avoiding S3 egress costs; multi-cloud S3-compatible storage.
Not for on-the-fly image transformation (use `cloudinary` / `imagekit-upload`) and not for self-hosted storage (use `minio`).

Source: sickn33/antigravity-awesome-skills `skills/cloudflare-r2/SKILL.md`, recovered as text 2026-12-11.

## Honest cost note

A skill does not replace the service. R2 needs a Cloudflare account with R2 enabled and API tokens for S3 access. A permanent free tier exists (about 10 GB storage, 1M Class A and 10M Class B operations/month, zero egress fees at time of writing); beyond that storage is billed per GB with no egress charge. Verify current pricing before promising limits. Note: enabling R2 may require accepting billing terms even for the free tier.

## Prerequisites

- Cloudflare account with R2 enabled (dashboard > R2).
- Wrangler CLI v3+: `npm install -g wrangler`, authenticated via `wrangler login` or `CLOUDFLARE_API_TOKEN`.
- For S3 API access: R2 API token under R2 > Manage R2 API Tokens, scoped to specific buckets when possible.

## Bucket management with Wrangler

```bash
npx wrangler r2 bucket create app-assets
npx wrangler r2 bucket create eu-uploads --location=eu
npx wrangler r2 bucket list
npx wrangler r2 bucket delete old-bucket   # bucket must be empty
```

## Object operations

```bash
npx wrangler r2 object put app-assets/images/logo.png --file=./logo.png
npx wrangler r2 object put app-assets/data/report.json --file=./report.json --content-type="application/json"
npx wrangler r2 object get app-assets/images/logo.png --file=./downloaded-logo.png
npx wrangler r2 object delete app-assets/images/old-logo.png
npx wrangler r2 object head app-assets/images/logo.png
```

## S3-compatible API access

R2 supports the S3 API, so AWS CLI, boto3 and s3cmd work. Endpoint: `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`, region `auto`.

```bash
export R2_ENDPOINT="https://<ACCOUNT_ID>.r2.cloudflarestorage.com"
aws s3 ls --endpoint-url=$R2_ENDPOINT --profile=r2
aws s3 sync ./dist s3://app-assets/static/ --endpoint-url=$R2_ENDPOINT --profile=r2
aws s3 cp ./backup.tar.gz s3://app-assets/backups/backup.tar.gz --endpoint-url=$R2_ENDPOINT --profile=r2
```

```python
import boto3, os
s3 = boto3.client(
    "s3",
    endpoint_url=os.environ["R2_ENDPOINT"],
    aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
    aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
    region_name="auto",
)
s3.upload_file("./report.pdf", "app-assets", "reports/report.pdf")
url = s3.generate_presigned_url(
    "get_object",
    Params={"Bucket": "app-assets", "Key": "reports/report.pdf"},
    ExpiresIn=3600,
)
response = s3.list_objects_v2(Bucket="app-assets", Prefix="images/", MaxKeys=100)
```

Keep access keys in environment variables, never in code or commits.

## Worker bindings

Bind buckets to Workers/Pages Functions for server-side access without API tokens:

```toml
# wrangler.toml
name = "asset-worker"
main = "src/index.ts"
compatibility_date = "2024-09-01"

[[r2_buckets]]
binding = "ASSETS"
bucket_name = "app-assets"

[[r2_buckets]]
binding = "UPLOADS"
bucket_name = "user-uploads"
```

In the Worker, use `env.ASSETS.get(key)`, `.put(key, body)`, `.delete(key)`, `.list({ prefix })`. For browser uploads, generate presigned URLs server-side or accept the upload in a Worker after auth checks; never expose R2 secret keys to the browser.

## Public access and CORS

Public bucket access (r2.dev subdomain or custom domain) is for assets meant to be world-readable; keep user/private files in a private bucket served via signed URLs or a Worker. Configure bucket CORS explicitly for browser PUT/GET from your app origins, with the exact methods and headers used.

## Guidelines

- Zero egress does not mean zero cost: storage and operations beyond the free tier are billed; set lifecycle rules for temp files and old versions.
- Scope API tokens to one bucket and least privilege (read-only where possible).
- Test S3-compatible operations against R2 itself: checksums, lifecycle and CORS behavior can differ from AWS S3.
- Use meaningful key prefixes (`users/<id>/...`, `backups/<date>/...`) to make listing, lifecycle and per-user cleanup easy.
