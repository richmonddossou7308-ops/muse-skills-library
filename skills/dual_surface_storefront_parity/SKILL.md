# Dual Surface Storefront Parity

## Lock one canonical version

- Use this skill when the same storefront, catalogue or ordering flow lives on two surfaces, such as a Muse site and an externally hosted site.

- Name both surfaces and the canonical source for products, prices, descriptions, media and ordering rules before you edit either one.

- Record every intentional difference the user approved, with its scope, so an approved difference is never reported as a defect and an unapproved one is never excused as a platform limit.

- Treat a platform limit as a gap to close or disclose, not as permission to ship a lesser version on one surface.

## Compare the catalogue and media

- Compare the full product set on both surfaces, including count, names, descriptions, prices, currency wording, discounts and availability.

- Compare the media type for every product, not only its presence, so a product video on one surface never becomes a still photo on the other without explicit approval.

- Check that product media actually plays on each surface and matches the agreed duration, looping, sound and watermark rules.

- Check names, labels and add to cart controls are visible for every product on both surfaces, including bundle or family offers.

## Compare buying, admin and privacy

- Verify cart, checkout, admin and order behaviour read-only by default, by inspecting the live pages, forms and existing records without creating, editing, publishing or deleting anything.

- Before any test order or product mutation, show the merchant the exact change and get explicit approval, following [Store Operations](/opt/muse/skills/store-operations/SKILL.md).

- When approved, use only clearly disposable test records, restore any price or stock you touched, delete the test order and test product, and confirm the cleanup on both surfaces.

- Compare what the customer sees after ordering with what the seller or admin sees, and keep order identifiers, images or internal details out of the customer view when the brief requires it.

- Verify any hidden or password protected admin route on the surface that carries it read-only unless the merchant approved a disposable test product, and confirm an approved change appears on the public side before you remove it.

- Check shared data expiry or claim deadlines for the database or hosting behind either surface and surface them before they can take the catalogue, orders or admin offline.

## Verify on real layouts before claiming parity

- Open both live surfaces at phone and computer widths and compare layout, themes, navigation speed to the catalogue and readability, not only the underlying data.

- Re-run the full comparison after every catalogue, media, price or ordering change on either surface, because parity decays one edit at a time.

- Report parity surface by surface with what you checked and any remaining gap, and never claim the two are exactly the same while a known gap remains.

- Use [Store Operations](/opt/muse/skills/store-operations/SKILL.md) for single store catalogue, inventory and order handling inside one store.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Drive both surfaces from one shared catalogue source when the platforms allow it, so parity is structural instead of rechecked by hand.

- Keep a short parity checklist beside the project files and update it whenever the user adds a product, a rule or an approved difference.
