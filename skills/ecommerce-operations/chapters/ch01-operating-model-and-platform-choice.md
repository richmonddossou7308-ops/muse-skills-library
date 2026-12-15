# Chapter 1: Operating Model, Platform Choice and Store Set-Up

## Purpose
An online store is an operating business with stock, support, returns, accounting and technical upkeep, and each can become the bottleneck before the first sale. This chapter covers what kind of channel to run, how to choose a platform, how to connect tools, and how to set up and hand over a store. Evidence labels: primary-source | platform-statement | vendor-benchmark | practitioner | general. Platform features, fees and plan limits change and vary by country: check current documentation before promising anything to a client.

## 1.1 Store, marketplace or both
- **Principle**: A marketplace is a sales channel, not a store: you sell inside someone else's space and rules. A platform lets you run your own shop. The owner of an own store is the seller of record: sets prices, collects payment, handles taxes and legal compliance and answers customers on returns and refunds, even when a supplier ships the goods.
- **How it works**: On a marketplace the audience and search system are borrowed, along with their content rules and fees. On an own store you carry acquisition, trust and operations yourself.
- **Moves**: Decide the channel by who already searches for the product, how much control over brand and customer data you need, and what operations you can run. Many shops start on one and add the other later.
- **Evidence**: general.
- **Trade-off**: Reach and speed on a marketplace against control, margin and customer relationship on an own store.
- **Does not hold when**: The product category is sold almost only on one marketplace, or the business is a pure brand with a loyal direct audience.
- **More moves**: Treat a marketplace as one channel next to your own site, decide what each channel is for before connecting it, and keep customer and product data under your control. Before choosing a fulfilment model, list who the customer deals with for delivery problems, returns and refunds, and confirm you can cover that role. Evidence: platform-statement. Marketplace rules and fees differ by country and category, and the seller's tax and consumer-law duties vary: verify the current text.

## 1.2 Choosing a platform: total cost and control
- **Principle**: Choose by total cost of ownership, required features, business model and the team's technical skill, not by the subscription price. Platform families trade control against speed and upkeep: hosted (managed service), self-hosted open source, and headless (storefront separated from the commerce engine through an interface).
- **How it works**: A hosted service removes server work and shifts cost to fees, apps and commissions. A self-hosted plugin keeps data ownership and flexibility but moves hosting, maintenance, performance and security to you. Headless adds freedom and development cost.
- **Moves**: Compare the total twelve-month cost (fees, apps, commissions, hosting, development, maintenance time). Then check integration with carriers and accounting, scalability, time to launch and how hard migration would be later (many redirects and URLs must be rebuilt). If nobody can run a server, the managed option has a concrete advantage.
- **Evidence**: general; practitioner (hosted versus self-hosted maintenance burden).
- **Trade-off**: Convenience against control; a cheap start can become the expensive option once apps and maintenance are counted.
- **Does not hold when**: Requirements are unusual (heavy custom logic, unusual catalogue) so the fee comparison is secondary.
- Verify current prices, plans and availability by country before deciding.
- **Platform families in more detail**: First list the functions needed (payments, online and physical sales, hosting, stock and shipping, marketing tools, security, support); then add commissions, paid integrations and hosting to the monthly plan to get the real cost; then check whether the business model (dropshipping, print on demand, subscriptions, B2B or B2C) needs different apps. Hosted: hosting, updates and security are handled, customisation is limited. Self-hosted: maximum freedom, with updates, maintenance and hosting on your side. Headless: creative control and integrations, but build cost, ongoing maintenance and search risk if badly implemented; worth it mainly for larger or multi-channel operations. For most starting stores a theme-based setup is enough when the theme and apps cover the needs. Evidence: platform-statement from a vendor guide, so not a neutral comparison; no cost figures are given and plan tiers change.

## 1.3 Keep checkout, payments and inventory on the platform
- **Principle**: Payments, inventory and shipping are better left to the commerce platform, so a builder does not own checkout bugs. A hosted checkout keeps card data off your own server and has the lowest maintenance.
- **How it works**: A sandbox or test store does not process real payments; payment activation usually involves a verification step that takes time.
- **Moves**: Activate payments early and allow for verification. For a landing page that sells one product, start with a hosted checkout; use a shop plugin only when a catalogue and cart are needed. Where a built-in processor exists, compare its total cost with a third-party gateway (which may add its own per-transaction surcharge) and check which wallet checkouts it enables.
- **Evidence**: platform-statement.
- **Trade-off**: Less custom control of the checkout, much less risk and upkeep.
- **Does not hold when**: Local payment methods your customers need are not supported by the built-in option.
- Confirm the security scope with the payment provider; verify fees on the current price list.

## 1.4 Payment methods as a deliberate mix
- **Principle**: Payment methods fall into families with different customer experience, fee and settlement timing: cards, direct bank debit, bank redirects, bank transfers, buy-now-pay-later, real-time payments and wallets. Each has its own fee and audience.
- **Moves**: A reasonable default is cards plus at least one digital wallet and a common alternative; add other methods only when they serve a real customer need. Match method to model: recurring products need recurring billing, high-value baskets may justify instalments (if the average order justifies the fee), business customers often prefer bank transfer. Put every method's cost into the order margin and keep visible security signals, since doubts about card data are a frequently cited abandonment reason.
- **Evidence**: general.
- **Trade-off**: Conversion against merchant fee and payment timing.
- **Does not hold when**: Your market has a dominant local method that customers expect.
- Verify current fee lists of each provider.
- **The families in full**: cards, direct bank debit, bank redirects, bank transfers, buy-now-pay-later, real-time payments, vouchers, digital wallets and gift cards. Customers in different regions prefer different methods and not all use cards: map what customers in your markets actually use, then offer a small set that covers them instead of listing every method. Evidence: platform-statement; availability depends on country and provider and changes over time.
- **Trade-off by method**: Buy-now-pay-later pays the merchant the full amount at once while the customer pays in instalments or later; it can raise conversion but often costs the merchant more than cards. Cash on delivery reaches customers who do not use cards but slows collection and adds courier costs: add it only when customers need it. Compare each method's fees with your margins before enabling it. Evidence: platform-statement; the sources give no current figures.
- **Match method to model**: Subscriptions need direct debit or another recurring method, and confirmation can take several business days. Large average baskets benefit from an instalment option. For business customers, offer bank transfer with automatic matching of payments to invoices. Evidence: platform-statement; terms depend on provider and country.
- **Risk**: A bank transfer can be paid late or not arrive in full. Safe alternative: ship only after the transfer is verified as received.

## 1.5 Integrations: reason, owner, review
- **Principle**: Connect a business management system (ERP) when orders, sales channels and stock locations grow, because integration keeps orders, stock, prices and financial data updated in one place. Every integration needs a clear reason, a named owner and a regular check that it still delivers.
- **How it works**: Every installed app adds code, may slow the store and often carries a recurring cost.
- **Moves**: Install as few apps as possible. First check what the theme already does (bundles, upsells, reviews) and add a paid app only for the remaining gap. State the problem before choosing a tool, compare total monthly cost and speed impact, and confirm uninstalling leaves no code behind. Avoid stacking overlapping apps.
- **Evidence**: general; practitioner.
- **Trade-off**: Features against speed, cost and maintenance surface.
- **Does not hold when**: Scale or channel count makes manual work costlier than the integration.
- **ERP integration, step by step**: Before integrating, define one source of truth for stock and product data. Plan the sync direction (one-way, two-way, broadcast or one-off migration) and what is synchronised (orders, stock, products, prices, customer and financial data). Add retries and monitoring for stock sync errors. For each integration write down what it is for, who maintains it and which metric is reviewed monthly. With few orders and a single channel, advanced integrations can wait; if stock already sits in several places, clean the data before connecting. Evidence: platform-statement; general. Cost ranges quoted by vendors depend on size and age of the system and are not verified.
- **Risk**: Integration spreads bad data faster. Safe alternative: clean product and stock data first, then connect; never use the integration to fix data problems.

## 1.6 Setting up store basics in a logical order
- **Principle**: Store basics follow a logical order: business identity and currency, country and taxes, shipping methods and zones, policies, then payments. Structure the main menu as a few well-named categories that match real catalogue collections, with service information (shipping, returns, contact, legal) in the footer.
- **Moves**: Publish essential pages (contacts, shipping and returns, policies) before opening. Translate what sells first (products, collections, policies, checkout) and the blog afterwards, because a missing translation falls back to the default language.
- **Evidence**: general; platform-statement.
- **Trade-off**: Speed to open against completeness of policies.
- **Does not hold when**: Selling a single product through a single page where a full menu is unnecessary.
- Taxes and consumer-law information duties: dated theory for Italy/EU; verify the current text.

## 1.7 Building a store for a client: ownership, access, handover
- **Principle**: Decide at setup whether a store is a test environment or a client deliverable. A store built to be handed over should be created as a transferable store from the start, because test or development stores are meant for building and testing and may not be transferable. Before a transfer, no payment or financial product should be active on it, since one activated after the transfer request can make the acceptance fail.
- **Moves**: Treat handover as a formal step. Write the limits of the builder-owned store into the handover brief (no real transactions, test shipping labels, limited apps, storage limits) and test checkout only with test orders. Define staff roles and give each collaborator only the areas they need; review roles when responsibilities change. Review the platform changelog monthly for the areas that touch clients (checkout, payments, analytics) and confirm a feature against current documentation before promising it, since availability depends on country and plan.
- **Evidence**: platform-statement (dated 2026-12-03); general.
- **Trade-off**: A little planning at the start against a failed or rebuilt handover.
- **Does not hold when**: You are building for yourself on a store you will keep.
- Program terms and limits change; verify on the day.

## 1.8 Roles and skills
- **Principle**: Running a shop needs skills rarely held by one person: site upkeep, search optimisation, data analysis, stock management, product information, support and accounting. Assign each to a named owner or buy it in.
- **Moves**: Use the list as a map. Technical skills include site maintenance, search optimisation, data analysis, stock management, product information, conversion optimisation, paid advertising and payments; cross-functional ones include communication, problem solving, adaptability and empathy with customers. Assign each item to a person, a tool or an agency; items left unassigned are the learning or hiring plan.
- **Evidence**: general; platform-statement.

## 1.9 Name an owner for every operating part
- **Principle**: An online store has stock, customer support, returns and accounting, and each part can become a bottleneck before the first sale.
- **Moves**: Before launching, list each part and name who or what handles it (you, a collaborator, an agency or a tool). Parts without an owner are the first risk to fix.
- **Evidence**: general.
- **Does not hold when**: A one-product test sold by hand.

## 1.10 Live selling formats
- **Principle**: Live selling comes in two models: one-to-many (a presenter sells to an audience in real time) and one-to-one (a customer talks to an adviser on video). They suit different products.
- **Moves**: One-to-many suits products bought on impulse and a presenter who already has an audience; one-to-one suits considered purchases. For many direct-to-consumer brands, live production is costly for a small and volatile audience, so test with a single session before building a studio.
- **Evidence**: practitioner (one seller's view, who has a product interest in this area; no market figures verified).
- **Trade-off**: Closeness and real-time answers against production cost and audience volatility.
- **Does not hold when**: There is no existing audience to watch.

## 1.11 Upgrading to a higher-cost plan
- **Principle**: A higher-cost plan pays off only when measurable savings plus the added revenue it truly generates clearly exceed the subscription difference; prestige is not a reason to upgrade. This applies the total-cost view of 1.2 and the app discipline of 1.5 to an existing store.
- **How it works**: Add up the savings on payment fees and on apps the plan would make unnecessary, add the revenue the extra features actually produce, and compare the total with the subscription difference at your own sales volume.
- **Moves**: First try the plans and apps you already have. Re-run the calculation when volume, payment mix or app list changes.
- **Evidence**: general. Subscription prices and terms are dated list prices (snapshot 2026-12-04) and differ by currency; verify the current rates.
- **Trade-off**: A fuller plan can lower fees at volume and adds a fixed cost that hurts at low volume.
- **Does not hold when**: A needed feature exists only on the higher plan, so the choice is about capability, not cost.
- Sources disagree: practitioner threads put the break-even point at different sales levels, so no figure is given here; compute it from your own statements.

## Common mistakes
- Picking the platform on the monthly fee alone.
- Connecting systems before cleaning the data they would spread.
- Installing an app before checking what the theme does.
- Building a client store on a non-transferable store.
- Promising a feature that depends on a higher plan or another country.

## When NOT to apply
- A one-product test where a single hosted page is enough.
