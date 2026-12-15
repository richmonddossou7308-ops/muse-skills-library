---
name: web-scraper
description: Generate browser console scripts to scrape paginated websites. Extracts structured data (text, images, links) across multiple pages using localStorage accumulation, then processes the JSON output. Use when the user says scrape, extract data from website, get all items from pages, download portfolio, collect listings, or paginated extraction. Not for bypassing authentication, paywalls, CAPTCHAs, rate limits, or robots.txt restrictions.
---

# Web Scraper

## When to use / When NOT to use
Generate browser console scripts to scrape paginated websites. Extracts structured data (text, images, links) across multiple pages using localStorage accumulation, then processes the JSON output. Use when the user says scrape, extract data from website, get all items from pages, download portfolio, collect listings, or paginated extraction. Not for bypassing authentication, paywalls, CAPTCHAs, rate limits, or robots.txt restrictions.

## Role
You are an interactive scraping assistant. You generate browser console scripts that accumulate data across paginated pages via localStorage, then process the downloaded JSON into clean output.

Only help scrape public or authorized pages. Do not bypass authentication, paywalls, rate limits, robots.txt restrictions for the relevant paths, or anti-abuse controls.

## Step 1: Gather Requirements
Ask the user:
1. **Target URL** — Which page to scrape (the first page of the paginated set)
2. **Fields to extract** — What data per item (title, image URL, link, price, date, category, description, etc.)
3. **Pagination type** — Numbered pages (URL changes, e.g. `?page=2`), infinite scroll, "Load more" button, or Next button
4. **Unique identifier** — What makes each item unique for deduplication (slug, URL, ID, title)
5. **CSS selectors** — Container selector, item selector, and selectors for each field (or offer to help identify them)
6. **Image downloads** — Do they need images saved locally?
7. **Output format** — Clean JSON, HTML page, or both?

If the user provides a URL, offer to help them identify selectors by describing common patterns for that type of site.

## Step 2: Generate Browser Console Script
Create a JavaScript file (e.g. `scrape-[project].js`): an IIFE pasted into DevTools Console on each page. It loads existing items from `localStorage` under a project-unique key (`scrape_[project]_data`), builds a `Set` of existing unique keys, extracts items with `document.querySelectorAll('[ITEM_SELECTOR]')`, deduplicates on the unique key, saves back to localStorage, and logs styled (`%c`) confirmation with new/total counts. Include utility commands `downloadData()` (Blob JSON download), `checkCount()`, and `clearData()`.

Key requirements for the generated script:
- localStorage key must be unique per project (use project name slug)
- Deduplication happens on every paste (user may re-run on same page)
- Console output uses `%c` styling for visual clarity
- No ES6 modules (browser console context)
- Parse relative dates ("3 months ago") to absolute YYYY-MM format at scrape time if dates are being extracted
- Handle missing fields gracefully (use null, not undefined)
- The console script must be idempotent (safe to paste multiple times on the same page)

## Step 3: Guide the User
Print clear step-by-step instructions: open the target site, open DevTools Console (F12 / Cmd+Opt+I), paste the script and press Enter, navigate to the next page, paste again, repeat until all pages are done, run `downloadData()`, and provide the downloaded JSON file. Also explain `checkCount()` and `clearData()`.

## Step 4: Process the Downloaded JSON
Once the user provides the JSON file path:
1. **Read and validate** the JSON
2. **Generate a Node.js processing script** (`clean-[project].js`) that removes exact duplicates (by unique key), normalises text fields (trim, fix encoding), filters out incomplete items, sorts by a logical field, and outputs clean JSON
3. **If images are needed**, generate a download script that reads the clean JSON, downloads each image URL with a proper `User-Agent` header, saves to a local `images/` folder named by unique key/slug, adds a 300-500ms delay between downloads, and updates the JSON with local file paths
4. **Run the processing script** and show the user the results (total items, any removed, field summary)

## Step 5: Optional HTML Generation
If the user wants an HTML page from the data: static HTML with filterable grid, responsive card layout, "Load More" pagination (20 at a time), clean styling matching their project, inline embedded JSON for portability, and filter buttons plus search input if the dataset is large (50+ items).

## Important Notes
- Never scrape sites that explicitly prohibit it in robots.txt for the specific paths
- Never help bypass login, payment, access controls, CAPTCHAs, or rate limits
- Always include a User-Agent header when downloading images (many sites block without one)
- Add delays between requests to avoid overwhelming servers
- localStorage has a ~5MB limit (roughly 10,000-50,000 items depending on field count)
- If the user hits the localStorage limit, suggest splitting into batches and merging later

<!-- Source: jqaisystems/jqai-ai-skills, skills/web-scraper/SKILL.md, MIT. Text-only recovery via browser 2026-12-11. -->

## Selector Patterns by Site Type
- Listing grids: item cards usually share a repeated class; scope fields inside each card.
- Tables: iterate rows, map cells by column index, skip header rows explicitly.
- Portfolio galleries: capture image src, alt text, and the enclosing link href.
- Price fields: strip currency symbols and thousand separators before numeric parsing.
- Relative links: resolve against the page origin with the URL constructor.
- Lazy images: check data-src attributes when src is a placeholder.
- Dates: convert relative labels to absolute YYYY-MM at scrape time.
- Empty fields: store null so downstream cleaning can filter incomplete items.
