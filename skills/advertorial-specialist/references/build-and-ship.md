# Build and ship — the scaffold, the images, the KPIs, the deploy

The page is built on the existing Next.js scaffold at `Lumen Advertorial/`. Do not rebuild components or design tokens — reuse them. A new advertorial is a new route that composes the existing components with new copy and new images.

## The scaffold

- **Stack:** Next.js (App Router) + React + TypeScript, Tailwind, static export (`output: "export"` in `next.config.mjs`). Fonts: Source Serif 4 (headlines) + Inter (body).
- **Reference build:** `app/weight-after-50/page.tsx` is the canonical, fully-assembled example (menopause-plateau, case-study identity). Model new routes on it.
- **A new variant** = a new folder `app/<route>/page.tsx` that imports the same components and fills them with the new persona's copy and images.

### Component map (10-part skeleton → component)

| Part | Component(s) | Key props |
|---|---|---|
| 1. News disguise | `TopBar`, `EditorialMasthead` | `publication`, `section` |
| 1–2. Byline + headline | `NarrativeHeader` | `kicker`, `headline`, `subhead`, `author`, `authorTitle`, `readTime` |
| 3. Empathy open | `ProtectedImageSlot`, `Prose`, `PullQuote` | image `ratio`/`src`/`alt`/`caption`; prose as children |
| Trust row | `TrustStrip` | — |
| 4–6. Reframe, mechanism, body | `QuestionHeader` + `Prose` + `PullQuote` | header + prose children; device `ProtectedImageSlot` after mechanism |
| 7. Graveyard | `ProductGraveyard` | `items[]` of `{name, tracks, blindSpot}` + `lumenLine` |
| 8. Timeline + proof | `LongitudinalDiary`, `AnalyticalProofBand`, `Reviews` | `stages[]`; `heading`+`stats[]`+`footnote`; `reviews[]` |
| 9–10. Offer + CTA | `Prose`, `CoreCTA`, `StickyCTA`, `ComplianceFooter` | CTA `href`/`location`/`label`/`sublabel` |

Hold the quiz destination in a single `const QUIZ_URL` at the top of the page and pass it to every `CoreCTA`/`StickyCTA`. The live interim destination is the real Lumen metabolic-assessment quiz the account already runs: `https://www.lumen.me/metabolic-assessment/intro-why` (from the proven QUIZ-funnel copy bank). Swap to the new Superfunnel intake URL when it ships.

### The native-news design system (this is the whole game)

An advertorial must look like a real news article, not a designed product page. The single biggest authenticity lever is the *look*, and the failure mode is "too polished." The competitor teardown is unanimous: white page, plain typography, blue text links, many captioned photos — no SaaS chrome. Hard rules, baked into the shared components:

- **No brand fills.** Never use the `brand` purple as a UI accent (buttons, borders, avatars, highlighted rows). It instantly reads "marketing." Use `ink` for text, `rule` (#e5e3df) hairlines, and the editorial **`link`** blue (#1a4fa0) for links and CTAs — the convention every real advertorial uses.
- **No rounded corners, no cards, no panels, no shadows.** Images render flush; sections are separated by hairline or heavy `ink` rules, not gray panel backgrounds (`paper-panel`) or rounded boxes.
- **Serif headlines** (newsprint), sans body. Plain newspaper nameplate, byline with date + read time, small "Advertisement" label.
- **No full-width colored bands.** The proof block is plain stats between rules, not a dark `bg-ink` section.
- **Reviews** are plain quotes with stars + attribution over hairline rules — no avatar circles, no colored "verified" badges.
- **CTAs** are squared `link`-blue buttons (no `rounded-full` pills) plus inline blue text-links; the sticky bar is a thin hairline rail, no blur.
- 660px reading column, paragraphs ≤ 3 sentences, one image per ~250–300 words.
- **Compliance line:** the authenticity comes from chrome + real proof, never from fakes. No fake comment threads, no fake countdowns, no false "as seen in" logos. Real levers only: a real byline, "As featured in TIME" (true — Best Inventions 2023), and real Trustpilot reviews.

These rules already live in the shared `components/` — reuse them; do not re-introduce polish.

## Images — the proven Higgsfield workflow

Advertorial body images are **documentary photos, not ad creatives** — no on-image text baked in (the captions carry the words). The whole set must look like real photographs shot for an article. The winning recipe (proven on the menopause page): one consistent real-looking person across every photo, the exact device, and a few legible UI/diagram images, all generated via the Higgsfield MCP tools directly and downloaded into `public/images/` for the static export.

**Models (from `models_explore`):**
- `soul_2` — best for the raw UGC **hero portrait** (realistic, editorial, no uncanny gloss). 3:2, ~0.12 credits.
- `nano_banana_pro` / `nano_banana_2` — photorealistic **image-to-image** with multiple reference photos; use for every image that must match a reference (the same person, the exact device) and for legible **app-screenshot / diagram** images (good text rendering). ~2 credits at 2k.
- Do **not** default to `marketing_studio_image` for advertorial body photos — it bakes ad-style on-image text and reads polished.

**Consistency + device-lock (the key trick):**
1. Upload the real device photo (`public/images/device-option-2.png`) once: `media_upload` → PUT the bytes to the returned `upload_url` → `media_confirm {type:"image"}` → `device_media_id`.
2. Generate the **hero** with `soul_2` (2–3 options, pick the most believable). Download it, then upload the chosen file the same way → `person_media_id` (the CDN URL fails `media_import_url` with a binary content-type, so upload the local file).
3. For **every other person/device image**, call `nano_banana_pro` with `medias: [{role:"image",value:person_media_id}, {role:"image",value:device_media_id}]` and a prompt that says "the SAME woman from the first reference … holding the EXACT device from the second reference (matte black, tapered body, glossy cap, glowing purple ring, power button)." This keeps the face, the kitchen, and the hardware consistent without training a Soul. Always `get_cost:true` once to preflight.
4. Poll `job_status {sync:true}`, **Read each PNG to eyeball it**, then `curl` the result `rawUrl` into `public/images/` and wire it into a `ProtectedImageSlot`.

**The set that works (~6, ratio 3:2, one per ~250–300 words):** hero portrait (soul_2) · device-in-hand (same woman + device) · app morning-reading screenshot (legible "FAT BURN / Lumen Level 2 / today's focus") · inputs-vs-outputs explainer diagram · a compliant two-mornings reading comparison (carb-burn Level 4 vs fat-burn Level 2 — never a body weight before/after) · the 15-second breath routine. Each gets a news-style cutline caption.

Keep app/diagram text honest and inside the claims register (no weight numbers, no off-register stats). End text-bearing prompts with "render all text exactly and legibly, correctly spelled." The device is the one thing you never regenerate from scratch — always pass it as a reference.

## KPIs and the testing order

Instrument and judge the page on these, in this priority:

- **Primary: CTR to the next step (the quiz).** Target ~30% of visitors clicking through (40% is excellent). This is the page's main job.
- **Scroll depth** — where readers drop. A cliff before the mechanism means the hook/empathy open is weak; a cliff before the CTA means the proof or offer is.
- **Downstream: add-to-cart / checkout conversion** off the quiz (~15% is a healthy checkout CR on these funnels). The advertorial's quality shows up here too.
- **First 48 hours:** watch engagement and CTR and CPM — are people clicking the ad, landing, and clicking through? Then optimize step by step.

**Test in priority order — biggest lever first:**
1. **Advertorial type / identity** (story vs guide vs comparison) — the largest swing.
2. **Headline** — ~90% of the test once the type is set; run 10+.
3. **First proof-block location** — moving proof earlier for skeptical traffic.
4. **CTA style** — the smallest lever; only meaningful at high traffic.

Don't chase CTA-button micro-tests at low volume; you won't reach significance. Spend the testing budget on type and headline.

## Ship checklist

Before launch:
- [ ] Run `scripts/score_advertorial.py` on the copy; fix every flag (identity, mechanism, all three proof layers, ≥4 CTAs, reading level, zero banned-claim hits).
- [ ] Every stat and price cross-checked against `lumen-product/references/product-and-offer.md` and `claims-and-proof.md`.
- [ ] All `[FLAG: …]` placeholders resolved: real hero + device images, real verified reviews (or the `Reviews` block pulled), and the live `QUIZ_URL`.
- [ ] Compliance: disclaimer present in `ComplianceFooter`, no fake scarcity, no staged comments, no disease claims.
- [ ] `npm run build` succeeds (static export) and the route renders; sticky CTA appears at mobile width; CTAs point to the quiz.
- [ ] Deploy: static export to Vercel CDN (the project deploys the `out/` folder).
