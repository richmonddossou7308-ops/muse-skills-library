---
name: seo-instagram
description: >
  Instagram content optimization. SEO-optimized captions, carousel planning,
  profile optimization, post auditing, and hashtag strategy. Use when user
  says "instagram", "IG", "caption", "carousel", "reels", "hashtag",
  "instagram profile", or "instagram audit".
argument-hint: "[caption|carousel|profile|audit|hashtags] <topic>"
---

# SEO Instagram — Instagram Content Optimization

> Source : `sangicook/claude-seo` — `skills/seo-instagram/SKILL.md`, récupérée en texte seul le 12 déc. 2026. Aucune viralité ni popularité n’est garantie ; méthodes organiques légitimes uniquement. Réserve : Vérifier les affirmations d’algorithme et limites actuelles avant usage ; aucune viralité garantie.


Create algorithm-optimized content for Instagram. Captions, carousel plans,
profile optimization, post auditing, and hashtag strategy.

## Quick Reference

| Command | What it does |
|---------|-------------|
| `/seo instagram caption <topic>` | SEO-optimized caption with hook/body/CTA |
| `/seo instagram carousel <topic>` | Carousel slide plan (text + image briefs) |
| `/seo instagram profile <brand>` | Profile and bio optimization |
| `/seo instagram audit <post>` | Score against IG algorithm signals |
| `/seo instagram hashtags <topic>` | Hashtag research and strategy |

## Reference Files

Load on-demand:
- `references/instagram-algorithm.md` — Distilled IG algorithm knowledge
- `seo/references/social-eeat.md` — Social E-E-A-T scoring criteria

## Brain Integration (Optional)

For enriched recommendations, query the knowledge brain:
1. Read notebook ID from `skills/seo-brain/references/config.md`
2. Query with Instagram-specific algorithm questions
3. If unavailable, fall back to `references/instagram-algorithm.md`

---

## Commands

### `caption <topic>`

Create an SEO-optimized Instagram caption.

**Caption structure:**

1. **Hook** (first line — visible before "...more"): Must compel the tap.
   - This is the only text visible in feed — make it count
   - Front-load the value proposition or curiosity gap
   - 125 characters max for the preview line

2. **Body** (expanded text): Deliver the value.
   - Tell a micro-story or share a specific insight
   - Use line breaks and spacing for readability
   - Include relevant keywords naturally (IG search uses caption text)
   - 1-3 paragraphs, each 2-3 sentences
   - Specific data and experience signals over generic advice

3. **CTA** (end): Drive the algorithm-valued action.
   - **DM-first strategy (primary):** "Comment [KEYWORD] for the guide" → triggers automated DM via ManyChat/Inro. Spikes comment velocity AND generates DM interactions (the #1 signal)
   - **Save/share (secondary):** "Save this for later" / "Send to someone who needs this"
   - Comment prompts: Ask specific questions, not generic ones
   - Avoid "link in bio" CTAs — DM automation outperforms by driving two top signals simultaneously

4. **Hashtags** (separate from caption or at end):
   - 3-5 targeted hashtags (not 30)
   - Mix of niche-specific and mid-volume
   - See `hashtags` command for research

**Algorithm optimization:**
- Sends per Reach (DM shares) > Retention/Watch Time > Saves > Likes per Reach > Comments (signal hierarchy)
- Early engagement velocity in the first 30-60 min is critical for Explore distribution — publish during peak audience activity
- Keyword-rich captions improve search discoverability
- Instagram uses multi-modal AI (DINOv2 + SAM) to understand image + caption together
- OCR reads on-screen text overlays natively — embed keywords in video/carousel text

**Output format:**
```
## Instagram Caption: [topic]

[The caption content]

---
**Hashtags:** [3-5 hashtags]
**Character Count:** [N]
**Algorithm Score:** [X/100]
**Key Signals:** [saves-optimized, search-keywords, etc.]
**Image Brief:** [what the accompanying image/visual should show]
```

### `carousel <topic>`

Create a carousel slide plan with text content and image briefs.

**Carousel structure (up to 20 slides):**

1. **Slide 1 — Cover**: Bold headline, curiosity-driven. This is your hook.
2. **Slides 2-N — Content**: One key point per slide. Rules:
   - Large, readable text (40-60 words max per slide)
   - Visual consistency (same style, colors, fonts)
   - Each slide should deliver standalone value
   - Data visualizations when possible
3. **Final Slide — CTA**: "Save this carousel" + follow CTA + topic summary

**Carousel optimization:**
- Carousels average 10% engagement rate and get 1.4x more reach than single images
- Up to 20 slides supported — can mix image + video slides (up to 60s each)
- First slide determines swipe rate — optimize ruthlessly
- If user scrolls past, algorithm re-surfaces showing the **2nd slide** (design slide 2 as a secondary hook)
- Adding trending audio to carousels indexes them in the Reels feed (discovery vector)
- Each swipe counts as engagement (longer carousels = more engagement signals)
- Include alt text descriptions for each slide (accessibility + SEO)

**Output per slide:**
```
### Slide [N]: [Title]
**Text:** [Exact text to display on slide]
**Visual:** [Image/design brief for this slide]
**Alt Text:** [Accessibility description]
```

**Also include:** Caption for the carousel post and hashtag recommendations.

### `profile <brand>`

Optimize an Instagram profile for discoverability.

**Profile elements:**
1. **Username**: Clean, searchable, keyword-containing if possible
2. **Display Name** (30 chars): Acts as the **primary H1 header** for internal search indexing — include primary keyword
3. **Bio** (150 chars): Value proposition + niche + proof/CTA
4. **Bio Link**: Strategic link-in-bio (Linktree, custom page)
5. **Profile Image**: High-contrast, recognizable at small size
6. **Highlights**: Organized by topic pillars (acts as content navigation)
7. **Category**: Select most specific business category available

**Bio formula:** `[Who you help] + [How you help] + [Proof/CTA]`

**IG-specific SEO:**
- Username and display name are both searchable
- Bio keywords influence Explore page recommendations
- Category selection affects algorithmic content distribution
- Highlights act as evergreen content pillars
- Custom alt text = 3x more search appearances than auto-generated

### `audit <post>`

Score an existing post against Instagram algorithm signals.

**Scoring criteria (100 points):**

| Signal | Weight | What to check |
|--------|--------|---------------|
| Visual quality | 20 | High-res, on-brand, scroll-stopping |
| Caption hook | 15 | First line compels "...more" tap |
| Caption depth | 15 | Keyword-rich, specific value delivered |
| Save-worthiness | 15 | Reference content people want to revisit |
| CTA effectiveness | 10 | Drives saves/shares (not just likes) |
| Hashtag strategy | 10 | 3-5 targeted, niche-relevant tags |
| Alt text | 5 | Descriptive, keyword-inclusive |
| E-E-A-T signals | 10 | Experience, expertise visible in content |

**Output:** Score breakdown, specific improvements, and rewritten caption if score < 70.

### `hashtags <topic>`

Research and recommend a hashtag strategy.

**Hashtag tiers:**
| Tier | Volume | Purpose | Count |
|------|--------|---------|-------|
| Niche | <50K posts | Highly targeted, low competition | 1-2 |
| Mid | 50K-500K | Balance of reach and relevance | 2-3 |
| Broad | 500K+ | Maximum reach, high competition | 0-1 |

**Strategy:**
- 3-5 total hashtags per post (not 30 — that era is over)
- Rotate hashtags across posts to avoid being flagged as spam
- Use topic-specific hashtags, not generic (#love, #instagood = useless)
- Instagram search uses vector embeddings — semantic relevance matters more than exact match

**Output:** Recommended hashtag sets (primary, rotation options) with estimated volume tiers.

---

## Content Format Guide

| Format | Best For | Algorithm Treatment |
|--------|----------|-------------------|
| Carousel | Educational, tutorials, lists | Highest organic reach |
| Reels | Entertainment, trends, BTS | Highest new audience reach |
| Single Image | Portfolio, announcements | Standard reach |
| Stories | Behind-the-scenes, polls, Q&A | Engagement, not discovery |
| Guides | Curated collections | Low reach, high save rate |

---

## Instagram Search SEO

Instagram now functions as a search engine with:
- **Keyword search**: Caption text, bio, alt text all indexed
- **Vector embeddings**: Semantic meaning, not just exact keywords
- **Multi-modal AI**: Image content + text analyzed together
- **Explore algorithm**: Uses engagement patterns + content signals

**Optimization:**
- Include target keywords naturally in captions
- Write descriptive alt text for every image
- Use specific terms over generic ones
- Consistent topic posting builds topical authority signals

---

## Visual SEO: DINOv2 & SAM

Meta uses advanced vision models to understand image content:
- **DINOv2** (self-supervised vision model): Understands deep semantic context, texture, and visual clustering without human tags
- **SAM** (Segment Anything Model): Isolates individual objects within frames for precise categorization
- **OCR**: Reads on-screen text overlays natively — embed keywords in video/carousel text

**Implications:**
- Cluttered or confusing images → algorithm miscategorization
- Product photography must feature clear, distinct visual elements
- Text-on-image is read and indexed — use it strategically for keyword placement
- Image + caption alignment strengthens topical signal

---

## "Your Algorithm" Feature & Micro-Niche Mandate

Users can see and edit what topics the algorithm assigned to their feed:
- If your content surfaces under a misaligned category, users can **permanently remove** that topic
- The AI categorizes your account niche based on semantic patterns of the last 9-12 posts
- Deviating from established content pillars risks confusing the classification model
- Operating within a micro-niche is a mathematical prerequisite for sustained algorithmic distribution

---

## Aggregator Penalty

Meta actively scans for unoriginal content:
- Digital watermarks (TikTok logos), duplicate hashes, and recycled frames are detected
- Accounts posting unoriginal/watermarked content face 60-80% reach collapse
- Cross-platform content must be scrubbed of native watermarks and adapted for IG specs
- Always create platform-native versions rather than direct cross-posts

---

## Trial Reels Pipeline

Test content with cold audiences before committing to your grid:
- Designate an upload as a **Trial Reel** → bypasses followers, serves only to cold traffic
- 24-hour algorithmic audition measuring watch time, velocity, and send rates
- If statistically significant performance → auto-publish to main grid with pre-calculated momentum
- Do NOT download and re-upload a Trial Reel (triggers duplicate content penalty)

---

## 5-3-1 Human Interaction Protocol

For every new post published, execute this engagement sequence:
- **5**: Engage with 5 niche peer posts (likes, meaningful interactions)
- **3**: Leave 3 multi-sentence comments on relevant creators' content
- **1**: Follow 1 new relevant creator in your niche

This protocol trains ML classifiers on your account's topical cluster and increases reciprocal engagement probability.

---

## Global AI Translation (Optional)

Meta's AI can auto-translate, dub, and lip-sync Reels into multiple languages:
- Voice-cloning maintains the creator's tone across languages
- Expands total addressable market without secondary production costs
- Requires human oversight for cultural nuance and accuracy
- Consider for brands targeting multilingual audiences
