# SEO / GEO / AEO launch checklist (what code cannot do for you)

Search Console showing "no results" for a site this new is normal: Google must discover, crawl and index
pages before they can earn impressions, and a brand-new URL can take days to weeks.

## 1. Tell Google about the new pages (do this first)
1. Search Console → **Sitemaps** → submit `https://raufokz.github.io/Abdur-Rauf/sitemap.xml`.
2. **URL Inspection** → paste the key URLs → *Request indexing*: home, `for-realtors.html`, `pricing.html`,
   `hire-me.html`, each `services/*.html`, `for/free-realtor-profile.html`, the blog posts.
3. Check **Pages** report for "Discovered – not indexed" or "Crawled – not indexed" and note the reasons.
4. Add the site to **Bing Webmaster Tools** (import from Search Console) — Bing also feeds ChatGPT search and Copilot.

## 2. The GitHub Pages subpath limitation
The site lives at `raufokz.github.io/Abdur-Rauf/` (a *project* site). Crawlers only read `robots.txt` and
`llms.txt` at the **domain root** (`raufokz.github.io/robots.txt`), so the copies in this repo are ignored by
bots. Sitemaps submitted in Search Console still work. A **custom domain** (for example `abdurrauf.com`
or `abdurrauf.dev`) is the single biggest long-term SEO and GEO upgrade: it gives the site its own root
`robots.txt`/`llms.txt`, a brandable name and portable authority. If you buy one, tell me and I will update the
canonical base URL, sitemap and schema in one pass.

## 3. Off-site signals (they matter more than on-page tweaks for a new site)
- Link to the site from: LinkedIn (profile + featured), GitHub profile README, Upwork/Fiverr profiles,
  Domestic Real Estate footer, veronicasellshouston.com footer ("Website by Abdur Rauf").
- Create/complete a **Google Business Profile** (service-area business, Rawalpindi) with the same name/phone.
- Ask real clients for reviews on a verifiable platform; link them from the site.
- Publish one guide per month in `tools/data_blog.py`, targeting a question real Realtors ask.
- Submit to relevant directories (Clutch, Upwork agency, Behance for design work).

## 4. Measure
- GA4 (`G-RF2BMMG4GM`) records the `generate_lead` event for every successful form submit.
- Check Search Console weekly: impressions → queries → pages. Use the queries to refine titles and add FAQs.
- Compare terms in Google Trends (US, 12 months) against `docs/seo-keyword-map.md`.
