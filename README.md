# Abdur Rauf — Portfolio

Personal portfolio and services site for **Abdur Rauf** — Full Stack Developer and
Technical Operations Team Lead at AESYRIX, based in Rawalpindi, Pakistan.

Live: <https://raufokz.github.io/Abdur-Rauf/>

## Structure

```
index.html                    Homepage (hand-written, "studio" design)
for-realtors.html             Hub for U.S. Realtors (services, trial offer, FAQ)
for/                          Niche pages: Houston, teams, investors, new agents
services/                     11 realtor service pages + 8 development/ops pages + index
projects/index.html           "Show all" projects page (filter + live search)
blog/                         Guides for Realtors (SEO, GEO/AEO, CRM, outreach...)
case-studies/                 Long-form project write-ups
pricing.html  contact.html  about.html  hire-me.html  thank-you.html
free-realtor-website-audit.html  realtor-website-demo.html
sitemap.html  sitemap.xml  robots.txt  llms.txt

css/studio.css                Design system (homepage + all pages)
css/pages.css                 Inner-page layer (loaded after studio.css)
css/home-extra.css            Homepage-only additions (slider, offer band)
js/studio.js                  Homepage script
js/ui.js                      Inner-page script (menu, reveal, slider, filters, lead form)
js/slider.js                  Homepage projects slider
tools/                        Page generator + QA (not deployed logic)
assets/                       Images, CV PDF, icons
```

The site is static HTML, CSS and JavaScript and is served as-is (no build step
in production). Most inner pages are *generated* by a small Python script and
the output is committed:

```
python3 tools/build_site.py     # regenerate pages, sitemap.xml, robots.txt, llms.txt
python3 tools/check_site.py     # links, anchors, JSON-LD, titles, h1, canonicals
python3 -m http.server 5510     # preview
```

Content lives in `tools/data_services.py` (services), `tools/data_blog.py`
(guides), `tools/content/projects.json` (projects) and `tools/pages_extra.py`
(hub pages). `index.html` is edited by hand.

## Principles this site is built on

1. **All content lives in HTML.** Nothing important is injected by JavaScript.
   Search engines and users with a failed script both see the full page.
2. **No unverifiable claims.** No ratings, client counts, revenue figures or
   percentage improvements are published unless they can be evidenced. Places
   where real data belongs are marked with a visible `.todo` / `.note` block.
3. **Every page targets one topic** (see `docs/seo-keyword-map.md`). Service and case study pages exist so the
   site has more than a single URL competing for search traffic.
4. **Performance is a feature.** No icon fonts, no CDN scripts in the critical
   path, one web font, inline SVG icons, WebP images.

## Editing

- **Add a project** — add an entry to `tools/content/projects.json`
  (`name, cat, t[], img, link, tech[], desc`) and run the build. It appears on
  the projects page; add its name to `FEATURED` in `tools/build_site.py` for
  the homepage slider (then paste the regenerated slider into `index.html`).
- **Add a service / guide** — add an entry to `tools/data_services.py` or
  `tools/data_blog.py` and run the build. Sitemap, nav and footer update automatically.
- **Leads** — every form posts to Formspree (`xaqzrjow`) with a honeypot, consent,
  UTM and page URL fields; successful submits show an on-page confirmation and
  fire a GA4 `generate_lead` event. Check the Formspree dashboard once after deploying.
- **Change colours** — edit the custom properties at the top of `css/studio.css`.

## Outstanding items

Search the codebase for `class="note"` and `class="todo"` — each marks content
that needs real data before it should be published as fact:

- [ ] **Domestic Real Estate screenshot** — only project still using the logo rather than a screenshot
- [ ] **Exact production stack for Domestic Real Estate** — currently described generically
- [ ] **Verified results** for the three case studies (analytics, CRM exports, client confirmation)
- [ ] **Correct LinkedIn URL** — two different ones existed previously; confirm and use one everywhere
- [ ] **ISA / real estate call agent dates** — marked `2024` in `cv.html` and on the site
- [ ] **Export the CV** — open `cv.html`, Ctrl+P → Save as PDF, replace `assets/doc/pdf/AbdurRauf.pdf`
- [ ] **Link testimonials to their source** (Upwork/Fiverr/LinkedIn) so they are verifiable

## Outbound

`OUTBOUND.md` holds the LinkedIn profile copy, Upwork profile and proposal
template, cold-email scripts and a weekly sending rhythm. The site closes;
those open. Neither works alone.

## License

MIT — see [LICENSE](./LICENSE).
