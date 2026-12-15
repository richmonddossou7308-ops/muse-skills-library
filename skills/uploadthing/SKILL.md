---
name: uploadthing
description: "Adds type-safe file uploads to TypeScript apps with UploadThing, a hosted file upload and storage service. Use when a user asks to implement file uploads, handle image uploads in Next.js, add drag and drop file upload, or integrate S3-backed file storage without managing infrastructure. Not for media transformations (use cloudinary) or self-hosted storage (use minio)."
license: Apache-2.0
---

# UploadThing

## When to use this skill / When NOT to use

Use for typed upload routes, `UploadButton`/`UploadDropzone`, auth-in-middleware and server-side file management with UploadThing v7.
Not for image/video transformation pipelines (use `cloudinary` / `imagekit-upload`), and not when the user wants full control of their own bucket (use `s3-storage` with presigned URLs).

Source: TerminalSkills/skills `skills/uploadthing/SKILL.md` (Apache-2.0), recovered as text 2026-12-11. Checked against uploadthing 7.7.x and @uploadthing/react 7.3.x.

## Honest cost note

A skill does not replace the service. UploadThing needs an account, an app in the dashboard, and `UPLOADTHING_TOKEN` (server-only). At time of writing the free plan had 2 GB of storage and paid plans started around $10/month for 100 GB; private files (`acl: "private"`) need a paid plan. Verify on uploadthing.com/pricing.

## Overview

You define a typed file router on your server (allowed types, size/count limits, auth in middleware), the client uploads directly to UploadThing storage, and your server is notified on completion. React, Solid, Vue, Svelte and vanilla clients exist.

## Step 1: Install and token

```bash
npm install uploadthing @uploadthing/react
```

Create an app in the UploadThing dashboard and put its token in `.env.local` as `UPLOADTHING_TOKEN`. In v7 this replaced the old `UPLOADTHING_SECRET` + `UPLOADTHING_APP_ID` pair. Never expose it to the browser.

## Step 2: File router (Next.js App Router)

```typescript
// app/api/uploadthing/core.ts
import { createUploadthing, type FileRouter } from "uploadthing/next";
import { UploadThingError } from "uploadthing/server";
import { auth } from "@/lib/auth";
import { db } from "@/lib/db";

const f = createUploadthing();

export const ourFileRouter = {
  avatarUploader: f({ image: { maxFileSize: "2MB", maxFileCount: 1 } })
    .middleware(async ({ req }) => {
      const session = await auth(req);
      if (!session) throw new UploadThingError("Not signed in");
      return { userId: session.user.id };
    })
    .onUploadComplete(async ({ metadata, file }) => {
      await db.user.update({ where: { id: metadata.userId }, data: { avatarUrl: file.ufsUrl } });
      return { avatarUrl: file.ufsUrl };
    }),
  documentUploader: f({
    pdf: { maxFileSize: "16MB", maxFileCount: 5 },
    "application/msword": { maxFileSize: "16MB", maxFileCount: 5 },
  })
    .middleware(async ({ req }) => {
      const session = await auth(req);
      if (!session) throw new UploadThingError("Not signed in");
      return { userId: session.user.id };
    })
    .onUploadComplete(async ({ metadata, file }) => {
      await db.document.create({
        data: { name: file.name, url: file.ufsUrl, size: file.size, userId: metadata.userId },
      });
    }),
} satisfies FileRouter;

export type OurFileRouter = typeof ourFileRouter;
```

Route config: type keys are `image`, `video`, `audio`, `pdf`, `text`, `blob` or any MIME type. `maxFileSize` takes strings like `"4MB"` (defaults: 4MB images/PDFs, 16MB video, 8MB audio). `maxFileCount` defaults to 1. Also available: `minFileCount`, `contentDisposition`, `acl`. Use `file.ufsUrl`; `file.url` is deprecated in v7.

## Step 3: Route handler

```typescript
// app/api/uploadthing/route.ts
import { createRouteHandler } from "uploadthing/next";
import { ourFileRouter } from "./core";
export const { GET, POST } = createRouteHandler({ router: ourFileRouter });
```

Other frameworks use their adapter (`uploadthing/express`, `/fastify`, `/h3`, `/remix`) with `createUploadthing` from that path.

## Step 4: Typed components

```typescript
// utils/uploadthing.ts
import { generateUploadButton, generateUploadDropzone } from "@uploadthing/react";
import type { OurFileRouter } from "@/app/api/uploadthing/core";
export const UploadButton = generateUploadButton<OurFileRouter>();
export const UploadDropzone = generateUploadDropzone<OurFileRouter>();
```

Styles: Tailwind v3 wrap config in `withUt` from `uploadthing/tw`; Tailwind v4 import `uploadthing/tw/v4`; without Tailwind import `@uploadthing/react/styles.css`. In the root layout render `<NextSSRPlugin routerConfig={extractRouterConfig(ourFileRouter)} />` before children.

```tsx
"use client";
import { UploadButton } from "@/utils/uploadthing";
export function AvatarUpload() {
  return (
    <UploadButton endpoint="avatarUploader"
      onClientUploadComplete={(res) => console.log("Uploaded:", res[0].ufsUrl)}
      onUploadError={(error) => console.error("Upload failed:", error.message)} />
  );
}
```

For custom UI use `generateReactHelpers<OurFileRouter>()` and its `useUploadThing("avatarUploader")` hook (`startUpload`, `isUploading`, `routeConfig`).

## Step 5: Server-side file management

```typescript
import { UTApi } from "uploadthing/server";
const utapi = new UTApi(); // reads UPLOADTHING_TOKEN
await utapi.deleteFiles(["<file-key>_avatar.jpg"]);
const result = await utapi.uploadFiles(new File([pdfBytes], "invoice-2041.pdf"));
```

`UTApi` also lists, renames and signs URLs (`generateSignedURL` for private files). Files are served at `https://<APP_ID>.ufs.sh/f/<FILE_KEY>`; the older `utfs.io` host still works but is not recommended.

## Examples

1. Avatar max 2 MB for signed-in users: `avatarUploader` above plus the button; an oversized photo is rejected in the browser, a valid one stores `file.ufsUrl` via `onUploadComplete`.
2. Up to 5 PDF contracts: `documentUploader` with a dropzone; a `.png` is refused by the type check.

## Guidelines

- Always authenticate in `.middleware`; without it anyone who finds the endpoint can upload to your quota.
- `onUploadComplete` runs on your server; keep database writes there, return only small JSON data.
- Import `createUploadthing` from the adapter matching your framework.
- Public files are readable by anyone with the link; use private ACL + signed URLs for sensitive documents.
