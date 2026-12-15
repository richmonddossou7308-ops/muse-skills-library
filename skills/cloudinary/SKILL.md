---
name: cloudinary
description: "Manage images and videos with Cloudinary: upload, transform, optimize and deliver via CDN. Use when a user asks to optimize images, add image transformations, implement responsive images, upload media to Cloudinary, or serve optimized assets from a CDN. Not for generic S3 buckets (use s3-storage) or ImageKit URLs (use imagekit-upload)."
license: Apache-2.0
---

# Cloudinary

## When to use this skill / When NOT to use

Use for Cloudinary uploads, URL transformations, responsive images, signed browser uploads and Next.js `next-cloudinary` integration.
Not for plain object storage without transformations (use `s3-storage` / `cloudflare-r2`), and not for ImageKit (use `imagekit-upload`).

Source: TerminalSkills/skills `skills/cloudinary/SKILL.md` (Apache-2.0), recovered as text 2026-12-11. Checked against cloudinary Node SDK 2.x and next-cloudinary 6.x.

## Honest cost note

A skill does not replace the service. Cloudinary needs an account plus `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY` and `CLOUDINARY_API_SECRET` (or `CLOUDINARY_URL`). Plans are credit-based: one credit covers about 1,000 transformations, or 1 GB of storage or bandwidth. A free plan exists (about 25 credits/month at time of writing, no card reported); verify current limits on the pricing page before promising anything. Keep the API secret server-only.

## Overview

Cloudinary is a media management platform — upload, transform, optimize, and deliver images/videos via CDN. On-the-fly transformations (resize, crop, format conversion, smart cropping) happen via URL parameters, without re-uploading.

Install: `npm install cloudinary` (and `npm install next-cloudinary` for Next.js).

## Step 1: Upload (server)

```typescript
// lib/cloudinary.ts
import { v2 as cloudinary } from 'cloudinary'
cloudinary.config({
  cloud_name: process.env.CLOUDINARY_CLOUD_NAME,
  api_key: process.env.CLOUDINARY_API_KEY,
  api_secret: process.env.CLOUDINARY_API_SECRET,
})
const result = await cloudinary.uploader.upload(filePath, {
  folder: 'products',
  transformation: [
    { width: 1200, height: 1200, crop: 'limit' },
    { quality: 'auto', fetch_format: 'auto' },
  ],
})
// result.secure_url -> https://res.cloudinary.com/<cloud>/image/upload/v.../products/sneakers.jpg
// result.public_id  -> products/sneakers
```

Warning: a transformation passed to `upload` is applied to the stored original (the original is lost). Use URL transformations when you want to keep the source.

## Step 2: URL transformations

```typescript
function getImageUrl(publicId: string, options: { width: number; height: number }) {
  return cloudinary.url(publicId, {
    width: options.width,
    height: options.height,
    crop: 'fill',
    gravity: 'auto',        // smart crop on the subject
    quality: 'auto',
    fetch_format: 'auto',   // WebP/AVIF based on browser
    dpr: 'auto',
  })
}
// -> .../image/upload/c_fill,dpr_auto,f_auto,g_auto,h_600,q_auto,w_800/v1/products/sneakers

function getSrcSet(publicId: string) {
  return [320, 640, 960, 1280, 1920]
    .map(w => `${getImageUrl(publicId, { width: w, height: Math.round(w * 0.75) })} ${w}w`)
    .join(', ')
}
```

## Step 3: Next.js integration

Set `NEXT_PUBLIC_CLOUDINARY_CLOUD_NAME` (the cloud name is public) and use `next-cloudinary`:

```tsx
import { CldImage } from 'next-cloudinary'
<CldImage src="products/sneakers" width={800} height={600} crop="fill"
  gravity="auto" alt="Product image" sizes="(max-width: 768px) 100vw, 50vw" />
```

## Step 4: Signed uploads from the browser

```typescript
// app/api/sign-upload/route.ts — server side; the secret never reaches the client
const timestamp = Math.round(Date.now() / 1000)
const paramsToSign = { timestamp, folder: 'avatars' }
const signature = cloudinary.utils.api_sign_request(paramsToSign, process.env.CLOUDINARY_API_SECRET!)
// return { timestamp, signature, apiKey, cloudName }; the client POSTs the file with these
// plus folder to https://api.cloudinary.com/v1_1/<cloud>/image/upload
```

Cloudinary rejects the request if `timestamp`/`folder` differ from what was signed.

## Examples

1. "Make product photos 800x600, smart-cropped, best format" — call `getImageUrl('products/sneakers', { width: 800, height: 600 })`; the URL contains `c_fill`, `g_auto`, `f_auto`, `q_auto`, `w_800`, `h_600`.
2. "Let users upload avatars without exposing my API secret" — create the signing route (Step 4), call it before each upload, upload straight from the browser.

## Guidelines

- Always use `quality: 'auto'` and `fetch_format: 'auto'`.
- `gravity: 'auto'` crops intelligently on the detected subject.
- Use signed uploads for user-generated content to prevent abuse of your quota.
- Set upload presets for consistent transformations across the app.
- Never expose `CLOUDINARY_API_SECRET` in client code or commits.
- Check credit usage before bulk transformations; credits are shared between storage, bandwidth and transformations.
