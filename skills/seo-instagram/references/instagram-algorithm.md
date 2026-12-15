# Instagram Algorithm — Distilled Knowledge

Fallback reference when NotebookLM brain is unavailable. Sourced from
"Decoding Meta's Social SEO" notebook research.

---

## Engagement Signal Hierarchy

| Signal | Value | Why |
|--------|-------|-----|
| Sends per Reach (DM Shares) | #1 Signal | The top signal across the entire Meta ecosystem — content worth sharing privately |
| Retention / Watch Time | Critical | 60%+ hold rate past 3-sec threshold drives Reels distribution |
| Saves | Very High | Strong quality signal — user wants to revisit |
| Likes per Reach | High | Engagement rate relative to impressions |
| Comments | High | Especially substantive comments (not emoji-only) |
| Carousel Swipes | High | Each swipe = active engagement signal |
| Profile Visits | Medium | Content drove curiosity about the creator |
| Follows from Post | High | Strongest creator-quality signal |

---

## Content Ranking Factors

### Feed Algorithm
1. **Interest prediction**: How likely this user will engage based on history
2. **Relationship**: How close the viewer is to the creator (DMs, comments)
3. **Timeliness**: Newer content preferred (but quality can override)
4. **Creator consistency**: Regular posting cadence builds algorithmic trust
5. **Content type affinity**: User's history with carousels/reels/images

### Explore Algorithm
1. **Content quality signals**: Saves, shares, engagement rate
2. **Topical relevance**: Content matches user's interest graph
3. **Creator authority**: Consistent posting in a niche
4. **Visual quality**: Multi-modal AI evaluates image quality
5. **Originality**: Unique content over reshared/reposted

### Reels Algorithm
1. **Watch time / completion rate**: Most important Reels signal
2. **Replay rate**: Users watching again = very strong signal
3. **Share rate**: DM shares drive Reels distribution
4. **Audio usage**: Trending audio gets distribution boost
5. **Originality**: Watermarked or reposted content suppressed

---

## Multi-Modal AI Content Understanding

Instagram uses multi-modal AI (DINOv2 + SAM + OCR) to understand content:
- Image + caption analyzed as a unit — thematic alignment strengthens topical signal
- Alt text provides explicit signal about image content
- Semantic search via vector embeddings for discovery

---

## Hashtag Strategy (2025-2026)

**What changed:**
- Instagram de-emphasized hashtag discovery in 2023
- Keyword search now primary discovery mechanism
- Hashtag spam (20-30 tags) can hurt distribution
- 3-5 targeted hashtags is the new best practice

**How hashtags work now:**
- Categorization signal (helps algorithm understand content)
- Minor discovery through hashtag feeds (less important)
- Niche hashtags more effective than broad ones
- Consistent hashtag use per topic builds category authority

---

## Content Formats and Algorithm Treatment

### Carousels
- 1.4x average reach vs single images, averaging 10% engagement rate
- Up to 20 slides supported — can mix image + video slides (up to 60s each)
- Each swipe = engagement signal
- Ideal for educational and save-worthy content
- If user scrolls past, algorithm re-surfaces showing the 2nd slide (design as secondary hook)
- Adding trending audio indexes carousels in the Reels feed
- First slide is critical — determines swipe rate

### Reels
- Highest reach for new audiences
- Watch time / retention is the dominant signal — 60%+ hold rate past 3-sec threshold critical
- 30-90 seconds optimal for engagement
- Trending audio provides distribution boost
- Original content only — watermarked/recycled content faces 60-80% reach collapse
- Trial Reels: test with cold traffic before publishing to main grid

### Stories
- Not a discovery mechanism (followers only)
- Engagement signals (polls, questions, sliders) build relationship score
- Consistent Stories posting maintains follower relationship
- Drive traffic to main posts via Stories mentions

### Guides
- Low distribution but high save rate
- Good for evergreen curated content
- Links to existing posts (content recycling)

---

## Profile SEO

| Element | Searchable | Character Limit |
|---------|-----------|-----------------|
| Username | Yes | 30 |
| Display Name | Yes | 30 |
| Bio | Partial (keywords indexed) | 150 |
| Category | Yes (algorithmic) | Preset options |
| Alt Text | Yes (per post) | 100 |
| Captions | Yes | 2,200 |

**Strategy:**
- Username: Clean, memorable, keyword-containing
- Display Name: Acts as primary H1 header for internal search — include primary keyword
- Bio: Front-load value proposition with keywords
- Category: Most specific option available
- Custom alt text = 3x more search appearances than auto-generated
- Consistent niche posting builds topical authority

---

## Shadowban Indicators

Signs of content suppression:
- Sudden engagement drop (>50% from baseline)
- Hashtag pages don't show your content
- Explore reach drops to near zero
- New followers slow significantly

**Common causes:**
- Using banned or broken hashtags
- Engagement pod participation
- Aggressive automation (likes, follows, comments)
- Repeated community guideline violations
- Posting frequency spikes (normal → 10x suddenly)

**Recovery:**
- Reduce posting for 48-72 hours
- Remove potentially problematic hashtags
- Post high-quality, engagement-generating content
- Return to normal, consistent cadence

---

## Visual SEO: DINOv2 & SAM

Meta's vision AI stack for content understanding:
- **DINOv2**: Self-supervised model understanding semantic context, texture, clustering
- **SAM**: Segment Anything Model isolating objects for precise categorization
- **OCR**: Reads on-screen text natively — embed keywords in video/carousel text
- Cluttered images → miscategorization. Clear, distinct visual elements required.

---

## Engagement Velocity & Posting Time

Early engagement in the first 30-60 minutes is a massive trigger for Explore distribution:
- Publish during peak audience activity windows
- Meta's temporal databases heavily weigh recency and network clicks
- Combine with 5-3-1 Protocol for maximum initial velocity

## 5-3-1 Human Interaction Protocol

Per-post engagement routine:
- **5** niche peer post engagements
- **3** multi-sentence comments on relevant creators
- **1** new relevant creator follow
- Trains ML classifiers on topical cluster, increases reciprocal engagement

---

## "Your Algorithm" & Micro-Niche

- Users can see/edit algorithm-assigned topics for their feed
- AI categorizes account niche from semantic patterns of last 9-12 posts
- Deviating from established pillars confuses the classification model
- Micro-niche operation is a mathematical prerequisite for sustained distribution

---

## Aggregator Penalty

- Meta scans for digital watermarks, duplicate hashes, recycled frames
- Unoriginal/watermarked content: 60-80% reach collapse
- Cross-platform content must be scrubbed and adapted for IG specs

---

## Trial Reels

- Designate upload as Trial Reel → serves only cold traffic (bypasses followers)
- 24-hour audition: watch time, velocity, send rates measured
- Strong performance → auto-publish to grid with pre-calculated momentum
- Never download and re-upload (triggers duplicate penalty)
