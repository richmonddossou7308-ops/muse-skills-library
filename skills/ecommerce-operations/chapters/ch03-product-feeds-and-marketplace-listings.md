# Chapter 3: Product Feeds and Marketplace Listings

## Purpose
Ad platforms and marketplaces read your catalogue as data, not as a page. This chapter covers feed construction and diagnosis, feed management, merchant-account prerequisites and marketplace listing craft. Campaign tuning belongs to `paid-media-management`. Attribute lists, character limits and accepted values come from dated platform specifications and change: re-check the current specification before building.

## 3.1 What a feed is and the first gate
- **Principle**: A product feed is a structured file with one row per item. Ad platforms read it in place of the shop page, so its data decides which searches, images and prices a product appears with. A product not approved in the feed cannot be shown by any automated campaign: approval is the first gate. In product-listing formats the feed is the ad: targeting is product-based and creative comes from feed attributes, title included.
- **How it works**: Required attributes typically include identifier, title, description, product link, image link, availability, price with currency and brand, plus barcode or manufacturer code when one exists.
- **Moves**: Give each product a stable unique identifier (ideally the SKU); changing it loses the product's history on the platform. Keep price and availability identical on the product page and in the cart. Count approved products in the diagnostics before touching any campaign. Spend effort on titles and images rather than campaign settings.
- **Evidence**: platform-statement.
- **Trade-off**: Strict data discipline against flexibility of ad hoc edits.
- **Does not hold when**: The platform's rules differ for your category.
- **Risk**: A feed price or availability differing from the page. Safe alternative: generate the feed from the same data source the page uses.

## 3.2 Identifiers and titles
- **Principle**: Automated product recognition depends on exact identifiers, so barcode and brand must be correct. The title is the most-read attribute and key words belong at the front because usually only the first part is visible.
- **Moves**: Put product name, brand and specific attributes first; distinguish variants by size, colour or flavour; avoid all-caps, symbols and promotional text such as prices or sale dates. The pattern "brand, type, attributes, model" is common practice, not an official formula. Titles describe the product rather than promote it. Check barcode and brand against source data.
- **Risk**: Wrong identifiers cause disapproval. Send an identifier only when correct; if none exists, say so explicitly instead of placeholders such as "N/A" or "Generic" as the brand.
- **Evidence**: platform-statement; general.
- **Does not hold when**: Handmade or unbranded items with no identifiers; follow the platform's rule for that case.

## 3.3 Segment with custom labels
- **Principle**: Custom labels segment products by attributes shoppers never see (season, sell-through speed, price band, margin) so bids and budgets can differ by segment.
- **Moves**: Assign labels directly or through feed rules based on data already in the feed, then use them as the basis for product groups. Limits on label counts and values are dated.
- **Evidence**: platform-statement.

## 3.4 Diagnose a rejection from the file
- **Principle**: Open the feed, take one rejected product and compare its fields with the rule it breaks.
- **Moves**: Check likely causes in turn (price without currency, disallowed availability value, mismatch with the page), then fix the source data, not the output file.
- **Evidence**: general.
- **Does not hold when**: The rejection is a policy decision about the product itself rather than a data fault.

## 3.5 Master feed and feed managers
- **Principle**: Keep one complete master feed and derive each channel's version with transformation rules instead of hand-made files per channel. A feed manager is software between shop and channels that cleans the catalogue with rules and republishes it in each destination's format.
- **Moves**: Store the richest data in one source; define per-channel rules for titles, categories and mapping; a new channel becomes a new rule set. Consider a manager for several channels, messy data or several languages and markets; with one channel and a small clean catalogue a direct export is usually enough. Choose on your own channels and data: list channels now and in six months, check a connector exists, test on a sample of real products with one hard rule (titles from brand, model, key attribute) and compare setup effort with subscription cost. Vendor performance figures are unverified.
- **Evidence**: general.
- **Trade-off**: Rules save work only when master data is clean.
- **Does not hold when**: One channel, small catalogue.

## 3.6 Merchant account prerequisites and monitoring
- **Principle**: Before products can be published, the website must be verified (proving control of the site) and claimed (linking it to one account). A domain can be claimed by only one account unless a multi-client set-up is used.
- **Moves**: Choose one verification method and keep a fallback ready, because some methods fail on some shop platforms. Check disapprovals on a fixed schedule even when sales look stable (daily for accounts with many items): best sellers can be disapproved while staying above a sales-drop alert threshold. A simple script reporting a rise in not-eligible products can flag problems early.
- **Evidence**: platform-statement; practitioner (monitoring).
- **Risk**: Relying only on sales-drop alerts. Safe alternative: scheduled diagnostics review.

## 3.7 Stores that also sell in person
- **Principle**: Online availability must match real store stock, which changes faster than online stock.
- **Moves**: Provide in-store availability (store code, product identifier, quantity, price, availability) matched to the store listing and main identifier; connect the stock system to the feed and update frequently.
- **Risk**: Showing sold-out items as available disappoints customers and later triggers disapprovals. Safe alternative: frequent automatic sync.
- **Evidence**: general.

## 3.8 Marketplace listing craft
- **Principle**: On a marketplace the listing is both storefront and salesperson, with two readers: the search system and the shopper. Write for the shopper first. Words go in layers by what shoppers see and what only the search system reads.
- **Moves**: Write in the order the shopper reads: title, then bullet points (second thing read and also indexed, bridging persuasion and search), then description (use, context, differences, technical detail). Before writing, one-page brief per product: typical customer, problems solved, difference from competitors, assigned keywords. Check text against content rules before upload: promotional phrases, prices, seller names and URLs are generally not allowed. Keep one source of truth for listing content and check every field before bulk publishing.
- **Evidence**: general; practitioner.
- **Trade-off**: Keyword coverage against readability.
- **Does not hold when**: The category's rules are different or the listing is a shared page that others can alter.

## 3.9 Audit readiness before promotion
- **Principle**: A complete listing with no stock still loses; audit each product's readiness before investing in promotion.
- **Moves**: Table with one row per product, one column per checklist item, each marked present, incomplete or missing. Before paying for clicks, compare your page with the top five to ten results for the main query (price, review count and rating, images, title, bullets, extra content, availability) and decide whether to fix the page before raising bids. The comparison is a diagnostic; it does not show which single element causes the gap.
- **Evidence**: general.

## 3.10 A listing is never finished
- **Principle**: Competitors, searches, category rules and the content itself change; other sellers can alter a shared page.
- **Moves**: Test one change at a time on a fixed routine, with dates recorded. Review when visits fall without price changes, the winning offer is lost, or reviews mention details missing from the listing.
- **Evidence**: practitioner.

## 3.11 Demand evidence from marketplaces
- **Principle**: Searches on a sales marketplace express purchase intent, so marketplace search volume is closer to buying demand than general search volume. Third-party sales estimates of individual products compare orders of magnitude, not exact figures.
- **Moves**: Check marketplace search terms beside general search data. Compare estimates of several products against each other, verify big differences with a second source (price-history tool) and write the margin of uncertainty beside each number.
- **Risk**: Using one estimate as a forecast or pricing decision. Safe alternative: decide on ranges and confirm with real sales data.
- **Evidence**: general; practitioner.
- **Does not hold when**: Research-stage audiences who do not search on marketplaces.

## 3.12 Image provenance
- **Principle**: Ad platforms may require AI-generated product images to carry a machine-readable marker in their metadata, so the export pipeline must keep metadata intact.
- **Evidence**: platform-statement; verify the current policy.

## 3.13 Listing text in detail
- **Principle**: Write words in layers: the title and main image earn the click, bullets and secondary images persuade, hidden fields capture synonyms and variants, and image alternative text can carry one or two keywords. Always write for the shopper before the algorithm.
- **How it works**: A marketplace seller guide says listing quality can affect ranking but publishes no formula; good content is a necessary base, not a sufficient condition.
- **Moves**: Title: main keywords first (mobile views shorten it), no promotional phrases, prices or special characters, and differentiate (unique features, included accessories, colours) rather than only repeating the category name. Bullets: three to five, each opening with a short label and leading with the most important benefit, no emojis or symbols, each combining a feature and its benefit in one short sentence, ordered as main reason to buy, use, material or quality, compatibility and size, then care or warranty. Description: start from a usage situation, add two or three advantages with evidence, then technical details, care and warranty; plain text, no vague promises, not a repeat of the bullets; fill it in even where rich content hides it. Turn recurring customer questions into new bullets.
- **Evidence**: platform-statement; practitioner (sources disagree on title and bullet length limits, from about 120 to 255 characters or up to 1,000 bytes depending on source and category: check the seller tool).
- **Trade-off**: Keyword coverage against readability.
- **Does not hold when**: The category's rules differ.

## 3.14 Operating a listing over time
- **Principle**: Treat listing changes as experiments and listing content as a controlled asset.
- **Moves**: Check stock and winning-offer status weekly, position and content monthly, keywords and images quarterly. Change one thing at a time, note the date, and use a built-in experiment tool if the platform offers one, letting the test run until the result is meaningful (seller guides cite several weeks). Keep a dated local copy of every approved text, because a non-compliant title can be changed by the platform and other sellers can alter a shared page; if you own a brand, use the platform's brand-protection registration and report unauthorised edits through its procedure. Signals for review: falling visits without price changes, loss of the winning offer, reviews that mention details missing from the listing, repeated customer questions. Stock gaps can cause a ranking drop that lasts after stock returns (one seller's observation, not measured).
- **Prioritising**: Give each readiness item a weight you choose, summing to 100, and score each listing in a spreadsheet; this is a team's prioritisation method, not a platform metric. Complete content, enough reviews, available stock, a competitive price and the main image are common checklist items; price and shipping are not on every platform's list yet still affect sales. Stock-outs can also make a product ineligible for sponsored placements.
- **Bulk upload**: One spreadsheet or product data system with one column per field, lengths checked before upload, two or three products trialled before the whole catalogue, and every published page checked afterwards, since the platform may assign attributes automatically and sometimes wrongly. Templates and required fields are platform-specific: check the inventory documentation.
- **Evidence**: practitioner (agency guidance and forum testimonies, not an official rule); general.
- **Does not hold when**: You are one of many sellers on a shared page and cannot edit the content.

## 3.15 Building a keyword list for a listing
- **Principle**: Marketplace search works on individual words more than on exact phrases, so covering the important words matters more than repeating every combination. A keyword must also describe what the product really is: a popular term that does not fit brings clicks that do not convert, and weak conversion is reported to weaken the position for that search.
- **How it works**: Build the list from several independent sources and keep the terms that appear in at least two: the search box suggestions, the recurring phrases in the top competitors' listings, and any performance reports you can access. Third-party volume figures are estimates, and tools that extract a competitor's keywords give inspiration, not data.
- **Moves**: Choose one primary keyword and three to five secondary keywords per product and give each a place (title, bullets, description, hidden field). Mix generic terms with longer, more specific phrases; group synonyms, plurals and usage variants; search in the market language and check the English category terms users often type. Before adding a term ask whether it describes the product and whether a shopper typing it could buy it: a well-fitting long-tail term is often better than a popular but vague one. Check each term with the platform's own tools where available.
- **Evidence**: practitioner (seller guides, agency advice and seller discussions; the link between conversion and position is their observation, not a published rule); general (multi-source method).
- **Risk**: Keyword stuffing hurts readability and can be penalised, and long walls of words are cut on mobile. Safe alternative: write each keyword where it fits naturally and use each word once.
- **Trade-off**: Coverage of words against a text that still reads like a human wrote it.
- **Does not hold when**: The listing sits on a shared page you cannot edit, or the category has its own mandatory title format.

## 3.16 Placing keywords, and indexing versus ranking
- **Principle**: Being indexed for a search and ranking well for it are different things. Keywords get a product into the results; its position depends mostly on how well the product sells on that search compared with competitors on price, main image and reviews.
- **How it works**: Place each keyword where it does the most work: main words in the title, related words in the bullet points, secondary words in the description, and synonyms or abbreviations in the hidden field. In the hidden field leave out articles and prepositions and do not repeat what is already visible.
- **Moves**: After publishing, search for the brand and part of the title and confirm the product appears for the main keywords; if it appears but sits low, compare it with the competitors on price, image and reviews before rewriting words.
- **Evidence**: platform-statement (placement layers); practitioner (ranking depends on sales, discussion testimony, not a platform figure).
- **Sources disagree**: the hidden field has a size limit that varies by platform and category; one source says the whole field is ignored when the limit is exceeded, another says it is indexed up to the limit. Verify in the seller dashboard, and stay well under the limit.
- **Trade-off**: Effort on words against effort on price, images and reviews, which move the position more once the product is indexed.
- **Does not hold when**: The product does not appear at all for its main words; then the problem is indexing, not ranking.

## 3.17 Feed images must show the real product
- **Principle**: Feed images must show the real product faithfully. Platform image rules are strict: no placeholders, no artificial enlargement, no promotional text, watermarks or borders. A generated image must keep its origin metadata so the platform can recognise it as AI-made (see 3.12).
- **Moves**: Use real product photos on a clean background and check each against the platform's size and content rules before submitting. Minimum sizes and metadata requirements change, and a size requirement can start on a dated deadline: re-check the specification.
- **Evidence**: platform-statement.
- **Risk**: AI-generated images that change the product's shape, colour, logo or details. Safe alternative: use AI only for backgrounds and context, and check every detail against the real product.
- **Does not hold when**: The platform's rules for your category allow illustrations or renders; follow that rule.

## Common mistakes
- Stuffing keywords or choosing a high-volume word that does not describe the product.
- Feed price differing from the page.
- Placeholder brand names.
- Promoting a product that is out of stock.
- Watching only sales, not feed diagnostics.

## When NOT to apply
- Selling only through a single marketplace with its own tools and no external ads.
