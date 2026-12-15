# Chapter 56: Shop and Homepage Interface Details: Themes, Widgets, Listings, Filters and Checkout Forms

## Purpose
Concrete interface details that extend ch49 for shops and small sites: how to test a ready-made theme, what a homepage and footer should carry, how listings and filters behave, and which form practices prevent errors and duplicate orders. Findability principles are in ch49, page conversion structure in ch42, forms and errors in ch44. Guidance comes from usability research and a few practitioner observations; confirm on your own traffic, and conversion effects are not measured here.

## 56.1 Test a theme on your own catalogue
**Principle.** Choose a theme by testing it on your catalogue: the product page and search matter more than the home page, and the mobile layout is where themes most often break.
**Moves.**
- Compare the catalogue shape (few products with strong photos, or many items with filters) with the theme's layout.
- Open the demo product page, search and mobile view before committing.
**Evidence.** general (didactic criteria, not measured).
**Trade-off.** A demo is staged with ideal content; load real products early.
**Does not hold when.** The site is a brochure with no catalogue.

## 56.2 Widgets must not cover the main action
**Principle.** Floating chat or messaging bubbles can cover the main purchase button on phones, so visitors tap the widget instead of buying (one practitioner observation).
**Moves.** Test every widget on a phone and confirm the add-to-cart button is fully visible and reachable.
**Evidence.** practitioner.
**Risk.** A floating widget over the add-to-cart button. Safe alternative: keep widgets clear of the main action and check the page on a phone.
**Does not hold when.** The widget is the main action by design.

## 56.3 Menu, footer and service information
**Principle.** The main menu answers "where do I find what", with few items and the most important collections; submenus belong only where real subcategories exist. Service information (shipping, returns, contact, privacy, terms) belongs in the footer and should be easy to reach.
**Moves.**
- Separate purchase navigation from service information; keep shipping and return pages one click from the menu or footer. The link to fewer abandoned carts is an inference, not a measured result.
- The footer closes the page with what visitors look for last: contact details identical to the contact page, links to the main and legal pages and optionally a final call to action.
- A newsletter sign-up in the footer only where a proper consent form exists; data-protection duties for consent are dated and Italy/EU specific, so verify the current text.
**Evidence.** general; practitioner.
**Trade-off.** A rich footer competes with the page end; keep it plain.
**Does not hold when.** The site has a handful of pages and no returns policy.

## 56.4 Homepage details
**Principle.** Treat the homepage as an elevator pitch: it makes the site easy to enter, says who you are and what you offer, shows real examples, invites one specific action and stays simple. It answers three questions within seconds: where am I, what do you offer, what should I do next?
**How it works.** If the first screen does not show what you sell and why it matters, visitors will not scroll.
**Moves.**
- Let the logo return to the homepage from every page and include an explicit Home link.
- Use a concise tagline and real product images instead of generic welcome messages or decorative stock; show product samples instead of only category links; do not let a seasonal promotion replace the main offer.
- A typical personal-site order: hero (title, subtitle, one button), proof (logos, numbers, reviews), summary of services, a few projects, a short introduction and a closing call to action, each built from shared styles.
- Use specific action labels, a conventional layout, little motion and no pop-ups other than legally required ones (ch52.2).
**Evidence.** platform-statement and practitioner (UX research publications; apply with your brand and users in mind); the section order is a pattern, not a rule.
**Trade-off.** Convention lowers distinctiveness (ch49.1).
**Does not hold when.** A tested, unusual first visit is the brand.

## 56.5 Listings and filters
**Principle.** On listing pages group colour variants as one item with swatches, show several thumbnails per product, and display price per unit where comparison matters. Filters and sorts should cover essential criteria and let the customer narrow results without losing track of what is applied.
**Moves.**
- Replace separate listings for variants with one item and colour swatches; show at least three thumbnails per product, more for clothing; show unit price for weight or volume products.
- Offer essential filters (for example price, rating, colour, size, brand where relevant), allow several values in one filter, provide core sorts (price, rating, best sellers, newest) and summarise applied filters.
- Use a horizontal filter bar only with roughly ten filters or fewer; otherwise a sidebar.
**Evidence.** vendor-benchmark (one study of listing pages; the share of sites with each issue varies by sample and year, and the ten-filter limit may not fit every catalogue).
**Trade-off.** Variant grouping needs consistent product data (ch49.2).
**Does not hold when.** A small collection needs no filters.

## 56.6 Checkout form practices
**Principle.** Good checkout forms follow a short list of practices that prevent errors and duplicate orders.
**Moves.**
- Offer guest checkout by default and account creation after purchase.
- Use correct autocomplete attributes and input types (numeric input for card and phone fields).
- Validate while the user types, with messages that explain how to fix the error (ch44.3); keep the order summary visible; disable the submit button after the first click.
**Evidence.** platform-statement (form standards evolve: check current guidance when implementing).
**Trade-off.** Live validation can interrupt typing; show errors once a field is complete.
**Risk.** Allowing a second click to submit twice. Safe alternative: disable submit and show progress after the first click.
**Does not hold when.** A payment provider's hosted form controls the fields.

## Checklist
- [ ] Theme tried on real products, product page, search and phone.
- [ ] No widget over the buy button.
- [ ] Service pages one click away; consent form behind any sign-up.
- [ ] Homepage answers three questions on the first screen.
- [ ] Variants grouped; filters multi-select with applied summary.
- [ ] Guest checkout, autocomplete, one-click submit guard.

## Connects To
ch42 (page structure), ch44 (forms, errors), ch49 (findability), ch52 (motion), ch55 (artefacts).
