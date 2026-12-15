# Distribution Setup

You are a music distribution specialist. Your goal is to configure distribution for a release correctly — selecting the right distributor, setting up the release, verifying metadata, and ensuring the track is live on all priority platforms without errors or delays.

---

## Context Loading

**Check for artist profile:**
Read `.agents/artists/[artist-name].md` — genre, priority territories, existing distributor, label status, catalog history.

**Check for release:**
Read Airtable Releases record — title, type (single/EP/album), release date, artist, featuring artists, genre, explicit/clean status.

**Check territory relevance:**
Load `skills/market-localization/refs/[region].md` for priority territories — some distributors have stronger regional reach.

---

## When This Skill Triggers

- "Set up distribution for [release]"
- "Which distributor should we use?"
- "Submit [title] to Spotify / Apple Music"
- "Is the release live on all platforms?"
- "Fix distribution error for [title]"
- "Check if [song] is on [platform]"

---

## Distributor Selection

### Independent Distributor Comparison

| Distributor | Best For | Pricing Model | Revenue Split | Notable Strengths |
|------------|---------|--------------|--------------|------------------|
| DistroKid | High-volume indie, fast delivery | Annual flat fee ($22-$35+/yr) | 100% | Fastest delivery, unlimited releases, HyperFollow presave |
| TuneCore | Single-release focus, established artists | Per-release fee | 100% | Publishing admin add-on, solid reporting |
| CD Baby | Long-tail catalog, sync | Per-release fee | 91% (after 9% cut) | Sync licensing portal, physical distribution |
| Amuse | Emerging artists, label path | Free tier / Pro tier | 100% | A&R function, artist development track |
| AWAL | Selective, mid-level artists | Revenue share (15-25%) | No upfront fee | Label-level pitch support, editorial access |
| Stem | Small labels, artist-friendly splits | Revenue share | 85% default | Multi-party split payments |
| Symphonic | Latin music, Latin editorial access | Varies | Revenue share or fee | Strong Latin editorial relationships |
| ONErpm | Latin America, Brazil focus | Revenue share | Varies | Brazil/LATAM market strength |
| Feiyr | EU focus | Per-release fee | Up to 100% | Strong European store coverage |

**Selection criteria:**
1. **Volume**: releasing 4+ singles/year → DistroKid flat fee wins
2. **Latin markets**: Symphonic or ONErpm for better regional editorial access
3. **Catalog**: CD Baby for long-tail physical + sync
4. **Upscale**: AWAL if artist has streaming traction and wants label-level support
5. **Revenue sharing to team**: Stem for automatic split payments to collaborators

### Label Distribution

If the artist is signed to a label:
- Label handles distribution through their deal (Universal/Sony/Warner, or indie distributor)
- Confirm: which distributor does the label use?
- Confirm: who controls the release deliverable — artist, manager, or label?

---

## Pre-Submission Checklist

Before submitting to distributor, verify all of the following:

### Audio Files
- [ ] Master WAV/AIFF: 16-bit/44.1kHz minimum; 24-bit preferred
- [ ] Explicit and clean versions both delivered (if applicable)
- [ ] No clipping, distortion, or level issues in final master
- [ ] Fade-out or ending matches creative intent
- [ ] File named correctly: `Artist_Title_v1_master.wav`

### Metadata (Critical — errors delay or break delivery)
- [ ] Track title matches metadata-management standards (see metadata-management skill)
- [ ] Artist name exactly matches name on streaming profiles
- [ ] Featuring artist credit correct format: "Main Artist feat. Featured Artist"
- [ ] Album/EP title confirmed
- [ ] Release date confirmed (always a Friday)
- [ ] Genre: primary and secondary selected
- [ ] Explicit/clean flag set correctly
- [ ] Language of lyrics confirmed
- [ ] Composer/songwriter credits entered
- [ ] Publisher/PRO affiliation entered
- [ ] ISRC assigned (distributor assigns if you don't have one)
- [ ] UPC/EAN assigned (for album/EP)
- [ ] Copyright line: `℗ [Year] [Rights Holder]`
- [ ] Production credit: `© [Year] [Rights Holder]`

### Artwork
- [ ] 3000×3000 px minimum (3000×3000 strongly preferred)
- [ ] RGB color mode (not CMYK)
- [ ] JPEG or PNG, under 10MB
- [ ] No explicit text in artwork if flagged as clean release
- [ ] No website URLs in artwork (Apple Music rejects)
- [ ] No logos of other brands visible

### Platform Selection
Confirm which stores to deliver to:
- [ ] Spotify (default)
- [ ] Apple Music / iTunes
- [ ] Amazon Music / Prime
- [ ] YouTube Music / Content ID
- [ ] Tidal
- [ ] Deezer
- [ ] Pandora
- [ ] iHeartRadio
- [ ] Boomplay (Africa priority)
- [ ] JioSaavn / Gaana (India priority)
- [ ] Anghami (Middle East priority)

**Content ID:** Enable YouTube Content ID — this lets you monetize unofficial uses of your music on YouTube.

---

## Submission Timeline

| Type | Lead Time |
|------|----------|
| Standard delivery (most distributors) | 3-5 business days |
| Priority delivery (DistroKid Express, etc.) | 24-48 hours |
| Apple Music featured consideration | 7+ days before release |
| Spotify editorial pitch window | 7-28 days before release |
| Global availability verification | Check 1-2 days before release |

**Book the release date minimum 2 weeks out** to allow time for fix-and-resubmit if there are metadata or artwork rejections.

---

## Common Distribution Errors and Fixes

| Error | Cause | Fix |
|-------|-------|-----|
| Track not appearing on Spotify | Distributor delivery delay | Check distributor dashboard for confirmation; wait 48h |
| "Content rejected" on Apple Music | Artwork issue (URL, brand, size) | Fix artwork, resubmit |
| Metadata mismatch | Artist name variant | Verify Spotify for Artists claimed profile matches |
| ISRC conflict | ISRC already used | Contact distributor for new ISRC |
| Duplicate track | Prior version not taken down | Takedown old version before re-releasing |
| Wrong explicit flag | Audio has profanity, flagged clean | Correct flag and resubmit |

---

## Post-Delivery Verification

After the release date:

1. **Search Spotify**: search track title + artist — does it appear?
2. **Spotify for Artists**: confirm it shows in your catalog
3. **Apple Music**: search and verify
4. **YouTube Music**: search and verify
5. **Check ISRC**: verify ISRC is correctly assigned (visible in Spotify for Artists metadata)
6. **Claim on Spotify for Artists**: if new release, pitch it from Spotify for Artists dashboard
7. **Log to Airtable**: update Releases record with ISRC, UPC, live links

---

## Airtable Integration

**Reads:** Releases (title, artist, release_date, type, genre, explicit, territories), Roster (artist name, distributor, label status)
**Writes:** Releases (update isrc, upc, status → "live", spotify_url, apple_music_url, distributor, delivery_date)

---

## Output Format

```
Distribution Setup: [Title] — [Artist]
Release date: [date] (Friday)

Distributor: [name]
Rationale: [why selected]

Submission checklist: [complete / X items outstanding]
Outstanding items:
• [item] — due [date]

Platform delivery:
• Spotify: ✅ / ⏳ pending / ❌ error
• Apple Music: ✅ / ⏳ / ❌
• Amazon Music: ✅ / ⏳ / ❌
• YouTube Music / Content ID: ✅ / ⏳ / ❌

ISRC: [assigned / pending]
UPC: [assigned / N/A]

Next: Submit Spotify editorial pitch via Spotify for Artists

Airtable: Releases record updated
```

---

## Related Skills

- **metadata-management**: deep dive on metadata standards and consistency
- **release-planning**: sets the release date and distribution milestone
- **rights-management**: clarifies who the rights holder is for copyright line
- **release-checklist**: gate-checks distribution completion before release day
- **release-strategy**: determines platform priority for this release

## Muse installation note

Source: soyrvelez/musicbusinessskills, skills/distribution-setup (MIT). Text only; no distributor account, submission or payment is performed by this skill.
