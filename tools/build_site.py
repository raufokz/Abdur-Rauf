# -*- coding: utf-8 -*-
"""Static site generator for the portfolio. Usage (from repo root):  python3 tools/build_site.py
Outputs plain HTML into the repo; nothing here runs in production."""
import json, os, re, sys
from urllib.parse import urlparse
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
from data_services import SERVICES, BY_SLUG as NEWSVC, COMMON_NOTE
from data_blog import POSTS, BY_SLUG as BLOG, DATE as BLOG_DATE
import pages_extra as X

CONTENT = os.path.join(ROOT, "tools", "content")
PAGES = []   # (path, title, group, priority, changefreq)

def reg(path, title, group, prio="0.7", freq="monthly"):
    PAGES.append((path, title, group, prio, freq))

def load(name):
    with open(os.path.join(CONTENT, name + ".json"), encoding="utf-8") as f:
        return json.load(f)

# ------------------------------------------------------------------ legacy content migration
def fix_legacy(h, depth):
    P = pre(depth)
    h = re.sub(r'<svg[^>]*>\s*<use href="#i-arrow"\s*/>\s*</svg>', "→", h)
    h = re.sub(r'(?:\.\./)?index\.html#contact', P + "contact.html", h)
    h = re.sub(r'(?:\.\./)?index\.html#projects', P + "projects/", h)
    h = re.sub(r'(?:\.\./)?index\.html#pricing', P + "pricing.html", h)
    h = re.sub(r'(?:\.\./)?index\.html#journey', P + "about.html#story", h)
    h = re.sub(r'(?:\.\./)?index\.html#services', P + "services/", h)
    h = h.replace('class="btn btn--primary"', 'class="btn btn--primary shine"')
    return h

LEGACY_FORM_SERVICE = {
    "real-estate-virtual-assistant": "Remote ISA / inside sales",
    "real-estate-web-development": "Realtor website design & management",
    "gohighlevel-crm-automation": "CRM setup & lead follow-up",
    "technical-seo-performance": "SEO / AEO / GEO audit",
}

def legacy_page(name, path, active, crumb_mid, form_service, side_links):
    d = load(name)
    depth = path.count("/")
    P = pre(depth)
    art = fix_legacy(d["article"], depth)
    extra = fix_legacy(d["head_extra"], depth)
    actions = "".join(re.findall(r"<a class=\"btn.*?</a>", extra, re.S))
    cta_h = re.search(r"<h2>(.*?)</h2>", d["cta"], re.S)
    cta_p = re.search(r"<p>(.*?)</p>", d["cta"], re.S)
    ch = html.unescape(re.sub("<.*?>", "", cta_h.group(1))) if cta_h else "Start a project"
    cp = html.unescape(re.sub("<.*?>", "", cta_p.group(1))) if cta_p else "Tell me what you need."
    crumb = [("Home", P + "index.html")] + [(a, P + b) for a, b in crumb_mid] + [(html.unescape(re.sub("<.*?>", "", d["h1"])), "")]
    u = url_of(path)
    crumb_ld = [("Home", BASE)] + [(c[0], BASE + c[1]) for c in crumb_mid] + [(crumb[-1][0], u)]
    ldj = ld_breadcrumb(crumb_ld)
    jsonld = "\n".join(f'<script type="application/ld+json">\n{j}\n</script>' for j in d["jsonld"])
    side_li = "".join(f'<li><a href="{P + h}">{esc(t)}</a></li>' for t, h in side_links)
    main = f"""{crumbs(crumb)}
<section class="page-hero solo">{aurora()}
  <div class="wrap">
    <div>
      <span class="kicker">{esc(html.unescape(d['eyebrow'] or 'Page'))}</span>
      <h1>{d['h1']}</h1>
      <p class="lede">{d['lede']}</p>
      <div class="hero-actions">{actions or f'<a class="btn btn-accent btn-lg shine" href="{P}contact.html">Get a free quote →</a><a class="btn btn-wa btn-lg" href="{wa()}" target="_blank" rel="noopener">WhatsApp</a>'}</div>
    </div>
  </div>
</section>
<div class="band tight">
  <div class="layout">
    <div><p class="updated">Updated {TODAY_HUMAN} · by Abdur Rauf</p><article class="prose">{art}</article></div>
    <aside class="side">
      {lead_form('lead-' + name.split('__')[-1][:30], depth, form_service, compact=True, heading='Ask a question', sub='I reply within one business day.', subject='Enquiry: ' + html.unescape(re.sub('<.*?>', '', d['h1'])))}
      <div class="side-card"><h3>Related</h3><ul class="side-list">{side_li}</ul></div>
    </aside>
  </div>
  {cta_band(ch, cp, depth)}
</div>"""
    write(path, shell(path, depth, active, d["title"], d["description"], main, jsonld, og_type="article" if "case" in path else "website", og_title=d.get("og_title") or None, og_desc=d.get("og_desc") or None))
    return d

# ------------------------------------------------------------------ projects
FUN_PROJECTS = {"Shooter Game", "Quiz By Rauf"}
# Animated "image / mountain" icon (inline SVG, wired-outline style, CSS-animated; no external request).
ICON_IMG = ('<svg class="ico-mtn" viewBox="0 0 48 48" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="6" y="9" width="36" height="30" rx="4"/>'
            '<circle class="sun" cx="16" cy="19" r="3.2"/><path class="mtn" d="M6 35l11-11 8 8 6-6 11 11"/></svg>')

def project_list():
    ps = load("projects")
    extra = [
        dict(name="Veronica Medellin — HomeSmart Houston", cat="Realtor website · Houston, TX", t=["realestate"], img="assets/images/projects/shots/veronica-medellin.webp", shot_alt="Homepage of veronicasellshouston.com: bilingual Realtor, HomeSmart, Houston",
             link=VERONICA, tech=["Realtor website", "Listing promotion", "AI videos"],
             desc="Ongoing website development and improvements, listing promotion and AI-assisted property videos for Houston Realtor Veronica Medellin."),
        dict(name="Domestic Real Estate", cat="Real estate marketplace · USA", t=["realestate"], img="assets/images/projects/domestic-real-estate-logo.webp", logo=True,
             link="case-studies/domestic-real-estate.html", caseStudy=True, tech=["Listings", "Search", "Lead capture"],
             desc="U.S. real estate marketplace with listings, search and separate journeys for buyers, sellers and investors, wired into lead follow-up."),
    ]
    for p in ps:
        if p["name"] in FUN_PROJECTS:
            p["t"] = p["t"] + ["fun"]; p["fun"] = True
    return extra + ps

FEATURED = ["Veronica Medellin — HomeSmart Houston", "Domestic Real Estate", "OmniReferral", "iProply", "LeadVault", "DealsDown", "Relowcaters", "Leadiums", "TenantFlow", "PakFix.pk", "Aesyrix", "MRLink"]

def project_card(p, depth, slide=False):
    P = pre(depth)
    link = p["link"]; ext = link.startswith("http")
    href = link if ext else P + link
    host = urlparse(link).hostname.replace("www.", "") if ext else "case study"
    text = " ".join([p["name"], p["cat"], p["desc"]] + p["tech"]).lower()
    cls = "card" + (" slide" if slide else "")
    media = "card-media logo" if p.get("logo") else "card-media"
    chips = "".join(f"<span>{esc(t)}</span>" for t in p["tech"]) + f'<span class="host">{esc(host)}</span>'
    arrow = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    rel = ' target="_blank" rel="noopener"' if ext else ""
    return f"""<a class="{cls}" href="{href}"{rel} data-tags="{' '.join(p['t'])}" data-text="{esc(text)}">
  {'<span class="badge-case">Case study</span>' if p.get('caseStudy') else ''}{('<span class="fun-badge">' + ICON_IMG + ' Game / fun</span>') if p.get('fun') else ''}
  <div class="{media}"><img src="{P}{p['img']}" alt="{esc(p.get('shot_alt') or (p['name'] + ' — ' + p['cat']))}" loading="lazy" decoding="async" width="640" height="400"></div>
  <div class="card-body"><div class="card-top"><span class="card-cat">{esc(p['cat'])}</span><span class="card-arrow">{arrow}</span></div>
  <h3>{esc(p['name'])}</h3><p>{esc(p['desc'])}</p><div class="chips">{chips}</div></div></a>"""

def home_slider_html(depth=0):
    ps = {p["name"]: p for p in project_list()}
    cards = "\n".join(project_card(ps[n], depth, slide=True) for n in FEATURED if n in ps)
    total = len(ps)
    cards += f"""
<a class="card slide" href="{pre(depth)}projects/" style="background:var(--ink);color:#fff;justify-content:center;border-color:var(--ink)"><div class="card-body" style="justify-content:center;text-align:center;align-items:center;gap:14px"><span class="card-cat" style="color:#b5b1a8">Full portfolio</span><h3 style="font-size:34px">Show all {total} projects</h3><p style="color:#b5b1a8">Filter by real estate, Laravel, WordPress, React and more — with search.</p><span class="btn btn-accent">Open projects page →</span></div></a>"""
    return f"""<div class="slider" data-slider>
  <div class="slider-track" tabindex="0" role="region" aria-label="Featured projects slider — use arrow keys to scroll">
{cards}
  </div>
  <div class="slider-bar">
    <div class="slider-dots" aria-hidden="true"></div>
    <div class="progress-line" aria-hidden="true"><i></i></div>
    <div class="slider-btns"><button class="sl-btn" type="button" data-prev aria-label="Previous projects">←</button><button class="sl-btn" type="button" data-next aria-label="Next projects">→</button></div>
  </div>
</div>
<div class="more-wrap"><a class="btn btn-ink shine" href="{pre(depth)}projects/">Show all {total} projects →</a></div>"""

def build_projects():
    ps = project_list()
    P = pre(1)
    cnt = lambda t: sum(1 for p in ps if t in p["t"])
    filters = [("all", "All", len(ps)), ("realestate", "Real estate", cnt("realestate")), ("php", "Laravel / PHP", cnt("php")),
               ("wordpress", "WordPress", cnt("wordpress")), ("js", "React / Angular / JS", cnt("js")), ("business", "Business & travel", cnt("business")), ("fun", "Games & fun", cnt("fun"))]
    fb = "".join(f'<button class="filter{" is-on" if k == "all" else ""}" type="button" data-filter="{k}">{ICON_IMG if k == "fun" else ""}{t} <sup>{n}</sup></button>' for k, t, n in filters)
    cards = "\n".join(project_card(p, 1) for p in ps)
    path = "projects/index.html"; u = url_of(path)
    title = "Projects & Portfolio — Real Estate Websites, Lead Platforms & Web Apps | Abdur Rauf"
    desc = f"All {len(ps)} projects by Abdur Rauf: Realtor websites, real estate lead platforms, Laravel and PHP apps, WordPress sites and React or Angular tools. Filter and search."
    jl = ld(ld_webpage(u, title, desc, "CollectionPage"),
            ld_breadcrumb([("Home", BASE), ("Projects", u)]),
            {"@type": "ItemList", "name": "Abdur Rauf projects", "numberOfItems": len(ps), "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": p["name"], "url": p["link"] if p["link"].startswith("http") else BASE + p["link"]} for i, p in enumerate(ps)]})
    main = f"""{crumbs([("Home", P + "index.html"), ("Projects", "")])}
<section class="page-hero solo">{aurora()}
  <div class="wrap"><div>
    <span class="kicker">Portfolio · {len(ps)} projects</span>
    <h1>Projects I've built,<br><span class="soft">all in one place.</span></h1>
    <p class="lede">Realtor websites, real estate lead platforms, Laravel and PHP applications, WordPress sites and React or Angular tools. Search or filter, then open any live site or case study.</p>
    <div class="hero-actions"><a class="btn btn-accent btn-lg shine" href="{P}contact.html">Start a similar project →</a><a class="btn btn-ghost btn-lg" href="{P}case-studies/">Read case studies</a></div>
  </div></div>
</section>
<section class="band tight" data-filter-root>
  <div class="toolbar">
    <div class="filters" role="group" aria-label="Filter projects" style="margin:0">{fb}</div>
    <label class="search"><span class="sr-only" style="position:absolute;left:-9999px">Search projects</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.500-3.500"/></svg><input type="search" data-search placeholder="Search by name, tech or topic…" aria-label="Search projects" /></label>
  </div>
  <p class="result-count" data-count aria-live="polite">{len(ps)} of {len(ps)} projects</p>
  <div class="grid" id="projects" style="margin-top:14px">
{cards}
  </div>
  <div class="empty" data-empty>No projects match that search. Try another keyword or <a href="{P}contact.html">tell me what you need built</a>.</div>
  {cta_band("Need something like this built?", "Send a short brief — I'll tell you honestly whether I'm the right fit and what it would take.", 1)}
</section>"""
    write(path, shell(path, 1, "projects", title, desc, main, jl))
    reg(path, "Projects", "Main", "0.9", "weekly")

# ------------------------------------------------------------------ service pages
def related_posts_for(svc_slug):
    return [p for p in POSTS if svc_slug in p["svc"]]

def build_service(s):
    path = f"services/{s['slug']}.html"; u = url_of(path); depth = 1; P = pre(1)
    toc = "".join(f'<li><a href="#{i}">{esc(h)}</a></li>' for i, h, _ in s["sections"]) + '<li><a href="#process">How it works</a></li><li><a href="#faq">FAQ</a></li>'
    secs = "".join(f'<h2 id="{i}">{esc(h)}</h2>{b}' for i, h, b in s["sections"])
    steps = "".join(f'<div class="pstep reveal"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in s["steps"])
    ticks = "".join(f"<li>{esc(b)}</li>" for b in s["bullets"])
    rel = svc_cards(s["related"], depth)
    posts = related_posts_for(s["slug"])
    posts_html = ""
    if posts:
        posts_html = '<h2 style="margin-top:56px;font-size:clamp(26px,3vw,38px);font-weight:750;letter-spacing:-.025em">Guides on this topic</h2><div class="post-grid" style="margin-top:20px">' + "".join(
            f'<a class="post reveal" href="{P}blog/{p["slug"]}.html"><span class="meta">{esc(p["tag"])} · {p["read"]}</span><h3>{esc(p["h1"])}</h3><p>{esc(p["excerpt"])}</p><span class="go">Read guide →</span></a>' for p in posts) + "</div>"
    svc_label = SVC_LABEL[s["slug"]]
    jl = ld(ld_webpage(u, s["title"], s["desc"]),
            ld_breadcrumb([("Home", BASE), ("Services", BASE + "services/"), (s["name"], u)]),
            {"@type": "Service", "@id": u + "#service", "name": s["h1"], "description": s["qa"], "url": u,
             "serviceType": s["name"], "provider": {"@type": "Person", "@id": PERSON_ID, "name": "Abdur Rauf", "url": BASE},
             "areaServed": [{"@type": "Country", "name": "United States"}], "availableLanguage": ["English", "Urdu"],
             "audience": {"@type": "Audience", "audienceType": "U.S. real estate agents, brokerages and investors"}},
            ld_faq(s["faqs"], u))
    main = f"""{crumbs([("Home", P + "index.html"), ("Services", P + "services/"), (s["name"], "")])}
<section class="page-hero">{aurora()}
  <div class="wrap">
    <div>
      <span class="kicker">Service · For U.S. Realtors</span>
      <h1>{esc(s['h1'])}</h1>
      <p class="lede">{esc(s['lede'])}</p>
      <div class="hero-actions">
        <a class="btn btn-accent btn-lg shine magnetic" href="{P}contact.html?service={q(svc_label)}">Get a free quote →</a>
        <a class="btn btn-ghost btn-lg" href="{P}pricing.html">See pricing</a>
      </div>
      <ul class="trust-row"><li>Houston Realtor supported</li><li>Overlaps U.S. hours</li><li>No lock-in contracts</li></ul>
    </div>
    <aside class="hero-card tilt" aria-label="What you get"><span class="tagline">{s['icon']} {esc(s['name'])}</span><h2>What you get</h2><ul class="ticks">{ticks}</ul></aside>
  </div>
</section>
<div class="band tight">
  <div class="layout">
    <div>
      <div class="qa"><b class="qa-h">Quick answer</b><p>{esc(s['qa'])}</p></div>
      <p class="updated">Updated {TODAY_HUMAN} · by Abdur Rauf, Rawalpindi, Pakistan</p>
      <article class="prose">{secs}</article>
      <h2 id="process" style="font-size:clamp(26px,3vw,38px);font-weight:750;letter-spacing:-.025em;margin:56px 0 20px;scroll-margin-top:90px">How it works</h2>
      <div class="process-row">{steps}</div>
      <h2 id="faq" style="font-size:clamp(26px,3vw,38px);font-weight:750;letter-spacing:-.025em;margin:56px 0 20px;scroll-margin-top:90px">Frequently asked questions</h2>
      {faq_html(s['faqs'])}
      <p class="note" style="margin-top:26px">{esc(COMMON_NOTE)}</p>
      {posts_html}
      <h2 style="margin:56px 0 20px;font-size:clamp(26px,3vw,38px);font-weight:750;letter-spacing:-.025em">Related services</h2>
      {rel}
    </div>
    <aside class="side">
      {lead_form('lead-' + s['slug'][:28], depth, svc_label, compact=True, heading='Get a free quote', sub='Describe your goal — I reply within one business day.', subject='Service enquiry: ' + s['name'])}
      <div class="side-card"><h3>On this page</h3><ul class="toc">{toc}</ul></div>
      <div class="side-card dark"><h3>$100 starter trial</h3><p>Try one month of support before committing. Scope agreed in writing first.</p><a class="btn btn-accent" href="{P}pricing.html#trial">See the trial →</a></div>
    </aside>
  </div>
  {cta_band(s['cta_h'], s['cta_p'], depth, svc_label)}
</div>"""
    write(path, shell(path, depth, "services", s["title"], s["desc"], main, jl))
    reg(path, s["name"], "Realtor services", "0.9", "monthly")

def build_services_index():
    path = "services/index.html"; u = url_of(path); P = pre(1)
    legacy = [
        ("real-estate-web-development", "Real estate web development", "Property marketplaces, listing pages, search and filtering, and buyer, seller and investor funnels."),
        ("real-estate-virtual-assistant", "Real estate virtual assistant", "Listing management, property descriptions, CRM hygiene, lead qualification and follow-up support."),
        ("gohighlevel-crm-automation", "GoHighLevel & CRM automation", "GoHighLevel setup, pipelines, funnels, SMS and email workflows and CRM customisation."),
        ("technical-seo-performance", "Technical SEO & performance", "Technical audits, schema markup, Core Web Vitals, indexing fixes and page-speed work."),
        ("laravel-php-development", "Laravel & PHP development", "Custom web applications, SaaS back ends, admin dashboards, REST APIs, authentication and database design."),
        ("wordpress-woocommerce-development", "WordPress & WooCommerce", "Custom themes and plugins, WooCommerce stores, migrations, speed work and ongoing maintenance."),
        ("react-angular-development", "React & Angular development", "Single-page applications, dashboards and component-based front ends with REST API integration."),
        ("website-maintenance-support", "Website maintenance & support", "Updates, backups, security, bug fixes and small improvements on an hourly or retainer basis."),
    ]
    lg = "".join(f'<a class="fcard reveal" href="{s}.html"><span class="num">{i+1:02d}</span><h3>{esc(t)}</h3><p>{esc(b)}</p><span class="go">Learn more →</span></a>' for i, (s, t, b) in enumerate(legacy))
    title = "Services — Real Estate Support, Realtor Websites, CRM, SEO & Web Development | Abdur Rauf"
    desc = "Services by Abdur Rauf: Realtor websites, MLS listing support, CRM follow-up, Facebook Marketplace, AI listing videos, lead generation, landing pages, SEO/AEO/GEO audits, cold email, social media, ISA support and web development."
    jl = ld(ld_webpage(u, title, desc, "CollectionPage"), ld_breadcrumb([("Home", BASE), ("Services", u)]),
            {"@type": "ItemList", "name": "Services", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": s["name"], "url": BASE + f"services/{s['slug']}.html"} for i, s in enumerate(SERVICES)] +
                [{"@type": "ListItem", "position": len(SERVICES) + i + 1, "name": t, "url": BASE + f"services/{s}.html"} for i, (s, t, b) in enumerate(legacy)]})
    main = f"""{crumbs([("Home", P + "index.html"), ("Services", "")])}
<section class="page-hero solo">{aurora()}
  <div class="wrap"><div>
    <span class="kicker">Services</span>
    <h1>Real estate support &amp; marketing,<br><span class="soft">plus full stack development.</span></h1>
    <p class="lede">{len(SERVICES)} services built for U.S. Realtors, brokerages and real estate teams — and eight development and operations services for everyone else. Delivered remotely, in overlap with U.S. business hours.</p>
    <div class="hero-actions"><a class="btn btn-accent btn-lg shine" href="{P}contact.html">Get a free quote →</a><a class="btn btn-ghost btn-lg" href="{P}pricing.html">See pricing</a></div>
  </div></div>
</section>
<section class="band tight">
  <div class="band-h"><span class="kicker">For U.S. Realtors</span><h2>{len(SERVICES)} ways I take work off your desk.</h2><p>Each page explains scope, process, boundaries and answers the questions agents ask first.</p></div>
  <div class="bento-re">{''.join(f'<a class="fcard reveal tilt" href="{s["slug"]}.html"><span class="ico">{s["icon"]}</span><h3>{esc(s["name"])}</h3><p>{esc(s["blurb"])}</p><span class="go">Learn more →</span></a>' for s in SERVICES)}</div>
</section>
<section class="band">
  <div class="band-h"><span class="kicker">Development &amp; operations</span><h2>Engineering for businesses of any kind.</h2></div>
  <div class="legacy-cards">{lg}</div>
  <div class="prose" style="margin-top:50px"><h2>How engagements work</h2>
  <ul><li><strong>Starter trial</strong> — one month for $100 so you can judge the fit</li><li><strong>Fixed price</strong> for clearly scoped projects — you know the number before work starts</li><li><strong>Hourly</strong> for maintenance, support and open-ended tasks</li><li><strong>Monthly retainer</strong> for continuous development or operations cover</li></ul>
  <p>See <a href="{P}pricing.html">pricing</a> for starting points.</p></div>
  {cta_band("Not sure which one you need?", "Describe the problem in plain language and I will tell you what it actually requires — even if that is less than you expected.", 1)}
</section>"""
    write(path, shell(path, 1, "services", title, desc, main, jl))
    reg(path, "Services", "Main", "0.9", "monthly")

# ------------------------------------------------------------------ blog
def svc_name(s):
    return NEWSVC[s]["name"] if s in NEWSVC else dict(LEGACY_SERVICES)[s]

def build_blog():
    P = pre(1)
    for p in POSTS:
        path = f"blog/{p['slug']}.html"; u = url_of(path)
        toc = "".join(f'<li><a href="#{m.group(1)}">{html.unescape(re.sub("<.*?>", "", m.group(2)))}</a></li>' for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', p["body"]))
        rel_posts = "".join(f'<a class="post reveal" href="{x}.html"><span class="meta">{esc(BLOG[x]["tag"])} · {BLOG[x]["read"]}</span><h3>{esc(BLOG[x]["h1"])}</h3><p>{esc(BLOG[x]["excerpt"])}</p><span class="go">Read →</span></a>' for x in p["related"])
        jl = ld(ld_webpage(u, p["title"], p["desc"], "WebPage"), ld_breadcrumb([("Home", BASE), ("Blog", BASE + "blog/"), (p["h1"], u)]),
                {"@type": "BlogPosting", "@id": u + "#article", "headline": p["h1"], "description": p["desc"], "image": OG_IMG, "datePublished": BLOG_DATE, "dateModified": TODAY,
                 "author": {"@type": "Person", "@id": PERSON_ID, "name": "Abdur Rauf", "url": BASE}, "publisher": {"@id": PERSON_ID},
                 "mainEntityOfPage": u, "inLanguage": "en", "articleSection": p["tag"], "about": "Real estate marketing for U.S. Realtors"},
                ld_faq(p["faqs"], u))
        label = SVC_LABEL.get(p["svc"][0], "")
        main = f"""{crumbs([("Home", P + "index.html"), ("Blog", P + "blog/"), (p["h1"], "")])}
<section class="page-hero solo">{aurora()}
  <div class="wrap"><div>
    <span class="kicker">{esc(p['tag'])} · {p['read']} read</span>
    <h1>{esc(p['h1'])}</h1>
    <div class="article-meta"><span>By Abdur Rauf</span><span>Published {BLOG_DATE}</span><span>Updated {TODAY_HUMAN}</span></div>
  </div></div>
</section>
<div class="band tight">
  <div class="layout">
    <div>
      <div class="qa"><b class="qa-h">Short answer</b><p>{esc(p['qa'])}</p></div>
      <article class="prose">{p['body']}</article>
      <h2 style="margin:56px 0 20px;font-size:clamp(26px,3vw,38px);font-weight:750;letter-spacing:-.025em">Frequently asked questions</h2>
      {faq_html(p['faqs'])}
      <div class="author-box"><img src="{P}assets/images/my-images/profile.webp" alt="Abdur Rauf" width="64" height="64" loading="lazy"><p><b>Abdur Rauf</b><br>Real estate support &amp; full stack developer in Rawalpindi, Pakistan. I support Houston Realtor Veronica Medellin and help U.S. agents with websites, CRM follow-up, listings, video and SEO. <a href="{P}about.html">About me →</a></p></div>
      <h2 style="margin:56px 0 20px;font-size:clamp(26px,3vw,38px);font-weight:750;letter-spacing:-.025em">Keep reading</h2>
      <div class="post-grid">{rel_posts}</div>
    </div>
    <aside class="side">
      {lead_form('lead-blog-' + p['slug'][:20], 1, label, compact=True, heading='Want this done for you?', sub='Tell me your goal — I reply within one business day.', subject='Blog enquiry: ' + p['h1'])}
      <div class="side-card"><h3>In this guide</h3><ul class="toc">{toc}</ul></div>
      <div class="side-card"><h3>Related services</h3><ul class="side-list">{''.join(f'<li><a href="{P}services/{s}.html">{esc(svc_name(s))}</a></li>' for s in p['svc'])}</ul></div>
    </aside>
  </div>
  {cta_band("Get a free website & SEO review", "Send your site address and I'll reply with the first three fixes I'd make — no obligation.", 1, "Free website audit")}
</div>"""
        write(path, shell(path, 1, "blog", p["title"] + " | Abdur Rauf", p["desc"], main, jl, og_type="article"))
        reg(path, p["h1"], "Guides", "0.8", "monthly")
    # index
    path = "blog/index.html"; u = url_of(path)
    title = "Real Estate Marketing Guides for Realtors — SEO, GEO, CRM & Outreach | Abdur Rauf"
    desc = "Practical guides for U.S. Realtors: real estate SEO, GEO and AEO, CRM follow-up cadences, Facebook Marketplace, cold email, virtual assistants and website features."
    first, rest = POSTS[0], POSTS[1:]
    card = lambda p, cls="": f'<a class="post reveal {cls}" href="{p["slug"]}.html"><span class="meta">{esc(p["tag"])} · {p["read"]} read</span><h3>{esc(p["h1"])}</h3><p>{esc(p["excerpt"])}</p><span class="go">Read guide →</span></a>'
    jl = ld(ld_webpage(u, title, desc, "CollectionPage"), ld_breadcrumb([("Home", BASE), ("Blog", u)]),
            {"@type": "Blog", "@id": u + "#blog", "name": "Real estate marketing guides", "url": u, "blogPost": [
                {"@type": "BlogPosting", "headline": p["h1"], "url": BASE + f"blog/{p['slug']}.html", "datePublished": BLOG_DATE} for p in POSTS]})
    main = f"""{crumbs([("Home", P + "index.html"), ("Blog", "")])}
<section class="page-hero solo">{aurora()}
  <div class="wrap"><div>
    <span class="kicker">Guides · {len(POSTS)} articles</span>
    <h1>Marketing guides<br><span class="soft">for U.S. Realtors.</span></h1>
    <p class="lede">Plain-English guides on real estate SEO, AI-search visibility (GEO and AEO), CRM follow-up, outreach and website design — written from hands-on work with U.S. agents.</p>
  </div></div>
</section>
<section class="band tight"><div class="post-grid">{card(first, 'feat')}{''.join(card(p) for p in rest)}</div>
{cta_band("Want these ideas applied to your business?", "Request a free audit and I'll show you where to start.", 1, "Free website audit")}</section>"""
    write(path, shell(path, 1, "blog", title, desc, main, jl))
    reg(path, "Blog", "Main", "0.8", "weekly")

# ------------------------------------------------------------------ case studies index + legacy pages
def build_case_index():
    path = "case-studies/index.html"; u = url_of(path); P = pre(1)
    cs = [("domestic-real-estate", "Domestic Real Estate", "Real estate marketplace", "A United States real estate marketplace built around listings, search and filtering, and separate journeys for buyers, sellers and investors — with lead capture wired into the follow-up workflow.", "https://domesticrealestate.us/", "assets/images/projects/domestic-real-estate-logo.webp"),
          ("omnireferral", "OmniReferral", "Laravel · Real estate leads", "Real estate buyer and seller lead engine with a four-step intake flow, ZIP-based routing and agent dashboard delivery.", "https://omnireferral.us", "assets/images/projects/omnireferral.webp"),
          ("iproply", "iProply", "Property marketplace", "Consumer property search platform with location, type, status and price filtering, listings and an agent directory. Built in core PHP.", "https://iproply.com", "assets/images/projects/iproply.webp")]
    title = "Case Studies — Real Estate & Laravel Projects | Abdur Rauf"
    desc = "Case studies of projects by Abdur Rauf: a US real estate marketplace, a Laravel referral platform and a property search engine. Problem, build and stack."
    cards = "".join(f'<a class="case reveal" href="{s}.html"><div class="case-img"><img src="{P}{img}" alt="{esc(n)} case study" loading="lazy"></div><div class="case-body"><span class="card-cat">{esc(k)}</span><h3>{esc(n)}</h3><p>{esc(b)}</p><span class="case-go">Read case study →</span></div></a>' for s, n, k, b, l, img in cs)
    jl = ld(ld_webpage(u, title, desc, "CollectionPage"), ld_breadcrumb([("Home", BASE), ("Case studies", u)]),
            {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c[1], "url": BASE + f"case-studies/{c[0]}.html"} for i, c in enumerate(cs)]})
    main = f"""{crumbs([("Home", P + "index.html"), ("Case studies", "")])}
<section class="page-hero solo">{aurora()}
  <div class="wrap"><div><span class="kicker">Case studies</span><h1>The reasoning<br><span class="soft">behind the builds.</span></h1>
  <p class="lede">Longer write-ups of projects where the interesting part was the problem, not the pixels — business context, what I actually built and the technology behind it.</p></div></div>
</section>
<section class="band tight"><div class="cases">{cards}</div>
<p class="re-note" style="margin-top:30px;color:var(--muted)">Shorter entries — client sites, internal tools and personal builds — are on the <a href="{P}projects/" style="color:var(--ink)">projects page</a>.</p>
{cta_band("Have a project with a similar shape?", "Send me the details and I will tell you honestly whether I am the right person for it.", 1)}</section>"""
    write(path, shell(path, 1, "projects", title, desc, main, jl))
    reg(path, "Case studies", "Main", "0.8", "monthly")

SIDE_RE = [("Realtor website design", "services/realtor-website-design.html"), ("CRM & lead follow-up", "services/real-estate-crm-follow-up.html"),
           ("Real estate SEO, AEO & GEO audit", "services/real-estate-seo-audit.html"), ("All projects", "projects/")]
SIDE_DEV = [("Laravel & PHP development", "services/laravel-php-development.html"), ("WordPress & WooCommerce", "services/wordpress-woocommerce-development.html"),
            ("Technical SEO & performance", "services/technical-seo-performance.html"), ("All projects", "projects/")]

def build_legacy():
    for slug, nm in LEGACY_SERVICES:
        path = f"services/{slug}.html"
        fs = LEGACY_FORM_SERVICE.get(slug, "Web or app development (Laravel, React, WordPress)")
        side = SIDE_RE if "real-estate" in slug or "gohighlevel" in slug else SIDE_DEV
        legacy_page("services__" + slug, path, "services", [("Services", "services/")], fs, [x for x in side if x[1] != path])
        reg(path, nm, "Development & ops", "0.8", "monthly")
    for slug, nm in [("domestic-real-estate", "Domestic Real Estate case study"), ("omnireferral", "OmniReferral case study"), ("iproply", "iProply case study")]:
        path = f"case-studies/{slug}.html"
        legacy_page("case-studies__" + slug, path, "projects", [("Case studies", "case-studies/")], "Realtor website design & management", SIDE_RE)
        reg(path, nm, "Case studies", "0.7", "monthly")
    legacy_page("hire-remote-developer", "hire-remote-developer.html", "about", [], "Job / hiring enquiry", [("Open roles & CV", "hire-me.html"), ("Projects", "projects/"), ("Pricing", "pricing.html"), ("About me", "about.html")])
    reg("hire-remote-developer.html", "Hire a remote developer", "Company", "0.8", "monthly")

def patch_home():
    """Keep the homepage projects slider in sync with projects.json (index.html is otherwise hand-edited)."""
    p = os.path.join(ROOT, "index.html")
    h = open(p, encoding="utf-8").read()
    new = home_slider_html(0)
    h2, n = re.subn(r'<div class="slider" data-slider>.*?<div class="more-wrap">.*?</div>', lambda m: new, h, count=1, flags=re.S)
    if n and h2 != h:
        open(p, "w", encoding="utf-8").write(h2)

if __name__ == "__main__":
    build_projects()
    for s in SERVICES: build_service(s)
    build_services_index()
    build_blog()
    build_case_index()
    build_legacy()
    X.build_all(PAGES, reg, home_slider_html, project_list)
    patch_home()
    print(len(WROTE), "files written")
