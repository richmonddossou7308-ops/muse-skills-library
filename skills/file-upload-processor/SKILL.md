---
name: file-upload-processor
description: "Build secure file upload functionality for a web application: upload endpoints, multipart and presigned uploads, magic-byte file validation, size limits, cloud storage integration (S3, GCS, R2) and upload status tracking. Use when the user mentions file upload, image upload, upload endpoint, multipart upload, presigned URL, S3 upload, file validation, or accepting user files. For bucket setup in depth see s3-storage."
license: Apache-2.0
---

# File Upload Processor

## When to use this skill / When NOT to use

Use to design and implement upload endpoints and validation for user files in a web app.
Not for choosing/provisioning the storage service itself (use `s3-storage`, `cloudflare-r2`, `uploadthing`, `vercel-storage`) and not for media transformation (use `cloudinary`).

Source: TerminalSkills/skills `skills/file-upload-processor/SKILL.md` (Apache-2.0), recovered as text 2026-12-11.

## Honest cost note

This skill is code guidance; storage itself still needs a provider account/keys or a self-hosted server (see `s3-storage` for free-tier notes). No upload code makes a paid service free.

## Overview

Builds secure file upload endpoints: multipart form uploads, presigned URLs for large files, file-type validation via magic bytes (not extensions), size limits, cloud storage integration, and upload status tracking. Stream where possible; buffering whole files in RAM (multer memory storage) is only acceptable for small files.

## 1. Choose upload strategy by file size

- Small (< 10 MB): stream through the server to storage, one request.
- Medium (10–100 MB): server-side streaming with progress tracking, or disk staging.
- Large (> 100 MB): presigned multipart upload, client uploads directly to storage.

## 2. File validation

Always validate by magic bytes, never trust extensions or the client `Content-Type`:

```typescript
const MAGIC_BYTES: Record<string, number[]> = {
  'image/jpeg': [0xFF, 0xD8, 0xFF],
  'image/png': [0x89, 0x50, 0x4E, 0x47],
  'application/pdf': [0x25, 0x50, 0x44, 0x46], // %PDF
};
function detectFileType(buffer: Buffer): string | null {
  for (const [type, sig] of Object.entries(MAGIC_BYTES)) {
    if (sig.every((b, i) => buffer[i] === b)) return type;
  }
  return null;
}
```

MP4 has no signature at offset 0: check bytes 4–7 spell `ftyp`. WebP needs `RIFF` at offset 0 and `WEBP` at offset 8. Also enforce: size limit, allowlisted types, per-user quota/rate limit, and re-check after direct-to-storage uploads before marking a file usable. Scan untrusted files (antivirus) when the product requires it, and strip EXIF from images when privacy matters.

## 3. Storage integration

To stream a request body to S3 without holding it in memory, pipe the parser into `Upload` from `@aws-sdk/lib-storage`; it splits into parts (5 MiB minimum except the last) uploaded concurrently, max 10,000 parts.

Key naming: `{type}/{userId}/{fileId}{ext}` with a server-generated `fileId` and the validated extension — never the client filename (path tricks and collisions).

```typescript
interface StorageService {
  upload(key: string, stream: Readable, contentType: string): Promise<string>;
  getPresignedUploadUrl(key: string, contentType: string, expiresIn: number): Promise<string>;
  getPresignedDownloadUrl(key: string, expiresIn: number): Promise<string>;
  initiateMultipartUpload(key: string): Promise<{ uploadId: string }>;
  completeMultipartUpload(key: string, uploadId: string, parts: unknown[]): Promise<void>;
}
```

## 4. Upload status tracking

Database model: `files(id UUID, user_id, original_name, storage_key, mime_type, size_bytes, status enum(uploading, uploaded, processing, processed, failed), created_at)`. Create the record as `uploading`, flip to `uploaded` only after storage confirms and validation passes.

## 5. API endpoints

```
POST   /api/files/upload            multipart form upload (< 100 MB)
POST   /api/files/presign           presigned URL for large upload
POST   /api/files/multipart/init    start multipart upload
POST   /api/files/multipart/complete
GET    /api/files/:id/status
GET    /api/files/:id/download      presigned download URL
DELETE /api/files/:id               soft delete, then purge object
```

Authenticate every endpoint; check ownership on status/download/delete.

## Example

Avatar upload route: multer with a 10 MB `fileSize` limit, magic-byte validation on the buffer, S3 `PutObject` with a generated key, database record, 413 for oversized files, 415 for disallowed types.

## Guidelines

- Stream, do not buffer, beyond small files; set limits at every layer (proxy, framework, application).
- Validate magic bytes; extensions lie.
- Clean up on failure: if the DB write fails delete the stored object; if storage fails do not create the record.
- Presigned URLs: short expiry, signed content type/length, verify the object afterwards.
- Serve private files only via short-lived signed URLs or an authorized proxy; public files via CDN with cache headers.
- Log upload metadata (user, size, type, result) without logging file contents or secrets.
