---
name: imagekit-upload
description: "Upload images and other media to the ImageKit.io Media Library via the server-side Upload File V2 API, return CDN URLs, and compress/resize plus convert PNG/JPG to WebP via pre-transformation on upload. Use when the user asks to upload to ImageKit, ImageKit CDN, ik.imagekit.io, or host/optimize images with ImageKit. Not for Cloudinary (use cloudinary) or plain buckets (use s3-storage)."
---

# ImageKit Upload

## When to use this skill / When NOT to use

Use to upload local files or remote URLs to ImageKit, get `ik.imagekit.io` CDN URLs, and build delivery URL transformations.
Not for Cloudinary (use `cloudinary`) and not for generic object storage without image optimization (use `cloudflare-r2` / `s3-storage`). For building transformation URLs through the official ImageKit DevTools MCP tool, see `imagekit-transformation-builder`.

Source: sherotree/sherotree.github.io `.agents/skills/imagekit-upload/SKILL.md`, recovered as text 2026-12-11, adapted: the bundled `scripts/upload.py` is not included here, so use the raw curl / SDK forms below.

## Honest cost note

A skill does not replace the service. ImageKit needs an account and API keys (`IMAGEKIT_PRIVATE_KEY`, server-only). A free plan exists (about 20 GB bandwidth/month and a few GB of DAM storage at time of writing; transformations are not charged separately); functionality can pause mid-month if limits are exceeded. Verify current limits on imagekit.io/pricing.

## Prerequisites

1. Create an account at https://imagekit.io/
2. Copy keys from the dashboard developer API keys page.
3. Provide `IMAGEKIT_PRIVATE_KEY` via process env or the app `.env` / `.env.local`. Optional: `IMAGEKIT_PUBLIC_KEY`, `IMAGEKIT_URL_ENDPOINT` (https://ik.imagekit.io/<id>), `IMAGEKIT_FOLDER` default folder.
4. Never commit private keys; keep them server-side only. Server auth is HTTP Basic Auth with the private key; JWT tokens are only for client-side uploads.

## Upload via curl (Upload File V2)

```bash
curl -sS -X POST "https://upload.imagekit.io/api/v2/files/upload" \
  -u "$IMAGEKIT_PRIVATE_KEY:" \
  -F "file=@./photo.jpg" \
  -F "fileName=photo.webp" \
  -F "folder=/uploads" \
  -F 'transformation={"pre":"w-1600,h-1600,c-at_max,q-82,f-webp"}'
```

For a remote file, pass the public URL as the `file` field value instead of `@path`, and set `fileName` explicitly. Useful extra fields: `tags` (comma-separated), `isPrivateFile=true`, `useUniqueFileName=false`, `overwriteFile=true`.

## Compression on upload (pre-transformation)

Default recipe for PNG/JPG: `w-1600,h-1600,c-at_max,q-82,f-webp` — fit inside 1600x1600 without enlarging (`c-at_max`), quality 82, convert to WebP (rename the file suffix to `.webp` too). For SVG/GIF/already-WebP, drop `f-webp`. Skip the transformation entirely when the user needs the lossless original; keep format but compress by dropping only `f-*`. Do not compress locally first — use the API pre-transformation, which is applied before storage and is synchronous for images. Compare response `size` with the local file to report savings.

## Agent workflow

1. Ensure `IMAGEKIT_PRIVATE_KEY` exists in env or `.env`; if missing, stop and ask the user to create the free account and provide the key through the secure flow — never ask for it in plain chat if a secure option exists.
2. Pass a local path or `https://` URL as source; normalize destination folders to start with `/`.
3. Apply the default pre-transformation unless the user asked for the original.
4. Return at least `url`, `fileId`, `name`, `filePath`, and `size` when present. Store `fileId` if deletion/update may be needed later.
5. Never print or commit the private key.

## Response fields

```json
{
  "fileId": "...",
  "name": "photo.webp",
  "url": "https://ik.imagekit.io/<id>/path/photo.webp",
  "thumbnailUrl": "https://ik.imagekit.io/<id>/...",
  "filePath": "/path/photo.webp",
  "fileType": "image",
  "height": 1200,
  "width": 800,
  "size": 12345
}
```

Use `url` for delivery.

## URL transforms after upload

Append path transforms to the delivered URL, no re-upload needed:

```
https://ik.imagekit.io/<id>/tr:w-800,h-600,c-at_max,q-80,f-auto/<filePath>
```

| Param | Example | Purpose |
|---|---|---|
| `w` / `h` | `w-800,h-600` | Resize |
| `c` | `c-maintain_ratio`, `c-at_max` | Crop/fit |
| `q` | `q-80` | Quality |
| `f` | `f-auto`, `f-webp` | Format |
| `bl` | `bl-10` | Blur |

## Node / Next.js integration

```bash
npm i @imagekit/nodejs
```

```typescript
import ImageKit from "@imagekit/nodejs";
import fs from "node:fs";
const client = new ImageKit({ privateKey: process.env.IMAGEKIT_PRIVATE_KEY! });
const result = await client.beta.v2.files.upload({
  file: fs.createReadStream("./photo.jpg"),
  fileName: "photo.webp",
  folder: "/uploads",
  transformation: { pre: "w-1600,h-1600,c-at_max,q-82,f-webp" },
});
```

## Security rules

- Never expose `IMAGEKIT_PRIVATE_KEY` in client code, commits, or chat logs.
- Server-side upload only with Basic auth; for browser uploads generate auth parameters on a backend.
- Official companion skills/MCP: imagekit-developer/skills (DAM and Admin MCP need sign-in; DevTools MCP needs no auth).
