# Chapter 20: Ranking Signals by Surface, and What Platforms Say About Them

## Core Idea
Platforms describe their recommendation systems in general terms: the categories of signal, never the weights. This chapter collects those statements, separates them from vendor correlations and practitioner inference, and turns them into checks you can run on your own numbers. It extends Ch 2 and Ch 7 (interest-based distribution and the three pillar metrics) to more surfaces and platform types. Every statement is a dated snapshot of public documentation or of a platform executive's remarks, often relayed through a secondary summary: re-check the current wording before relying on it, and treat any multiplier or point score quoted by a third party as unverified.

## 1. Interest-Based Feeds Predict Your Viewer's Response
- **Principle**: on short-video and other interest-based feeds, distribution depends on the predicted response of each viewer to a video, not on the follower graph. A small account can therefore reach people who do not follow it.
- **How it works**: the system draws from a large pool of approved videos, estimates for each one the probability that this viewer will watch, finish, like, share, comment, follow, visit the profile, mark "not interested" or skip, combines these into a score and orders the feed. Similar videos shown back to back are replaced with more varied ones, so each video needs its own reason to be watched.
- **Three families of signal**: the viewer's behaviour (videos watched, finished, liked, shared, skipped; accounts followed); the predicted interactions; the video's own signals (publication date, language, sound, length, hashtags). Account and device context also count, and so do other users' interactions with the video.
- **Moves**: treat each video as a standalone unit that can be shown first to a small audience and then to a wider one; plan with the video's attributes and target audience in mind; measure the same interactions on your own content (completion, shares, comments, new followers after a video).
- **Evidence**: platform-statement (public documentation, summarised). Weights are not published.
- **Trade-off**: good performance with a small first audience does not guarantee wider distribution.
- **Does not hold when**: the platform is follower-led (Ch 17); there the base and shares matter more.

## 2. The Same Platform Has Several Surfaces
- **Principle**: feed, stories, explore and short-video surfaces of one platform use different ranking signals, so one piece of content does not compete under the same rules everywhere.
- **How it works**: platform documentation describes feed ranking as weighing recent interactions, the popularity of the post and the relationship with its author; the short-video surface weighs user activity, audio and visuals, and predicted shares, full views and likes; the order of stories depends on the viewer's past viewing, past interactions, closeness to the author and predicted reaction (Ch 22). A recommendation feed also describes search separately: it gives no formula for search.
- **Moves**: plan each piece for its surface and judge it on that surface's own signals.
- **Evidence**: platform-statement, one platform's public documentation at a given date.
- **Trade-off**: surface-specific versions cost production time (Ch 21).
- **Does not hold when**: a small team can only maintain one surface; then pick the surface that matches the goal.

## 3. What the Named Signals Tell You to Measure
- **Principle**: a platform executive has named watch time, likes and shares (sends) as the main signals for one photo-and-video service. Exact weights are not public. The statement reached this skill through a secondary summary.
- **Reading the numbers**: for each piece, read the average watch time, likes divided by reach and shares divided by reach over the last thirty days. High views with low watch time means the hook works but the content is weak. High watch time with few shares means people enjoy it but do not pass it on, so the work is to give them a reason to share. Content that people want to send to a specific person ("this is for you if...") uses private sharing, a strong endorsement signal; and the first seconds should hold attention because watch time is a main signal.
- **Monthly habit**: note the five posts with the most shares; shares carry content beyond the existing audience and show what brings in people outside the core followers. In the same review record the average time of first response to messages and comments.
- **Evidence**: platform-statement, relayed.
- Sources disagree: Ch 7 treats likes as a devalued driver, while the executive statement here lists likes among the main signals. Use likes as a minor signal, read saves, watch time and shares first, and check on your own insights.

## 4. Traits Platforms Say They Reduce, and Originality
- **Principle**: platform documentation lists traits that reduce distribution: low resolution, watermarks from other apps, no sound, borders, heavy text and content already published elsewhere. Platforms are reported to favour original creators over reposts or aggregators, and accounts that mostly republish others' content are recommended less to non-followers.
- **Moves**: export a clean, native, high-resolution version for each surface; credit others through the platform's native repost or collaboration features; replicate the structure of a video that worked, not the video itself (Ch 21).
- **Evidence**: platform-statement (reported position, dated).
- **Risk**: re-uploading a watermarked or low-resolution clip from another app, or copying another creator's video directly, can reduce reach and raises rights issues. Safe alternative: original content with the structure rebuilt.
- **Does not hold when**: a feature expressly designed for sharing others' content is used with attribution.

## 5. Engagement Bait, Pods and Substance
- **Principle**: platforms state that they reduce engagement bait ("comment if you agree", "comment to receive the guide" when no guide is sent). A professional network says its feed favours posts with concrete insight and actionable ideas, and reduces engagement pods, automated comments, repetitive or low-quality content, posts built to get clicks and videos that do not match their text.
- **How it works**: platforms reward content that teaches something useful; links should not replace the substance of a post. Replies to comments are reported to raise interaction.
- **Moves**: write the first line as the promise of the content, not as a request to comment; earn comments with useful insight; lead with the most useful idea and use links to support the content rather than as the whole message; use one honest call to action that gives something real in return; build professional credibility with a real case and a concrete number rather than shortcuts.
- **Evidence**: platform-statement; the size of penalties is not disclosed.
- **Risk**: pods, automated comment replies and engagement bait can reduce reach or exclude a video from recommendation. Safe alternative: a substantive post with a specific example and a real question to which you will respond.
- **Does not hold when**: a prompt is a genuine question that you answer.

## 6. Search, Keywords and Hashtags
- **Principle**: hashtags are not a reliable reach lever. Search is better served by keywords placed in captions, the profile name and the bio. Platforms also state that sound use, video length and hashtags are among the signals they consider.
- **Moves**: use a small set of relevant hashtags rather than many; put the terms people actually search for in the caption, the bio and the profile name. A popular sound can help discovery but saturates quickly (an inference, not a platform statement), so vary the audio and the structure instead of repeating one sound.
- **Lifespan**: search-driven content stays findable longer than feed content, because search ranks videos by how well they match the query and the engagement for that query. Expect older search-friendly videos to earn views again over time; feeds reward novelty, and short-form feeds are the exception that favours newness. The two need different planning.
- **Evidence**: platform-statement (secondhand summaries; re-check).
- **Trade-off**: keyword captions read less like personality.
- **Does not hold when**: the platform has no search surface for your content type.

## 7. Format Roles and Weak Correlations
- **Principle**: short video tends to bring reach to people outside your followers; carousels and documents tend to bring saves and engagement and persuade people who already know you. Vendor studies rank formats in a similar order (multi-slide documents and carousels first, then video and images, then plain text) but compare different things and give different ratios.
- **How it works**: one vendor study reports that carousels produced higher engagement per reached person than short videos in its sample; regular posting is associated with higher engagement. Both are correlations in observational data and do not establish cause. A survey of short-form creators (primary-source, US adults, 2025 snapshot) found that the most popular accounts tended to use longer videos, more speech and a link to go elsewhere. These are correlations, not a recipe.
- **Moves**: test formats one at a time on your own account and keep the schedule regular enough to compare; treat the survey traits as hypotheses for your own audience, since a large account that talks and links may have succeeded for other reasons.
- Sources disagree: one vendor line advises placing an outbound link in a comment because posts with outbound links tend to reach fewer people, while the survey found popular accounts using a link to go elsewhere. Test on your own account.
- **Trade-off**: one-at-a-time testing is slow.
- **Does not hold when**: the audience is small; differences below noise level are not findings.

## 8. Metrics on Visual Discovery Platforms
- **Principle**: visual discovery platforms work like image search engines, so the metrics that matter are saves and outbound clicks: that is where a pin becomes traffic.
- **Moves**: track impressions, saves, total interactions, the engagement and save rates (interactions or saves divided by impressions), outbound clicks and total audience. Video metrics may appear only when filtering for video content. Metric names and locations in the panel change; check before reporting.
- **Evidence**: platform-statement. **Does not hold when**: the account does not publish on such a platform.

## 9. Publishing Through a Platform Interface (Orientation)
- **Principle**: publishing through a platform's programming interface is typically a two-step process: create a media container from a publicly reachable file, check its status at a controlled interval until finished, then publish. Carousels need one container per item plus a parent container. Discovery by hashtag through an interface is rate limited per account over a rolling window, so the query list must be short and deliberate.
- **Moves**: check the account's current publishing limit before scheduling a batch; derive the list from your keywords, lowercase, without duplicates or overly generic tags. Whether the number of hashtags affects reach is not verified.
- Sources disagree: one platform's documentation gives different daily limits in different sections. Check the current limit rather than a quoted figure; numbers are deliberately omitted here because they change.
- **Evidence**: platform-statement.

## 10. More Platform Statements and How to Use Them
- **Skip is a signal too**: short-video documentation says the viewer's observed interest (watched, finished, shared, skipped) is a main input, with the video's attributes (timing, language, sound, duration, hashtags) and account and device settings. Skipping is a negative signal just as finishing is a positive one. Content judged unsuitable for a broad audience is not recommended, so choose tone and topics with that limit in mind. The documents do not disclose weights and do not describe a staged test-audience mechanism: do not assume one. Sources disagree: section 1 (Moves) says a video can be shown first to a small audience and then a wider one, while the platform document read here does not describe a staged test; treat the staged idea as an unconfirmed inference. Design each video to be watched to the end, not only published. A small account can reach people when the video matches their interests; interactions are the main personalisation input.
- **Signals to design for**: for short video, whether viewers are likely to rewatch, share, like or open the audio page; for feed posts, watch time, comments, likes, shares and profile visits. Use them as the actions to design for, then check them in your own statistics. Exact weights are not published and change.
- **Long videos and seconds**: a platform executive has said that long videos are not penalised and that both the share watched and the absolute seconds watched count: ten seconds watched in a one-minute video count as ten seconds in a ten-minute video, so do not shorten a video only to raise its percentage (reported statement; no weights published; the position may change). Likes weigh more for accounts people already follow, sends more for reaching new people (Section 3, same executive).
- **One metric per platform**: choose the success metric per platform because each distributes differently: on a sharing-led platform measure sends; on a video archive measure retention over time. The link between platform and metric is a deduction from statements, not a stated rule; verify on your own data.
- **Treat "algorithm update" news with caution**: platforms publish signal categories, not weights; prefer platform statements to blog posts, and expect sources to disagree on details such as the top signal. Secondary sources with inconsistent dates were not confirmed here.
- **Hashtag limits and search**: platform statements suggest hashtags help search discovery but not overall reach. Prefer a few specific tags to generic broad ones, put key words in captions and the profile, and check the per-post hashtag limit in the app settings before publishing (reported by a 2026 industry article citing platform statements; re-check).
- **Visual search platforms**: discoverability depends on whether titles and descriptions use the words people actually search for and on how boards are organised by theme, so they can be found and updated. Features change; check the current behaviour.
- **Evidence**: platform-statement (dated, partly relayed).
- **Trade-off**: designing for several signal families at once dilutes each piece; pick one primary action per piece (Ch 26).
- **Does not hold when**: the platform publishes nothing on its recommendations; then use only your own measures.

## 11. Marketplace Feeds: Saved Preferences as the Investment
- **Principle**: a marketplace platform describes its feed as ranked by the user's interactions (views, favourites, clicks), browsing and purchase history, and the accounts the user follows. Saved preferences such as favourites and size filters are therefore the investment that makes the next visit more relevant.
- **Moves**: check that the feed reorders as you interact; treat favourites and saved filters as the setup that improves each return visit; newly listed items can carry extra weight, which gives a fresh signal to the variable reward (Ch 10). For a seller, list or refresh items with the shoppers' saved filters in mind (sizes, categories); verify any assumption against the platform's own help text.
- **Evidence**: platform-statement (the platform's own description of its ranking; it changes over time). The link to a habit loop is an interpretation: no independent study of habit formation in such marketplaces was found.
- **Trade-off**: a feed tuned to past behaviour narrows what the shopper sees; fresh listings are the counterweight.
- **Does not hold when**: the platform is not a marketplace, or its help text no longer describes these signals.

## Common Mistakes
- Treating a named signal as a formula, or quoting a point score as a rule.
- Re-uploading watermarked files and wondering why a feed ignores them.
- Using comment prompts that promise something not delivered.
- Judging every surface by one metric.
- Believing a correlation from a vendor sample describes your account.

## Connects To
- Ch 2 (algorithm shift), Ch 7 (three pillar metrics, diagnostic matrix, ranking priorities), Ch 10 (the Loop), Ch 17 (interest versus social graph), Ch 19 (plan and measures), Ch 21 (formats), Ch 22 (stories ordering).
- `paid-media-management` for how paid delivery differs; `youtube-channel-growth` for video-first platform specifics.
