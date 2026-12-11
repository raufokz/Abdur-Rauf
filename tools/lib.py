# -*- coding: utf-8 -*-
"""Shared shell + components for the static site generator.
Run `python3 tools/build_site.py` from the repo root. Output is plain static HTML."""
import html, json, os, re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = "https://raufokz.github.io/Abdur-Rauf/"
TODAY = "2026-12-11"
TODAY_HUMAN = "December 2026"
GA = "G-RF2BMMG4GM"
FORM = "https://formspree.io/f/xaqzrjow"
EMAIL = "rauforakzai10@gmail.com"
PHONE = "+92 370 1913453"
WA = "https://wa.me/923701913453"
PERSON_ID = BASE + "#person"
OG_IMG = BASE + "assets/images/my-images/profile.webp"
VERONICA = "https://www.veronicasellshouston.com/"

esc = html.escape

def q(s):  # url-encode for wa.me text
    from urllib.parse import quote
    return quote(s, safe="")

def wa(text="Hi Abdur, I found your website and would like to discuss real estate support."):
    return f"{WA}?text={q(text)}"

WROTE = []
def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    WROTE.append(path)

def url_of(path):
    if path.endswith("index.html"):
        return BASE + path[: -len("index.html")]
    return BASE + path

def pre(depth):
    return "../" * depth

# ------------------------------------------------------------------ nav data
from data_services import SERVICES, BY_SLUG as NEWSVC

LEGACY_SERVICES = [
    ("real-estate-web-development", "Real estate web development"),
    ("real-estate-virtual-assistant", "Real estate virtual assistant"),
    ("gohighlevel-crm-automation", "GoHighLevel & CRM automation"),
    ("technical-seo-performance", "Technical SEO & performance"),
    ("laravel-php-development", "Laravel & PHP development"),
    ("wordpress-woocommerce-development", "WordPress & WooCommerce"),
    ("react-angular-development", "React & Angular"),
    ("website-maintenance-support", "Website maintenance & support"),
]

SERVICE_OPTIONS = [
    "Realtor website design & management", "MLS & listing management", "CRM setup & lead follow-up",
    "Facebook Marketplace marketing", "AI property listing videos", "Buyer & seller lead generation",
    "Real estate landing pages", "SEO / AEO / GEO audit", "Cold email outreach", "Social media marketing",
    "Remote ISA / inside sales", "Admin, data entry & database support", "Automation, email & SMS workflows", "Digital marketing & Meta Ads", "Team operations, hiring & onboarding", "Web or app development (Laravel, React, WordPress)",
    "1-month $100 starter trial", "Free website audit", "Job / hiring enquiry", "Something else",
]
SVC_LABEL = {
    "realtor-website-design": SERVICE_OPTIONS[0], "mls-listing-management": SERVICE_OPTIONS[1],
    "real-estate-crm-follow-up": SERVICE_OPTIONS[2], "facebook-marketplace-real-estate": SERVICE_OPTIONS[3],
    "ai-property-listing-videos": SERVICE_OPTIONS[4], "real-estate-lead-generation": SERVICE_OPTIONS[5],
    "real-estate-landing-pages": SERVICE_OPTIONS[6], "real-estate-seo-audit": SERVICE_OPTIONS[7],
    "real-estate-cold-email-outreach": SERVICE_OPTIONS[8], "real-estate-social-media-marketing": SERVICE_OPTIONS[9],
    "real-estate-isa-inside-sales": SERVICE_OPTIONS[10],
    "real-estate-admin-data-entry-support": SERVICE_OPTIONS[11], "real-estate-automation-workflows": SERVICE_OPTIONS[12],
    "real-estate-digital-marketing-meta-ads": SERVICE_OPTIONS[13], "real-estate-team-operations-hiring-support": SERVICE_OPTIONS[14],
}

# ------------------------------------------------------------------ JSON-LD helpers
def ld(*objs):
    data = {"@context": "https://schema.org", "@graph": list(objs)}
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=2, ensure_ascii=False) + "\n</script>"

def ld_breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

def ld_faq(faqs, url):
    return {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
        {"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in faqs]}

def ld_webpage(url, name, desc, kind="WebPage"):
    return {"@type": kind, "@id": url + "#webpage", "url": url, "name": name, "description": desc, "inLanguage": "en",
            "isPartOf": {"@id": BASE + "#website"}, "about": {"@id": PERSON_ID}, "dateModified": TODAY,
            "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMG}}

# ------------------------------------------------------------------ head
GTAG = f"""<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GA}');
</script>"""

def head(path, depth, title, desc, jsonld="", robots="index, follow, max-snippet:-1, max-image-preview:large", og_type="website", og_title=None, og_desc=None, extra=""):
    P = pre(depth)
    u = url_of(path)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{GTAG}
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}" />
<meta name="author" content="Abdur Rauf" />
<meta name="robots" content="{robots}" />
<meta name="theme-color" content="#fbfaf7" />
<link rel="canonical" href="{u}" />
<link rel="sitemap" type="application/xml" href="{BASE}sitemap.xml" />
<meta property="og:type" content="{og_type}" />
<meta property="og:site_name" content="Abdur Rauf" />
<meta property="og:locale" content="en_US" />
<meta property="og:url" content="{u}" />
<meta property="og:title" content="{esc(og_title or title)}" />
<meta property="og:description" content="{esc(og_desc or desc)}" />
<meta property="og:image" content="{OG_IMG}" />
<meta property="og:image:alt" content="Abdur Rauf, real estate support and full stack developer based in Rawalpindi, Pakistan" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{esc(og_title or title)}" />
<meta name="twitter:description" content="{esc(og_desc or desc)}" />
<meta name="twitter:image" content="{OG_IMG}" />
<link rel="icon" href="{P}assets/images/favicon.ico" type="image/x-icon" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Caveat:wght@600&display=swap" />
<link rel="stylesheet" href="{P}css/studio.css" />
<link rel="stylesheet" href="{P}css/pages.css" />
<link rel="stylesheet" href="{P}css/rt.css" />
<link rel="stylesheet" href="{P}css/fx.css" />
<link rel="stylesheet" href="{P}css/blocks.css" />
<script>document.documentElement.classList.add("js");</script>
{extra}
{jsonld}
</head>"""

# ------------------------------------------------------------------ nav / footer
WA_SVG = '<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C9 3 3.3 8.6 3.3 15.5c0 2.4.7 4.7 1.9 6.600L3 29l7.100-1.800a13 13 0 0 0 5.900 1.400c7 0 12.700-5.600 12.700-12.500S23 3 16 3Zm0 22.900c-1.900 0-3.700-.5-5.300-1.500l-.4-.2-4.200 1.100 1.100-4.100-.3-.4a10.400 10.400 0 0 1-1.600-5.500C5.300 9.700 10.700 5 16 5s10.700 4.700 10.700 10.500S21.900 25.900 16 25.900Zm5.900-7.800c-.3-.2-1.900-.9-2.200-1-.3-.1-.5-.2-.7.200l-1 1.200c-.2.200-.4.200-.7.100a8.500 8.500 0 0 1-4.200-3.700c-.3-.6.300-.5.900-1.700.1-.2 0-.4 0-.5l-1-2.300c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.6.100-.9.400-.3.400-1.200 1.100-1.200 2.800s1.200 3.200 1.400 3.500c.2.200 2.400 3.700 5.800 5.100 2.100.9 2.900.9 3.900.8.600-.1 1.900-.8 2.200-1.600.3-.8.300-1.400.2-1.600-.1-.1-.3-.2-.6-.4Z"/></svg>'

def nav_html(depth, active):
    P = pre(depth)
    items = [("home", "Home", P + "index.html"), ("projects", "Projects", P + "projects/"),
             ("realtors", "For Realtors", P + "for-realtors.html"), ("blog", "Blog", P + "blog/"),
             ("about", "About", P + "about.html"), ("contact", "Contact", P + "contact.html")]
    def link(k, t, h):
        cur = ' aria-current="page"' if k == active else ""
        return f'<a href="{h}" data-nav="{k}"{cur}>{t}</a>'
    parts = [link(*items[0])]
    # services mega menu
    mega = ['<h4>For U.S. Realtors</h4>'] + [f'<a href="{P}services/{s["slug"]}.html">{esc(s["name"])}</a>' for s in SERVICES]
    mega.append('<h4>Development &amp; operations</h4>')
    mega += [f'<a href="{P}services/{s}.html">{esc(n)}</a>' for s, n in LEGACY_SERVICES]
    mega.append(f'<a class="mega-all" href="{P}services/">See all services →</a>')
    parts.append(f'<div class="has-mega"><a href="{P}services/" data-nav="services" aria-haspopup="true">Services</a><div class="mega">{"".join(mega)}</div></div>')
    parts += [link(*i) for i in items[1:]]
    pill = "".join(parts)
    mob = [("Home", P + "index.html"), ("Services", P + "services/"), ("Projects", P + "projects/"), ("For Realtors", P + "for-realtors.html"),
           ("Blog", P + "blog/"), ("About", P + "about.html"), ("Pricing", P + "pricing.html"), ("Hire me", P + "hire-me.html"), ("Contact", P + "contact.html")]
    mobile = "".join(f'<a href="{h}">{t}</a>' for t, h in mob)
    mobile += '<div class="m-sub">' + "".join(f'<a href="{P}services/{s["slug"]}.html">{esc(s["name"])}</a>' for s in SERVICES[:6]) + '</div>'
    mobile += f'<a class="btn btn-accent btn-lg" style="font-size:18px;justify-content:center" href="{P}free-realtor-website-audit.html">Free realtor audit →</a>'
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="progress" id="progress" aria-hidden="true"></div>
<div class="grain" aria-hidden="true"></div>
<header class="nav" id="nav">
  <a class="nav-logo" href="{P}index.html" aria-label="Abdur Rauf, home"><span class="logo-mark"><img src="{P}assets/images/my-images/avatar-cartoon-96.webp" alt="" width="48" height="48"></span></a>
  <nav class="nav-pill" aria-label="Primary">{pill}</nav>
  <a class="mail-pill" href="{P}free-realtor-website-audit.html" data-track="click_nav_audit"><span class="mail-text">Free realtor audit</span><span class="mail-btn">Start →</span></a>
  <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="mobileNav" aria-label="Open menu"><span></span><span></span></button>
</header>
<nav class="mobile-nav" id="mobileNav" aria-label="Mobile">{mobile}</nav>"""

def footer_html(depth):
    P = pre(depth)
    svc = "".join(f'<a href="{P}services/{s["slug"]}.html">{esc(s["name"])}</a>' for s in SERVICES)
    comp = "".join(f'<a href="{P}{h}">{t}</a>' for t, h in [
        ("About", "about.html"), ("Projects", "projects/"), ("Case studies", "case-studies/"), ("Pricing", "pricing.html"),
        ("Hire me / open roles", "hire-me.html"), ("CV", "cv.html"), ("Contact", "contact.html"), ("Sitemap", "sitemap.html")])
    res = "".join(f'<a href="{P}{h}">{t}</a>' for t, h in [
        ("Free realtor website audit", "free-realtor-website-audit.html"), ("Free Realtor profile", "for/free-realtor-profile.html"), ("Realtor website demo", "realtor-website-demo.html"),
        ("For Houston Realtors", "for/houston-realtors.html"), ("For teams & brokerages", "for/real-estate-teams-brokerages.html"),
        ("For investors & wholesalers", "for/real-estate-investors-wholesalers.html"), ("For new agents", "for/new-realtors-solo-agents.html"),
        ("Real estate SEO checklist", "blog/real-estate-seo-checklist.html"), ("GEO & AEO for Realtors", "blog/geo-aeo-for-realtors.html")])
    return f"""<footer class="site-footer">
  <div class="sf-inner">
    <div class="sf-top">
      <div class="sf-brand">
        <a class="nav-logo" href="{P}index.html" aria-label="Abdur Rauf, home"><span class="logo-mark"><img src="{P}assets/images/my-images/avatar-cartoon-96.webp" alt="" width="48" height="48"></span></a>
        <p>Real estate support &amp; marketing for U.S. Realtors, plus full stack development, delivered remotely from Rawalpindi, Pakistan.</p>
        <form class="sf-news" data-news action="{FORM}" method="POST" aria-label="Request a free audit">
          <input type="hidden" name="_subject" value="Footer: free audit request" />
          <input type="email" name="email" placeholder="Your email for a free audit" autocomplete="email" aria-label="Your email" required />
          <button type="submit">Send</button>
        </form>
        <p class="sf-geo">{PHONE} · <a href="mailto:{EMAIL}">{EMAIL}</a><br>Rawalpindi, Punjab, Pakistan · <b id="clock" style="color:#d8d5cd;font-weight:500">--:--</b> PKT · overlaps U.S. hours</p>
      </div>
      <div class="sf-col"><h4>Realtor services</h4>{svc}<a href="{P}services/">All services →</a></div>
      <div class="sf-col"><h4>Company</h4>{comp}</div>
      <div class="sf-col"><h4>Resources</h4>{res}</div>
    </div>
    <div class="sf-bot">
      <span>© <span data-year>2026</span> Abdur Rauf · Real Estate Support &amp; Full Stack Developer</span>
      <span><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a href="https://www.linkedin.com/in/abdur-rauf-orakzai" target="_blank" rel="noopener">LinkedIn</a><a href="https://github.com/raufokz" target="_blank" rel="noopener">GitHub</a><a href="https://www.instagram.com/abdurrauf500/" target="_blank" rel="noopener">Instagram</a></span>
    </div>
  </div>
</footer>
<div class="toast" id="toast" role="status" aria-live="polite">Email copied ✓</div>
<a class="wa-float magnetic" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA_SVG}</a>
<div class="sticky-cta"><a href="{P}contact.html">Get a free quote</a><a href="{wa()}" target="_blank" rel="noopener">WhatsApp</a></div>"""

def shell(path, depth, active, title, desc, main, jsonld="", **kw):
    P = pre(depth)
    scripts = kw.pop("scripts", "")
    return head(path, depth, title, desc, jsonld, **kw) + f"""
<body data-nav="{active}">
{nav_html(depth, active)}
<main id="main" class="page">
{main}
</main>
{footer_html(depth)}
<script src="{P}js/ui.js" defer></script>
<script src="{P}js/fx.js" defer></script>
{scripts}
</body>
</html>
"""

# ------------------------------------------------------------------ components
def crumbs(items):
    lis = []
    for i, (t, h) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li aria-current="page">{esc(t)}</li>')
        else:
            lis.append(f'<li><a href="{h}">{esc(t)}</a></li>')
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{"".join(lis)}</ol></nav>'

def aurora():
    return '<div class="aurora" aria-hidden="true"><i></i><i></i><i></i></div><canvas class="fx-particles" data-particles aria-hidden="true"></canvas>'

def lead_form(fid, depth, service="", compact=False, heading="Get a free quote", sub="Tell me what you need, I reply within one business day.", subject="Website enquiry", button="Send my request →"):
    P = pre(depth)
    opts = '<option value="">Select a service…</option>' + "".join(
        f'<option value="{esc(o)}"{" selected" if o == service else ""}>{esc(o)}</option>' for o in SERVICE_OPTIONS)
    roles = '<option value="">I am a…</option>' + "".join(f'<option>{r}</option>' for r in [
        "U.S. Realtor / agent", "Brokerage / team leader", "Real estate investor / wholesaler", "Property manager", "Business owner", "Recruiter / employer", "Other"])
    budgets = '<option value="">Budget (optional)</option>' + "".join(f'<option>{b}</option>' for b in [
        "$100 trial month", "Under $300 / month", "$300 – $800 / month", "$800 – $2,000 / month", "$2,000+ / month", "One-off project", "Not sure yet"])
    cls = "lead-form compact" if compact else "lead-form"
    h = "h3" if compact else "h2"
    half = "" if compact else ""
    full = "" if compact else " full"
    return f"""<form class="{cls}" id="{fid}" data-lead-form action="{FORM}" method="POST" novalidate>
  <{h}>{esc(heading)}</{h}>
  <p class="sub">{esc(sub)}</p>
  <input type="hidden" name="_subject" value="{esc(subject)}" />
  <input type="hidden" name="_next" value="{BASE}thank-you.html" />
  <input type="hidden" name="form_id" value="{fid}" />
  <input type="hidden" name="page_url" value="" />
  <input type="hidden" name="utm_source" value="" /><input type="hidden" name="utm_medium" value="" /><input type="hidden" name="utm_campaign" value="" /><input type="hidden" name="utm_term" value="" /><input type="hidden" name="utm_content" value="" />
  <p class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="_gotcha" tabindex="-1" autocomplete="off" /></label></p>
  <label>Your name *<input name="name" required autocomplete="name" placeholder="Jane Doe" /></label>
  <label>Email *<input type="email" name="email" required autocomplete="email" inputmode="email" placeholder="jane@brokerage.com" /></label>
  <label>Phone / WhatsApp <small>(with country code)</small><input type="tel" name="phone" autocomplete="tel" inputmode="tel" placeholder="+1 713 555 0123" /></label>
  <label>I am a… *<select name="role" required>{roles}</select></label>
  <label class="full">What do you need? *<select name="service" required>{opts}</select></label>
  <label>Your website <small>(if any)</small><input name="website" autocomplete="url" inputmode="url" placeholder="yourname.com" /></label>
  <label>Monthly budget<select name="budget">{budgets}</select></label>
  <label class="full">Tell me about your goals *<textarea name="message" required rows="4" placeholder="E.g. I'm a Houston agent with 6 active listings and want help with follow-ups and listing videos…"></textarea></label>
  <label class="chk full"><input type="checkbox" name="consent" value="yes" required /><span>I agree that Abdur Rauf may contact me about this enquiry by email, phone or WhatsApp. I can opt out at any time.</span></label>
  <button class="btn btn-accent btn-lg full shine" type="submit">{esc(button)}</button>
  <p class="form-msg" role="status" aria-live="polite"></p>
  <p class="alt">Prefer chat? <a href="{wa()}" target="_blank" rel="noopener">WhatsApp {PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <div class="ok-panel"><div class="tick">✓</div><h3>Thanks, I’ve got your request.</h3><p>I’ll reply by email (or WhatsApp if you gave a number) within one business day. For anything urgent, message me directly.</p><a class="btn btn-wa" href="{wa('Hi Abdur, I just sent a request through your website.')}" target="_blank" rel="noopener">Say hi on WhatsApp</a></div>
</form>"""

def faq_html(faqs, cls="faq"):
    return f'<div class="{cls}">' + "".join(f'<details class="reveal"><summary>{esc(a)}</summary><p>{esc(b)}</p></details>' for a, b in faqs) + "</div>"

def cta_band(h, p, depth, svc="", primary=("Get a free quote", None)):
    P = pre(depth)
    href = P + "contact.html" + (f"?service={q(svc)}" if svc else "")
    return f"""<div class="cta-band reveal">
  <div><h2>{esc(h)}</h2><p>{esc(p)}</p></div>
  <div class="btn-row"><a class="btn btn-accent btn-lg shine" href="{href}">{esc(primary[0])} →</a><a class="btn btn-wa btn-lg" href="{wa()}" target="_blank" rel="noopener">WhatsApp</a></div>
</div>"""

def svc_cards(slugs, depth, extra_legacy=()):
    P = pre(depth)
    out = []
    for s in slugs:
        if s in NEWSVC:
            d = NEWSVC[s]
            out.append(f'<a class="fcard reveal" href="{P}services/{s}.html"><span class="ico">{d["icon"]}</span><h3>{esc(d["name"])}</h3><p>{esc(d["blurb"])}</p><span class="go">Learn more →</span></a>')
    return '<div class="cards">' + "".join(out) + "</div>"

def person_ref():
    return {"@id": PERSON_ID}
