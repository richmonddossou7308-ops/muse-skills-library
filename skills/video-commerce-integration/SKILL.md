---
name: video-commerce-integration
description: Enable shoppable video and live shopping on a store — interactive product hotspots, one-click checkout from video, platform choice (Tolstoy, Videowise, Firework, YouTube Shopping, TikTok Shop), custom hotspot player pattern and measurement. Use to add shoppable video to product pages or plan on-site live shopping. Not for producing the shoppable creative itself (use ugc-tiktok-shop-content) or running the live show (use live-engagement).
---

# Video Commerce Integration

## When to use / when NOT to use
Use when existing video should sell directly: hotspots on product pages,
live shopping events for launches or flash sales, UGC made shoppable, or
measuring video contribution to conversion. Not for creative production.
Local rules: most platforms below are paid subscriptions — never subscribe,
install a paid app or spend without the user's explicit agreement and budget;
free routes are YouTube Shopping and TikTok Shop (commission-based).

## Platform choice
| Platform | Best for | Price signal |
|---|---|---|
| Tolstoy | shoppable stories/feeds, Shopify-native | free tier, then paid |
| Videowise | high-performance shoppable video, LCP focus | paid |
| Firework | enterprise live shopping + short video | custom pricing |
| YouTube Shopping | link videos to product catalog | free |
| TikTok Shop | native LIVE shopping + product tags | free, commission |
Recommendation logic: Shopify plus shoppable embeds points to Tolstoy-style
apps; existing YouTube review content points to YouTube Shopping; enterprise
on-site live points to Firework-class tools. Verify current pricing live.

## Setup patterns
Shopify app route: install app, upload or import videos, tag products at the
timestamp where each appears, add floating shoppable bubble and/or video
carousel widget, place via theme editor, track play rate, add-to-cart rate
and attributed revenue.
YouTube Shopping route: connect Merchant Center and channel, enable product
tagging, tag products per video; tagged products appear as a shelf below the
video and clickable overlays during playback.
WooCommerce/BigCommerce: video carousel plugins, Google listings plugin for
YouTube Shopping, TikTok plugin for native LIVE, or a JS embed snippet via
theme/script manager for full shoppable players.
Custom/headless: hotspot model with productId, timestamp, displayDuration
and position as percentages from top-left (percentages scale on mobile,
pixels drift). Player watches playback time, shows the active hotspot card
(name, price, add-to-cart) compactly, pre-loads all hotspot product data on
video load to avoid API latency mid-playback. For live, push the currently
featured product to all viewers over WebSockets with an HLS stream; use
low-latency settings so the reveal matches the host's words.

## Live shopping, platform-native
TikTok LIVE: products must be Active in Seller Center (review 24-48 h, so
activate the day before), pin and unpin products in real time, viewers buy
from the pinned card without leaving the app. Instagram Live Shopping:
connect the Meta catalog, add products to the live, tag during the stream.
On-site live: schedule the event, import the catalog, host controls the
product spotlight from a producer dashboard.

## Measurement
Video play rate, hotspot click-through rate, add-to-cart from video, revenue
attributed to video (UTM), LIVE orders from seller analytics. Judge shoppable
creative by tap and purchase, not views.

## Best practices and pitfalls
Trigger hotspots 1-2 s after the product appears; earlier feels random, later
feels responsive. Keep cards compact, under ~20% of frame (about 200x120 px
minimum viable). HLS adaptive streaming for all delivery; H.264/AAC for iOS
Safari compatibility. Run live events at consistent times to build a
returning audience; keep on-site live events focused with a planned demo
order. Pitfalls: pixel-positioned hotspots drifting on mobile, stream delay
desyncing reveals, products not Active before a live, page-speed damage from
non-lazy video widgets.
Source: tomtoto757/ecomm-ai-skills-hub curated skill, text recovery Dec 2026.
