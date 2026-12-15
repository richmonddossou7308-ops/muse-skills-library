---
name: gcp-cloud-storage
description: "Manage Google Cloud Storage for scalable object storage: create and configure buckets, upload and organize objects, generate signed URLs, set lifecycle rules and configure access control. Use when a user asks about GCS buckets, gs:// paths, gcloud storage commands, storage classes or signed URLs on Google Cloud. Not for AWS S3 (use aws-s3) or Firebase Storage rules."
license: Apache-2.0
---

# GCP Cloud Storage

## When to use this skill / When NOT to use

Use for Google Cloud Storage buckets/objects, `gcloud storage` commands, storage classes, lifecycle, IAM and signed URLs.
Not for AWS S3 administration (use `aws-s3`), S3-compatible providers in general (use `s3-storage`), or Firebase app storage rules.

Source: TerminalSkills/skills `skills/gcp-cloud-storage/SKILL.md` (Apache-2.0), recovered as text 2026-12-11.

## Honest cost note

A skill does not replace the service. GCS needs a Google Cloud account/project with billing enabled for most use; any free allowance is limited and time-bound, and egress is billed. Verify current pricing and free-tier terms before promising anything. Keep service-account keys server-only; prefer workload identity / ADC over downloaded keys.

## Overview

Google Cloud Storage is a unified object storage service with global edge caching, multiple storage classes (Standard, Nearline, Coldline, Archive), strong consistency, and integration with all GCP services.

## Core concepts

- Bucket: globally unique container, scoped to a project and location.
- Object: a file with metadata, identified by name (path) within a bucket.
- Storage class: Standard, Nearline (30d minimum), Coldline (90d), Archive (365d) — cheaper storage, retrieval costs and minimum durations apply.
- Signed URL: time-limited URL for access without credentials.
- Lifecycle rule: automatic actions based on age, class or conditions.
- IAM / ACL: with uniform bucket-level access, only IAM applies (recommended).
- Soft delete: enabled by default with 7-day retention; deleted objects can be restored during that window and are billed meanwhile.

## Bucket operations

```bash
gcloud storage buckets create gs://northwind-assets-prod \
  --location=us-central1 \
  --default-storage-class=STANDARD \
  --uniform-bucket-level-access

gcloud storage ls
gcloud storage buckets describe gs://northwind-assets-prod
```

Choose location near your users/compute; multi-region costs more but serves globally. Bucket names are globally unique and cannot be renamed.

## Object operations

```bash
gcloud storage cp ./report.pdf gs://northwind-assets-prod/reports/report.pdf
gcloud storage rsync ./dist gs://northwind-assets-prod/static --recursive
gcloud storage ls gs://northwind-assets-prod/reports/
gcloud storage rm gs://northwind-assets-prod/reports/old.pdf
```

Set content type and cache control on upload for web assets (`--content-type`, `--cache-control`). Use object versioning only with a lifecycle rule expiring noncurrent versions, or storage bills grow silently.

## Signed URLs

Generate V4 signed URLs server-side for temporary upload (PUT) or download (GET), with short expiry and, for uploads, a fixed content type. Anyone holding the URL can use it until expiry. In code, use the official client library (`@google-cloud/storage`, `google-cloud-storage` for Python) with Application Default Credentials; do not embed service-account JSON in the repo or client.

## Lifecycle and cost control

Typical rules: transition backups to Nearline/Coldline/Archive by age, delete temp prefixes after N days, abort incomplete multipart uploads, expire noncurrent versions. Model retrieval fees and minimum storage durations before moving data to colder classes.

## Access control

- Uniform bucket-level access on; grant IAM roles (`roles/storage.objectViewer`, `roles/storage.objectAdmin`) at bucket or project level, least privilege.
- Public access only for dedicated public buckets, ideally behind Cloud CDN; enable public access prevention elsewhere.
- Separate buckets per environment and per sensitivity level; audit with IAM policy checks.

## Examples

1. Static assets bucket: Standard class, uniform access, public read via CDN, cache-control headers, lifecycle to delete old build prefixes.
2. Private user uploads: private bucket, signed PUT URLs after auth, signed GET URLs for download, lifecycle cleanup of abandoned uploads.

## Guidelines

- Never make a bucket public to "fix" a permission error; grant the right IAM role or use signed URLs.
- Watch egress and retrieval charges; they dominate bills for read-heavy or cold data.
- Test lifecycle rules on a test bucket first; deletion rules are destructive.
- Keep keys out of code: ADC, workload identity, or secret manager only.

## Verification checklist
- Confirm bucket location, class and uniform access after creation.
- Upload a test object and read it back with the intended identity.
- Confirm a signed URL works before expiry and fails after expiry.
- Confirm public access prevention is on for private buckets.
- Review lifecycle rules in dry-run terms before applying deletions.
