# Chapter 2: Catalogue Structure and Product Data

## Purpose
The catalogue is the operating asset: every ad feed, listing, page and report is derived from it. This chapter covers how to decide what to sell, structure products, keep data clean and handle the product lifecycle. Product-page persuasion belongs to `conversion-and-paid-growth`; search markup and URLs belong to `seo-practice`. Evidence labels: primary-source | platform-statement | vendor-benchmark | practitioner | general.

## 2.1 Start narrow, give every product a role
- **Principle**: Start with a few products that each have a declared role (entry product, flagship, complementary item). Every entry product should have a positive contribution, because surplus catalogue ties up cash.
- **How it works**: Roles also set where effort goes: classify products as traffic drivers, high margin, entry or seasonal, and invest photos, video and descriptions in order of role weight.
- **Moves**: For each product state whether it brings traffic, margin or completes a bundle; if none applies it is surplus catalogue. Test demand with small batches, pre-orders or made-to-order production before large quantities.
- **Evidence**: general.
- **Trade-off**: A narrow range limits choice and cross-sell, but keeps cash and attention concentrated.
- **Does not hold when**: Customers expect depth (specialist category) or the platform rewards breadth.

## 2.2 Sales data decide which products can carry acquisition cost
- **Principle**: Before setting campaigns, per-product sales data show which products can carry acquisition cost, at what price, through which channel and for whom.
- **Moves**: Use a per-product sales report and ABC analysis to find what generates most revenue; ask which of them keep enough margin to carry acquisition cost and which sell only on discount (a bestseller that sells only discounted may lack lasting demand). Identify best customers by total spend, order count and region. Data show associations, not causes: a product that sells little may lack visibility rather than demand, so treat findings as hypotheses.
- **Evidence**: platform-statement.
- **Trade-off**: Quick prioritisation against the risk of reading visibility problems as demand problems.
- **Does not hold when**: Too little sales history exists (new store); use staged validation instead (chapter 4).

## 2.3 Prepare product data as a table first
- **Principle**: Product data is best prepared as a table before any import, builder or generation prompt, because the table is what creates the products.
- **Moves**: List for each product its name, short description, variants (size, colour), price as a number with currency, and collection. Define custom fields with a type and validation rules before entering data; renaming them later across many products is costly. Use a field for data belonging to one product and a reusable content object for content edited once and shown in several places (FAQs, size guides).
- **Evidence**: general; platform-statement.
- **Trade-off**: Upfront design time against expensive rework.
- **Does not hold when**: A handful of products edited by hand.
- **Tags or typed fields**: Use tags for simple grouping or automation, and typed fields for structured values that need validation, such as a measurement in centimetres, a date or a file. Plan names and types before populating the catalogue. Evidence: general (common practice).

## 2.4 Variants, collections and menus
- **Principle**: Options such as size or colour belong to one product as variants, not as separate duplicate products. Manual collections are curated by hand; automatic collections gather products by rule, so new matching products join without work.
- **Moves**: Use rule-based collections for categories with consistent tagging and manual ones for hand-picked selections. Campaign categories run best with one tag and an automatic rule and are retired cleanly when the season ends. Keep the menu to few well-named categories matching real collections; add sub-menus only for subtypes customers search for. If one variant states a fact the others omit, buyers guess: give every item in a category the same information in the same place.
- **Evidence**: platform-statement; general.
- **Trade-off**: Automation saves work but depends on consistent tags.
- **Does not hold when**: The catalogue is tiny and curated.

## 2.5 Bulk import safely
- **Principle**: A bulk file import can silently overwrite or skip data.
- **How it works**: Typically existing rows are skipped unless overwrite is on; with it on, an empty optional cell clears the stored value while a missing column leaves it unchanged; bulk deletion is not done by import.
- **Moves**: Export the catalogue as a backup first; keep the file UTF-8 with the expected separators (spreadsheet programmes can change them); test with about five rows before the full file; use the platform's bulk actions for deleting or archiving. Leave option fields unchanged unless you intend to rebuild variants.
- **Evidence**: platform-statement (dated 2026-12-03).
- **Risk**: Changing option names or values in a live import can create a default variant, delete existing variants or create new variant identifiers that break integrations. Safe alternative: change options in a test copy and leave them untouched in live imports.
- **Trade-off**: Speed against reversibility.
- **Does not hold when**: Rules differ in the platform in use; verify current rules.

## 2.6 Out-of-stock and discontinued products
- **Principle**: What to do depends on whether the page still earns traffic or links, so check its performance first.
- **Moves**: Temporarily out of stock: keep the page with accurate availability and a restock or alternative notice. Discontinued with a close replacement: permanent redirect to it. Discontinued with no replacement: redirect to a fitting parent category, otherwise return a not-found or gone response. A temporarily empty list can be a normal page with a useful message.
- **Evidence**: general. Sources disagree: one practitioner recommends redirecting retired pages one-to-one to their category and removing internal links to them; another says sending users elsewhere without notice is a poor experience. Decide case by case.
- **Risk**: Redirecting every missing product to the home page creates soft not-found errors and a poor experience. Safe alternative: redirect one-to-one to a relevant page, or return not-found/gone when none exists.
- **Does not hold when**: The page earns no traffic or links; then simple removal is fine.

## 2.7 Internal search and content moments
- **Principle**: Internal search is often where a motivated customer is lost. Improve it starting from the most frequent and the zero-result queries.
- **Moves**: Review those queries regularly and fix synonyms, naming and missing products. A store linked to content can let the catalogue follow content moments (releases, seasonal collections, gift sections by recipient and budget); check that promotion dates and terms do not contradict each other.
- **Evidence**: general; practitioner (single store observation for content moments).
- **Trade-off**: Effort on search tuning against the value of each saved search.
- **Does not hold when**: A small catalogue where browsing suffices.
- **Per frequent query decide**: does it need a synonym, a fix in the product title, or a dedicated collection? Use boosts for promotions and best sellers, build filters from what customers actually use, and test any search app on your own catalogue with the top queries before committing. Filters only work if product data is consistent. Evidence: general (method only; no app comparison).

## 2.8 Test a low-cost trial format where buyers cannot try first
- **Principle**: When buyers cannot try a product before buying, a small or trial-size format, or a credit towards the full product, may reduce purchase risk. Plausible, must be tested.
- **Moves**: Compare with the current page in a test and judge by purchases of the full product, not trial sales alone.
- **Evidence**: general (no measured result confirmed).
- **Does not hold when**: Category does not allow small formats.

## 2.9 Reusable content objects
- **Principle**: Use a field for data that belongs to one product, and a reusable content object (a structured entry defined once) for content edited in one place and shown wherever needed, such as FAQs, size guides or team members.
- **How it works**: Create the object definition, then link its entries to products through a reference field, so one edit updates every product that uses it.
- **Moves**: Design the structure before populating the catalogue.
- **Evidence**: practitioner (developer discussion and individual reports; a reported limit on the number of objects was not confirmed in documentation).
- **Risk**: Converting text on hundreds of live products to a linked object is laborious and error-prone. Safe alternative: design the structure first.
- **Does not hold when**: The content is unique to one product.

## 2.10 Complete, consistent product information
- **Principle**: If one variant states a fact the others omit, buyers guess and get frustrated; every item in a category should carry the same information in the same order.
- **Moves**: Define a fixed attribute template for the category and fill it for every variant, including size, capacity or count. Missing facts (materials, labelled dimensions, compatibility) feed wrong purchases and returns (chapter 5.13).
- **Evidence**: vendor-benchmark (usability research; findings are category-specific).
- **Does not hold when**: A one-off item with no sibling products.
- Page layout, gallery, 3D or augmented-reality media and persuasion belong to `conversion-and-paid-growth`.

## Common mistakes
- Separate products for each size or colour.
- Populating custom fields before naming and typing them.
- Importing with overwrite on a live catalogue without a backup.
- Redirecting every retired product to the home page.
- Keeping slow-moving surplus as "range".

## When NOT to apply
- Fully automated large catalogues fed by a supplier system with its own rules.
