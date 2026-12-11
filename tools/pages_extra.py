# -*- coding: utf-8 -*-
"""Hub, marketing and company pages: contact, pricing, audit, demo, for-realtors, niche pages, about, hire-me, sitemap."""
import html, json, os
from lib import *
from data_services import SERVICES, BY_SLUG as NEWSVC, COMMON_NOTE
from data_blog import POSTS
import blocks as B


TASKS = [
    ("Lead generation & prospect research", "real-estate-lead-generation", "Find and qualify buyers, sellers and investors"),
    ("Cold calling & buyer/seller lead follow-up", "real-estate-isa-inside-sales", "Calls and call-backs using your scripts"),
    ("Email & text follow-ups", "real-estate-crm-follow-up", "Plans that keep every lead warm"),
    ("Appointment setting", "real-estate-isa-inside-sales", "Calendar booked, hot leads handed off"),
    ("CRM management & pipeline organization", "real-estate-crm-follow-up", "Stages, tags, clean data"),
    ("Data entry & database management", "real-estate-admin-data-entry-support", "Accurate contacts and spreadsheets"),
    ("Property listing updates", "mls-listing-management", "Authorized MLS entries, price and status changes"),
    ("Websites & landing pages", "realtor-website-design", "Fast, lead-ready pages"),
    ("Facebook Marketplace & social media marketing", "facebook-marketplace-real-estate", "Consistent posting and promotion"),
    ("Property marketing & listing pages", "real-estate-landing-pages", "Single-property pages and promotion"),
    ("AI listing videos", "ai-property-listing-videos", "Reels and walk-through videos from your photos"),
    ("Automation, email & SMS workflows", "real-estate-automation-workflows", "Instant replies and drip sequences"),
    ("Digital marketing & Meta Ads", "real-estate-digital-marketing-meta-ads", "Ads, tracking and reporting"),
    ("Technical SEO, AEO & GEO", "real-estate-seo-audit", "Be found in Google and AI answers"),
    ("Team operations, hiring & onboarding", "real-estate-team-operations-hiring-support", "SOPs, interviews, onboarding"),
    ("General administrative support", "real-estate-admin-data-entry-support", "Inbox, calendar and the repeatable rest"),
]
def tasks_html(P, cls="task-grid"):
    return f'<ul class="{cls}">' + "".join(f'<li><span><a href="{P}services/{sl}.html">{esc(t)}</a><small>{esc(d)}</small></span></li>' for t, sl, d in TASKS) + "</ul>"

RT_GROUPS = [
    ("01", "📞", "Leads & sales", "var(--accent-soft)", [0, 1, 2, 3]),
    ("02", "🗂️", "CRM & operations", "var(--tile)", [4, 5, 15, 14]),
    ("03", "🏡", "Listings & content", "var(--mint)", [6, 9, 8, 10]),
    ("04", "⚙️", "Tech & growth", "var(--yellow)", [7, 11, 12, 13]),
]
RT_FLOW = [("Lead comes in", "Website form, ad, portal or referral."), ("Fast first reply", "Email and text sent within minutes."),
           ("Follow-up plan", "Calls, texts and emails on a schedule."), ("Appointment set", "Booked on your calendar with notes."), ("CRM updated", "Every step logged and easy to report.")]

def rt_section(P="", sec_id="tasks", avatar=True):
    """Redesigned 'For Realtors & teams' block: sticky intro + four grouped cards + lead-flow strip."""
    groups = ""
    for num, ico, title, bg, idx in RT_GROUPS:
        items = "".join(f'<li><a href="{P}services/{TASKS[i][1]}.html"><span>{esc(TASKS[i][0])}</span><i aria-hidden="true">→</i></a></li>' for i in idx)
        groups += f'<article class="rt-group reveal" style="--bg:{bg}"><header><span class="rt-num">{num}</span><span class="rt-ico" aria-hidden="true">{ico}</span><h3>{title}</h3></header><ul>{items}</ul></article>'
    flow = "".join(f'<li><span class="rt-dot">{i+1}</span><b>{esc(a)}</b><small>{esc(b)}</small></li>' for i, (a, b) in enumerate(RT_FLOW))
    av = f'<div class="rt-me"><img src="{P}assets/images/my-images/avatar-cartoon-96.webp" alt="" width="56" height="56" loading="lazy"><div><b>Abdur Rauf</b><span><i class="rt-live"></i> Supporting a Houston HomeSmart Realtor today</span></div></div>' if avatar else ""
    return f"""<section class="rt" id="{sec_id}" aria-labelledby="rt-h">
  <div class="rt-wrap">
    <div class="rt-grid">
      <aside class="rt-side">
        <span class="kicker">For Realtors &amp; teams</span>
        <h2 id="rt-h">Your to-do list,<br><span class="soft">handled remotely.</span></h2>
        <p>Lead generation, calling, follow-up, CRM, listings, websites, social, video, automation, ads, SEO and admin. Pick one task or hand over the whole routine.</p>
        <div class="rt-actions"><a class="btn btn-accent btn-lg shine" href="{P}pricing.html#trial">Start with a $100 trial →</a><a class="btn btn-ghost btn-lg" href="{P}for-realtors.html">All realtor services</a></div>
        {av}
      </aside>
      <div class="rt-groups">{groups}</div>
    </div>
    <div class="rt-flow reveal"><h3>How a lead moves through the system I run</h3><ol>{flow}</ol></div>
  </div>
</section>"""

H2 = 'style="font-size:clamp(26px,3vw,38px);font-weight:750;letter-spacing:-.025em;margin:0 0 20px"'

def hero(kicker, h1, lede, P, actions=None, soft=None, aside=""):
    a = actions or f'<a class="btn btn-accent btn-lg shine magnetic" href="{P}contact.html">Get a free quote →</a><a class="btn btn-wa btn-lg" href="{wa()}" target="_blank" rel="noopener">WhatsApp me</a>'
    return f"""<section class="page-hero{'' if aside else ' solo'}">{aurora()}
  <div class="wrap"><div>
    <span class="kicker">{kicker}</span>
    <h1>{h1}{'<br><span class="soft">' + soft + '</span>' if soft else ''}</h1>
    <p class="lede">{lede}</p>
    <div class="hero-actions">{a}</div>
  </div>{aside}</div>
</section>"""

def faq_ld_page(path, title, desc, faqs, name, depth_crumbs, kind="WebPage", extra=()):
    u = url_of(path)
    objs = [ld_webpage(u, title, desc, kind), ld_breadcrumb([("Home", BASE)] + [(a, BASE + b) for a, b in depth_crumbs] + [(name, u)])]
    objs += list(extra)
    if faqs: objs.append(ld_faq(faqs, u))
    return ld(*objs)

# ------------------------------------------------------------------ contact / thank-you
def contact():
    path = "contact.html"; P = ""
    title = "Contact Abdur Rauf | Free Quote for Realtor Websites, CRM, SEO & Development"
    desc = "Contact Abdur Rauf for realtor websites, CRM follow-up, listing support, SEO audits, cold email and web development. Free quote, reply within one business day. WhatsApp, email or form."
    faqs = [("How fast will you reply?", "I reply to every enquiry within one business day, usually sooner. For urgent matters, message me on WhatsApp."),
            ("What time zone do you work in?", "I am in Rawalpindi, Pakistan (PKT, UTC+5). I schedule work to overlap with U.S. Central and Eastern business hours."),
            ("Is the quote really free?", "Yes. I'll review what you send and reply with scope, timeline and price. There is no obligation to proceed."),
            ("Can I start with a small trial?", "Yes. The 1-month $100 starter trial lets you test the working relationship on a defined scope before committing further.")]
    main = f"""{crumbs([("Home", "index.html"), ("Contact", "")])}
{hero("Contact", "Let's talk about<br>your next project.", "Tell me what you need, a Realtor website, follow-up support, an SEO audit or a custom build. I reply within one business day with a clear next step.", P, actions=f'<a class="btn btn-wa btn-lg" href="{wa()}" target="_blank" rel="noopener">Chat on WhatsApp</a><a class="btn btn-ghost btn-lg" href="mailto:{EMAIL}">{EMAIL}</a>', aside='<aside class="hero-photo" data-confetti><img src="assets/images/my-images/about-4.webp" srcset="assets/images/my-images/about-4-400.webp 400w, assets/images/my-images/about-4.webp 720w" sizes="(max-width: 860px) 90vw, 440px" alt="Abdur Rauf in sunglasses by a turquoise lake" width="720" height="720" fetchpriority="high"><span class="hp-tag">Replies within one business day</span></aside>')}
<section class="band tight">
  <div class="contact-split">
    <div>
      <h2 {H2}>Fastest ways to reach me</h2>
      <div class="contact-info">
        <a class="cinfo" href="{wa()}" target="_blank" rel="noopener"><span class="i">💬</span><div><b>WhatsApp</b><span>{PHONE}, quickest reply</span></div></a>
        <a class="cinfo" href="mailto:{EMAIL}" data-track="click_email"><span class="i">✉️</span><div><b>Email</b><span>{EMAIL}</span></div></a>
        <a class="cinfo" href="tel:+923701913453" data-track="click_phone"><span class="i">📞</span><div><b>Phone</b><span>{PHONE}</span></div></a>
        <a class="cinfo" href="https://www.linkedin.com/in/abdur-rauf-orakzai" target="_blank" rel="noopener"><span class="i">in</span><div><b>LinkedIn</b><span>Abdur Rauf</span></div></a>
        <div class="cinfo" style="cursor:default"><span class="i">📍</span><div><b>Rawalpindi, Pakistan</b><span>PKT (UTC+5) · overlaps U.S. hours · <b id="clock2" style="display:inline;font:inherit"></b></span></div></div>
      </div>
      <div class="side-card" style="margin-top:22px"><h3>What happens next</h3>
        <ol class="ticks" style="list-style:none;padding:0"><li>I read your message and review your website, if you shared one.</li><li>I reply with questions or a proposed scope within one business day.</li><li>You approve a written scope and price before any work starts.</li></ol></div>
      <p class="note" style="margin-top:18px">{esc(COMMON_NOTE)}</p>
    </div>
    <div>{lead_form("lead-contact", 0, "", heading="Send me your request", sub="Takes about a minute. The more detail you give, the more useful my reply.", subject="Contact page enquiry")}</div>
  </div>
  <div style="margin-top:70px"><h2 {H2}>Before you write</h2>{faq_html(faqs)}</div>
</section>"""
    write(path, shell(path, 0, "contact", title, desc, main, faq_ld_page(path, title, desc, faqs, "Contact", [], "ContactPage")))

def thank_you():
    path = "thank-you.html"; P = ""
    title = "Thank you | I received your request | Abdur Rauf"
    main = f"""<section class="page-hero solo">{aurora()}
  <div class="wrap"><div>
    <span class="kicker">Request received</span>
    <h1>Thank you,<br><span class="soft">I've got your message.</span></h1>
    <p class="lede">I will reply by email, or on WhatsApp if you shared a number, within one business day. While you wait, these may help.</p>
    <div class="hero-actions"><a class="btn btn-wa btn-lg" href="{wa('Hi Abdur, I just sent a request through your website.')}" target="_blank" rel="noopener">Message me on WhatsApp</a><a class="btn btn-ghost btn-lg" href="projects/">Browse projects</a></div>
  </div></div>
</section>
<section class="band tight"><div class="cards">
<a class="fcard" href="free-realtor-website-audit.html"><span class="ico">🔍</span><h3>Free realtor website audit</h3><p>Send your site address for a short written review.</p><span class="go">Request →</span></a>
<a class="fcard" href="blog/real-estate-seo-checklist.html"><span class="ico">✅</span><h3>Real estate SEO checklist</h3><p>The fixes that matter most for a Realtor website.</p><span class="go">Read →</span></a>
<a class="fcard" href="pricing.html"><span class="ico">💵</span><h3>Pricing</h3><p>Starting points for websites, apps, support and retainers.</p><span class="go">See pricing →</span></a></div></section>
<script>try{{if(window.gtag)gtag('event','generate_lead',{{method:'formspree_redirect'}});}}catch(e){{}}</script>"""
    write(path, shell(path, 0, "contact", title, "Thank you for contacting Abdur Rauf.", main, "", robots="noindex, follow"))

# ------------------------------------------------------------------ pricing
def pricing():
    path = "pricing.html"; P = ""
    title = "Pricing | Realtor Support, Websites & Development | Abdur Rauf"
    desc = "Transparent starting prices: $100 one-month starter trial for U.S. Realtors, websites from $299, web apps from $799, support from $10 per hour and custom monthly retainers."
    faqs = [("What is the $100 starter trial?", "A one-month paid trial for U.S. Realtors and teams. We agree a defined scope in writing, for example follow-up support, listing updates or a website improvement list, so you can judge quality and communication before committing longer."),
            ("Are these final prices?", "No. They are starting points. Every project gets a written scope and a fixed number before work begins, so there are no surprise invoices."),
            ("How do I pay?", "Payment methods are agreed per engagement. Fixed projects use milestones; hourly and retainer work is billed against tracked hours."),
            ("Do you sign contracts or NDAs?", "Yes, I'm happy to sign a simple agreement or NDA. There is no long lock-in; retainers can be cancelled any month."),
            ("Do you guarantee leads or rankings?", "No. Nobody honestly can. I guarantee defined work, clear reporting and fast communication, results also depend on your market, budget and follow-up.")]
    main = f"""{crumbs([("Home", "index.html"), ("Pricing", "")])}
{hero("Pricing", "Honest pricing,<br>no surprises.", "Starting points for every engagement. You get a written scope and a fixed number before any work begins.", P, soft="Start with a $100 trial month.")}
<section class="band tight" id="trial">
  <div class="home-offer"><div><span class="kicker">Starter offer for U.S. Realtors</span><h2>1-month trial.<br>One defined scope.</h2><p>Test the working relationship first: follow-up support, listing updates, a website improvement list or an SEO review, agreed in writing, delivered in a month.</p><div class="hero-actions" style="margin-top:22px"><a class="btn btn-ink btn-lg shine" href="contact.html?service={q('1-month $100 starter trial')}">Claim the $100 trial →</a><a class="btn btn-wa btn-lg" href="{wa('Hi Abdur, I am interested in the $100 one-month trial.')}" target="_blank" rel="noopener">Ask on WhatsApp</a></div></div><div class="big-price">$100<br><small>one month · scoped in writing</small></div></div>
</section>
<section class="band">
  <div class="band-h"><span class="kicker">Engagement models</span><h2>Choose how we work.</h2><p>All prices are starting points in USD.</p></div>
  <div class="prices">
    <article class="price reveal"><h3>Website build</h3><p class="price-sub">Business sites, Realtor sites, landing pages, WordPress.</p><div class="amount"><small>from</small> $299 <small>fixed</small></div><ul class="ticks"><li>Scoped per project</li><li>Responsive, accessible build</li><li>On-page SEO foundations</li><li>Lead forms &amp; integrations</li><li>Hosting, DNS &amp; SSL setup</li><li>Two review rounds</li></ul><a class="btn btn-ghost" href="contact.html?service={q('Realtor website design & management')}">Get a quote</a></article>
    <article class="price hot reveal"><span class="hot-tag">Most requested</span><h3>Web application</h3><p class="price-sub">Custom Laravel, React or Angular apps and dashboards.</p><div class="amount"><small>from</small> $799 <small>fixed</small></div><ul class="ticks"><li>Milestone-based billing</li><li>Database design &amp; REST API</li><li>Authentication &amp; user roles</li><li>Admin panel included</li><li>Third-party integrations</li><li>30 days post-launch support</li></ul><a class="btn btn-accent" href="contact.html?service={q('Web or app development (Laravel, React, WordPress)')}">Discuss your build</a></article>
    <article class="price reveal"><h3>Ongoing support</h3><p class="price-sub">Maintenance, VA work, listings, CRM and SEO tasks.</p><div class="amount"><small>from</small> $10 <small>/ hour</small></div><ul class="ticks"><li>Billed against tracked hours</li><li>Bug fixes &amp; small features</li><li>Listing &amp; CRM support</li><li>Content &amp; data entry</li><li>SEO &amp; performance tasks</li><li>Flexible weekly hours</li></ul><a class="btn btn-ghost" href="contact.html?service={q('CRM setup & lead follow-up')}">Check availability</a></article>
    <article class="price reveal"><h3>Monthly retainer</h3><p class="price-sub">Continuous development or operations cover.</p><div class="amount">Custom <small>/ month</small></div><ul class="ticks"><li>Agreed hours, priority response</li><li>Reserved monthly capacity</li><li>Development plus operations</li><li>Monthly written reporting</li><li>Rolling, cancel any month</li></ul><a class="btn btn-ghost" href="contact.html">Talk retainer</a></article>
  </div>
  <div style="margin-top:70px"><h2 {H2}>Pricing questions</h2>{faq_html(faqs)}</div>
  {cta_band("Want an exact number?", "Send a short brief and I'll reply with a fixed quote, usually within one business day.", 0)}
</section>"""
    write(path, shell(path, 0, "pricing", title, desc, main, faq_ld_page(path, title, desc, faqs, "Pricing", [])))

# ------------------------------------------------------------------ audit
def audit():
    path = "free-realtor-website-audit.html"; P = ""
    title = "Free Realtor Website Audit | SEO, Speed, Lead Capture & AI Visibility | Abdur Rauf"
    desc = "Request a free audit of your Realtor website: SEO basics, mobile speed, lead capture, IDX/listing pages, Google Business Profile signals and AI-search (GEO/AEO) readiness."
    faqs = [("What is included in the free audit?", "A short written review of your homepage and key pages: title and meta tags, headings, mobile usability, page speed signals, lead forms and calls to action, local-SEO signals, structured data and AI-search readiness. You receive the first three fixes I would make."),
            ("Is it really free?", "Yes. There's no obligation and no sales pressure. If you'd like help implementing the fixes, I'll quote separately."),
            ("How long does it take?", "I aim to reply within two business days, depending on volume."),
            ("Do you need access to my site?", "No. I review the public site only. Implementation, if you want it, would need access later.")]
    checks = [("SEO basics", "Titles, meta descriptions, headings, internal links, indexing and sitemap."), ("Mobile & speed", "Layout on phones, image weight, Core Web Vitals signals."),
              ("Lead capture", "Forms, calls to action, click-to-call, WhatsApp or text options and follow-up path."), ("Local SEO", "Google Business Profile consistency, city and neighborhood pages."),
              ("Structured data", "Schema for Person, RealEstateAgent, LocalBusiness, FAQ and listings where relevant."), ("AI-search readiness", "Whether answer engines can quote you clearly: direct answers, entities, FAQs.")]
    main = f"""{crumbs([("Home", "index.html"), ("Free audit", "")])}
<section class="page-hero">{aurora()}
  <div class="wrap">
    <div><span class="kicker">Free · No obligation</span><h1>Free Realtor website audit.</h1>
    <p class="lede">Send your website address and I'll reply with the first three fixes I would make to get you more enquiries, covering SEO, speed, lead capture and visibility in AI search.</p>
    <ul class="trust-row"><li>Written review</li><li>Plain English</li><li>Reply in about 2 business days</li></ul></div>
    {lead_form("lead-audit", 0, "Free website audit", compact=True, heading="Request your free audit", sub="Share your site and your biggest goal.", subject="Free website audit request", button="Request free audit →")}
  </div>
</section>
<section class="band tight"><div class="band-h"><span class="kicker">What I check</span><h2>Six areas that decide whether your site brings in leads.</h2></div>
<div class="cards">{''.join(f'<div class="fcard reveal"><span class="num">{i+1:02d}</span><h3>{esc(t)}</h3><p>{esc(b)}</p></div>' for i, (t, b) in enumerate(checks))}</div>
<div style="margin-top:70px"><h2 {H2}>Audit FAQ</h2>{faq_html(faqs)}</div>
<p class="note" style="margin-top:24px">{esc(COMMON_NOTE)}</p>
{cta_band("Prefer to talk first?", "Message me on WhatsApp with your website address and I'll take a look.", 0, "Free website audit")}</section>"""
    write(path, shell(path, 0, "contact", title, desc, main, faq_ld_page(path, title, desc, faqs, "Free audit", [])))

# ------------------------------------------------------------------ realtor demo
DEMO_PROPS = [
    ("home-1", "Modern family home", "Sample, Katy, TX", 485000, 4, 3, 2650, "sale", "New"),
    ("home-2", "Brick colonial with pool", "Sample, Sugar Land, TX", 625000, 5, 4, 3400, "sale", "Open house"),
    ("home-3", "Craftsman bungalow", "Sample, The Heights, Houston", 395000, 3, 2, 1850, "sale", "Pending"),
    ("home-4", "Contemporary townhome", "Sample, Midtown, Houston", 2450, 2, 2, 1320, "rent", "For rent"),
]
def demo():
    path = "realtor-website-demo.html"; P = ""
    title = "Realtor Website Demo | Interactive Sample with Search, Listings & Lead Capture | Abdur Rauf"
    desc = "Try an interactive sample Realtor website: property search, filters, favorites, mortgage calculator, neighborhood cards and lead capture, the features I build for U.S. agents."
    cards = ""
    for img, name, loc, price, bd, ba, sf, kind, badge in DEMO_PROPS:
        bcls = "open" if badge == "Open house" else ("pending" if badge == "Pending" else "")
        ptxt = f"${price:,}" + ("/mo" if kind == "rent" else "")
        cards += f"""<article class="pc reveal" data-kind="{kind}" data-price="{price}" data-beds="{bd}" data-name="{esc(name.lower())} {esc(loc.lower())}">
  <div class="pc-img"><img src="assets/images/demo/{img}.webp" alt="AI-generated sample image: {esc(name)}" loading="lazy" width="640" height="480"><span class="pc-badge {bcls}">{badge}</span><button class="pc-heart" type="button" aria-label="Save {esc(name)}" aria-pressed="false">♡</button><span class="pc-price">{ptxt}</span></div>
  <div class="pc-body"><h4>{esc(name)}</h4><p>{esc(loc)}</p><div class="pc-meta"><span>{bd} bd</span><span>{ba} ba</span><span>{sf:,} sqft</span></div>
  <div class="pc-actions"><label><input type="checkbox" class="cmp"> Compare</label><button type="button" class="tour">Request a tour</button></div></div></article>"""
    feats = [("Instant property search", "Autocomplete for city and neighborhood, with filters for price, beds and type."), ("Favorites & compare", "Visitors save homes and compare side by side, more engaged leads."),
             ("Mortgage calculator", "A useful tool that keeps buyers on your page and shows you're helpful."), ("Tour & contact capture", "Every listing has a tour request that routes into your CRM."),
             ("Neighborhood guides", "Hyper-local content that supports SEO and AI-search visibility."), ("Fast and mobile-first", "Optimised images, clean code and sticky call-to-action on phones.")]
    script = """<script>
(function(){
  var $=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
  var cards=$$('.pc'),kind='sale',q='',fav=0;
  var chips=$$('.dm-chips button'),tabs=$$('.dm-tabs button'),inp=$('#dmQ'),sel=$('#dmBeds'),cnt=$('#dmCount');
  function render(){var n=0,beds=+sel.value||0;cards.forEach(function(c){var ok=c.dataset.kind===kind&&(!beds||+c.dataset.beds>=beds)&&(!q||c.dataset.name.indexOf(q)>-1);c.style.display=ok?'':'none';if(ok)n++;});cnt.textContent=n+' sample home'+(n===1?'':'s');$('#dmEmpty').style.display=n?'none':'block';}
  tabs.forEach(function(t){t.addEventListener('click',function(){tabs.forEach(function(x){x.classList.remove('on')});t.classList.add('on');kind=t.dataset.k;render();});});
  inp.addEventListener('input',function(){q=inp.value.trim().toLowerCase();render();});
  sel.addEventListener('change',render);
  $('#dmGo').addEventListener('click',function(){render();$('#dmGrid').scrollIntoView({behavior:'smooth',block:'start'});});
  $$('.pc-heart').forEach(function(h){h.addEventListener('click',function(){var on=h.classList.toggle('on');h.textContent=on?'♥':'♡';h.setAttribute('aria-pressed',on);fav+=on?1:-1;$('#favN').textContent=fav;});});
  var cmp=$('.compare-bar');
  $$('.cmp').forEach(function(c){c.addEventListener('change',function(){var k=$$('.cmp:checked');if(k.length>3){c.checked=false;return;}cmp.classList.toggle('show',k.length>0);$('#cmpN').textContent=k.length;});});
  var m=$('#dmModal');
  $$('.tour').forEach(function(b){b.addEventListener('click',function(){m.classList.add('open');$('#tourFor').textContent=b.closest('.pc').querySelector('h4').textContent;});});
  $$('[data-close]').forEach(function(b){b.addEventListener('click',function(){m.classList.remove('open')});});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')m.classList.remove('open')});
  var pr=$('#cPrice'),dn=$('#cDown'),rt=$('#cRate'),yr=$('#cYears');
  function calc(){var P=+pr.value,D=+dn.value/100,r=+rt.value/100/12,n=+yr.value*12,L=P*(1-D);var pay=r?L*r/(1-Math.pow(1+r,-n)):L/n;
    $('#vPrice').textContent='$'+P.toLocaleString();$('#vDown').textContent=dn.value+'%';$('#vRate').textContent=(+rt.value).toFixed(2)+'%';$('#vYears').textContent=yr.value+' yrs';$('#cOut').textContent='$'+Math.round(pay).toLocaleString();}
  [pr,dn,rt,yr].forEach(function(e){e.addEventListener('input',calc)});calc();render();
})();
</script>"""
    main = f"""{crumbs([("Home", "index.html"), ("Realtor website demo", "")])}
{hero("Interactive demo", "A Realtor website<br>you can actually try.", "This sample shows the kind of search, listing and lead-capture experience I build for U.S. agents. Click around, search, save homes, compare and use the calculator.", P, actions=f'<a class="btn btn-accent btn-lg shine" href="contact.html?service={q("Realtor website design & management")}">Build mine →</a><a class="btn btn-ghost btn-lg" href="{VERONICA}" target="_blank" rel="noopener">See a live client site ↗</a>')}
<section class="band tight">
  <p class="note" style="margin-bottom:18px"><b>Sample content.</b> The homes, prices and photos below are fictional and the photos are AI-generated. This page demonstrates features, not real listings.</p>
  <div class="demo-frame">
    <div class="demo-bar"><span style="display:flex;gap:6px"><i style="width:11px;height:11px;border-radius:50%;background:#ff5f57"></i><i style="width:11px;height:11px;border-radius:50%;background:#febc2e"></i><i style="width:11px;height:11px;border-radius:50%;background:#28c840"></i></span><span class="url">https://your-realtor-site.com, sample</span></div>
    <div class="dm-hero"><img src="assets/images/demo/hero-skyline.webp" alt="AI-generated sample skyline image" width="1600" height="900" fetchpriority="high">
      <div><h3>Find your place in Houston.</h3><p>Search sample homes, save favorites and book a tour in seconds.</p>
      <div class="dm-search"><div class="dm-tabs" role="tablist"><button type="button" class="on" data-k="sale" role="tab">Buy</button><button type="button" data-k="rent" role="tab">Rent</button></div>
        <div class="dm-fields"><label><span class="sr-only" style="position:absolute;left:-9999px">City or neighborhood</span><input id="dmQ" type="search" placeholder="City or neighborhood (try Katy)" autocomplete="off"></label>
        <label><span class="sr-only" style="position:absolute;left:-9999px">Bedrooms</span><select id="dmBeds"><option value="0">Any beds</option><option value="2">2+ beds</option><option value="3">3+ beds</option><option value="4">4+ beds</option></select></label>
        <label><span class="sr-only" style="position:absolute;left:-9999px">Type</span><select><option>Any type</option><option>House</option><option>Townhome</option></select></label>
        <label><span class="sr-only" style="position:absolute;left:-9999px">Price</span><select><option>Any price</option><option>Under $500k</option><option>$500k+</option></select></label>
        <button class="btn btn-accent" id="dmGo" type="button">Search</button></div></div></div></div>
    <div class="dm-body" id="dmGrid">
      <div class="dm-head"><h3>Featured sample homes</h3><span id="dmCount" class="result-count" aria-live="polite"></span></div>
      <div class="dm-grid">{cards}</div>
      <div class="empty" id="dmEmpty" style="display:none">No sample homes match. Clear the search to see all.</div>
      <div class="compare-bar"><span>Comparing <b id="cmpN">0</b> homes · Saved <b id="favN">0</b></span><a class="btn btn-accent" href="contact.html">Like it? Let's build yours →</a></div>
      <div class="dm-split">
        <div class="agent-card"><div class="av">🏡</div><div><h4>Your name, your brand</h4><p>A sample agent profile block with credentials, service areas and a direct way to book a call.</p><div class="badges"><span>Licensed agent</span><span>Houston, TX</span><span>Buyer &amp; seller</span></div></div></div>
        <div class="calc"><h4>Mortgage calculator</h4>
          <label>Home price <b id="vPrice"></b><input id="cPrice" type="range" min="100000" max="1500000" step="5000" value="485000"></label>
          <label>Down payment <b id="vDown"></b><input id="cDown" type="range" min="3" max="50" step="1" value="20"></label>
          <label>Interest rate <b id="vRate"></b><input id="cRate" type="range" min="2" max="10" step="0.125" value="6.5"></label>
          <label>Term <b id="vYears"></b><input id="cYears" type="range" min="10" max="30" step="5" value="30"></label>
          <div class="out"><span>Estimated principal &amp; interest / month</span><b id="cOut"></b><span>Illustration only, excludes taxes, insurance and fees.</span></div></div>
      </div>
    </div>
  </div>
  <div class="modal" id="dmModal" role="dialog" aria-modal="true" aria-label="Request a tour"><div class="modal-box"><button class="modal-x" data-close type="button" aria-label="Close">×</button><div class="mb"><h3 style="font:700 26px var(--display);margin:0 0 6px">Request a tour</h3><p style="color:var(--muted);margin:0 0 16px">Sample for <b id="tourFor"></b>. On a real site this form would go straight to your CRM and phone.</p><a class="btn btn-accent" href="contact.html">Want this on your site? Contact me →</a></div></div></div>
</section>
<section class="band"><div class="band-h"><span class="kicker">What's inside</span><h2>Features that turn visitors into leads.</h2></div>
<div class="cards">{''.join(f'<div class="fcard reveal"><span class="num">{i+1:02d}</span><h3>{esc(t)}</h3><p>{esc(b)}</p></div>' for i, (t, b) in enumerate(feats))}</div>
{cta_band("Want a site like this for your business?", "I build and manage Realtor websites with IDX / MLS search, lead capture and local SEO. Tell me about your market.", 0, "Realtor website design & management")}</section>"""
    jl = ld(ld_webpage(url_of(path), title, desc), ld_breadcrumb([("Home", BASE), ("Realtor website demo", url_of(path))]))
    write(path, shell(path, 0, "realtors", title, desc, main, jl, scripts=script))

# ------------------------------------------------------------------ for realtors hub
def for_realtors():
    path = "for-realtors.html"; P = ""
    title = "Real Estate Support & Marketing for U.S. Realtors | Websites, CRM, Leads, SEO | Abdur Rauf"
    desc = "Remote support for U.S. Realtors, teams and investors: websites, MLS listing support, CRM follow-up, Facebook Marketplace, AI listing videos, lead generation, SEO/GEO and cold email. $100 trial month."
    faqs = [("What does a remote real estate assistant do?", "A remote real estate assistant handles repeatable operational work, listing entry, CRM updates, lead follow-up, content, scheduling and marketing tasks, so the agent spends more time with clients."),
            ("Do you work with U.S. time zones?", "Yes. I work from Pakistan and overlap with U.S. Central and Eastern business hours for calls and messages."),
            ("Who have you worked with?", "I support Houston Realtor Veronica Medellin of HomeSmart, and I've built lead-selling and email outreach for Domestic Real Estate."),
            ("Can I start small?", "Yes. The one-month $100 trial lets you try a defined scope first."),
            ("Do you guarantee leads or rankings?", "No. I deliver defined work and transparent reporting. Results depend on your market, budget and follow-up.")]
    steps = [("Free audit or call", "Share your site and goals. I review what you have."), ("Scope & trial", "We agree a clear month-one scope for $100."), ("Execute", "I deliver in your tools, CRM, site, social, email."), ("Report & improve", "Written updates, then we scale what works.")]
    main = f"""<section class="re-hero"><div class="band"><span class="kicker" style="background:rgba(255,255,255,.12);color:#fff;border-color:rgba(255,255,255,.3)">For U.S. Realtors, teams &amp; investors</span>
<h1 style="margin-top:18px">Your remote real estate<br><span class="soft">marketing &amp; operations partner.</span></h1>
<p class="lead">Websites, CRM follow-up, listings, AI videos, lead generation and SEO, handled by one developer who also understands real estate sales. Supporting a Houston HomeSmart agent today.</p>
<div class="hero-actions"><a class="btn btn-accent btn-lg shine" href="free-realtor-website-audit.html">Get a free audit →</a><a class="btn btn-ghost btn-lg" href="pricing.html#trial">$100 trial month</a><a class="btn btn-wa btn-lg" href="{wa()}" target="_blank" rel="noopener">WhatsApp</a></div>
<div class="re-float"><a href="services/realtor-website-design.html">Websites</a><a href="services/real-estate-crm-follow-up.html">CRM follow-up</a><a href="services/mls-listing-management.html">MLS listings</a><a href="services/ai-property-listing-videos.html">AI videos</a><a href="services/real-estate-seo-audit.html">SEO · GEO · AEO</a><a href="services/real-estate-cold-email-outreach.html">Cold email</a></div></div></section>
<section class="band"><div class="band-h"><span class="kicker">Services</span><h2>{len(SERVICES)} ways to take work off your desk.</h2></div>
<div class="bento-re">{''.join(f'<a class="fcard reveal tilt" href="services/{s["slug"]}.html"><span class="ico">{s["icon"]}</span><h3>{esc(s["name"])}</h3><p>{esc(s["blurb"])}</p><span class="go">Learn more →</span></a>' for s in SERVICES)}</div></section>
{rt_section("")}
{B.blk_demo("")}
{B.blk_asks("")}
<section class="band tight"><div class="band-h"><span class="kicker">Find your fit</span><h2>Pages for your kind of business.</h2></div>
<div class="cards"><a class="fcard reveal" href="for/houston-realtors.html"><span class="ico">🤠</span><h3>Houston Realtors</h3><p>Local website, SEO and follow-up support from someone already working with a Houston agent.</p><span class="go">Open →</span></a>
<a class="fcard reveal" href="for/real-estate-teams-brokerages.html"><span class="ico">🏢</span><h3>Teams &amp; brokerages</h3><p>Shared operations, ISA cover and consistent systems.</p><span class="go">Open →</span></a>
<a class="fcard reveal" href="for/real-estate-investors-wholesalers.html"><span class="ico">📈</span><h3>Investors &amp; wholesalers</h3><p>Deal-flow outreach, cold email, landing pages and follow-up.</p><span class="go">Open →</span></a>
<a class="fcard reveal" href="for/new-realtors-solo-agents.html"><span class="ico">🌱</span><h3>New &amp; solo agents</h3><p>An affordable first system: site, CRM, content and follow-up.</p><span class="go">Open →</span></a>
<a class="fcard reveal" href="for/free-realtor-profile.html"><span class="ico">🎁</span><h3>Free Realtor profile</h3><p>Get listed free on Domestic Real Estate, plus a free listing promotion.</p><span class="go">Open →</span></a></div></section>
<section class="band"><div class="band-h"><span class="kicker">How it works</span><h2>Simple, written, low-risk.</h2></div><div class="process-row">{''.join(f'<div class="pstep reveal"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in steps)}</div>
<div class="proof" style="margin-top:34px"><div><b>Houston, TX</b><span>HomeSmart Realtor supported</span></div><div><b>$100</b><span>one-month starter trial</span></div><div><b>US hours</b><span>overlap from Pakistan</span></div><div><b>No lock-in</b><span>cancel any month</span></div></div></section>
<section class="band tight"><div class="contact-split"><div><span class="kicker">See it live</span><h2 {H2}>Reference &amp; demo</h2><a class="shot-fig reveal" href="{VERONICA}" target="_blank" rel="noopener"><img src="assets/images/projects/shots/veronica-medellin.webp" alt="Homepage of veronicasellshouston.com, bilingual Houston Realtor with HomeSmart" width="790" height="562" loading="lazy"><figcaption><b>Live client site</b> · veronicasellshouston.com, Houston Realtor website I support ↗</figcaption></a><div class="contact-info">
<a class="cinfo" href="{VERONICA}" target="_blank" rel="noopener"><span class="i">🏠</span><div><b>veronicasellshouston.com</b><span>Houston Realtor site I support</span></div></a>
<a class="cinfo" href="realtor-website-demo.html"><span class="i">🧪</span><div><b>Interactive website demo</b><span>Try search, favorites &amp; calculator</span></div></a>
<a class="cinfo" href="case-studies/domestic-real-estate.html"><span class="ico i">📖</span><div><b>Domestic Real Estate case study</b><span>Marketplace + lead-selling emails</span></div></a></div></div>
{lead_form("lead-realtors", 0, "1-month $100 starter trial", heading="Start with the $100 trial", sub="Tell me about your business and priorities.", subject="For Realtors page enquiry")}</div>
<div style="margin-top:70px"><h2 {H2}>Realtor FAQ</h2>{faq_html(faqs)}</div>
<h2 {H2.replace('margin:0 0 20px','margin:60px 0 20px')}>Latest guides</h2><div class="post-grid">{''.join(f'<a class="post reveal" href="blog/{p["slug"]}.html"><span class="meta">{esc(p["tag"])} · {p["read"]}</span><h3>{esc(p["h1"])}</h3><p>{esc(p["excerpt"])}</p><span class="go">Read →</span></a>' for p in POSTS[:3])}</div></section>"""
    jl = faq_ld_page(path, title, desc, faqs, "For Realtors", [], "WebPage", extra=[{
        "@type": "ProfessionalService", "@id": BASE + "for-realtors.html#service", "name": "Abdur Rauf, Real Estate Support & Marketing", "url": url_of(path),
        "provider": {"@id": PERSON_ID}, "areaServed": {"@type": "Country", "name": "United States"}, "email": EMAIL, "telephone": PHONE,
        "knowsAbout": ["Real estate websites", "CRM follow-up", "MLS listing management", "Real estate SEO", "Generative engine optimization", "Cold email outreach"]}])
    write(path, shell(path, 0, "realtors", title, desc, main, jl))

# ------------------------------------------------------------------ niche pages
NICHES = [
    dict(slug="houston-realtors", name="Houston Realtors", title="Remote Support for Houston Realtors, Websites, Follow-Up & Local SEO | Abdur Rauf",
         desc="Website, local SEO, CRM follow-up and listing support for Houston, Katy, Sugar Land, Cypress and The Woodlands Realtors, from a developer already supporting a HomeSmart Houston agent.",
         h1="Support built for Houston Realtors.", kicker="Houston, TX",
         lede="I currently support Houston Realtor Veronica Medellin (HomeSmart). I know what a Houston agent needs, a fast local website, strong neighborhood pages and follow-up that doesn't drop leads.",
         qa="Houston Realtors can hire a remote assistant for website management, neighborhood-focused local SEO, CRM follow-up and listing marketing. Abdur Rauf currently supports a HomeSmart Houston Realtor and works U.S. Central-time overlap hours.",
         points=[("Neighborhood & suburb pages", "Pages for areas such as Katy, Sugar Land, Cypress, The Woodlands, The Heights, Pearland and Midtown, written for how people actually search."),
                 ("Google Business Profile & local SEO", "Consistent name, address and phone, service areas, reviews workflow and local schema."),
                 ("Fast lead follow-up", "A documented cadence across text, email and calls so new inquiries get a response quickly."),
                 ("Listing marketing", "Listing pages, Facebook Marketplace posts and AI-assisted property videos."), ("Central-time overlap", "Calls and messages inside your business day, working from Pakistan."), ("Live reference", f"See the website work on veronicasellshouston.com.")],
         svc=["realtor-website-design", "real-estate-seo-audit", "real-estate-crm-follow-up", "ai-property-listing-videos"], post="geo-aeo-for-realtors",
         faqs=[("Do you only work with Houston agents?", "No, I support U.S. Realtors nationwide, but I currently work with a Houston agent and know the market's search patterns."), ("Can you build neighborhood pages?", "Yes. I write and build local pages with schema and internal links so each neighborhood can rank and be cited."), ("Which hours do you cover?", "I overlap with U.S. Central business hours for calls and quick replies.")]),
    dict(slug="real-estate-teams-brokerages", name="Teams & Brokerages", title="Operations Support for Real Estate Teams & Brokerages | Abdur Rauf",
         desc="ISA cover, CRM hygiene, listing coordination, website management and reporting for real estate teams and brokerages. Remote, documented and affordable.",
         h1="Consistent operations for real estate teams.", kicker="Teams & brokerages",
         lede="Teams grow faster when the repeatable work is documented and covered. I provide ISA support, CRM hygiene, listing coordination and web upkeep with written reporting.",
         qa="Real estate teams and brokerages can outsource ISA calling, CRM hygiene, listing coordination, website updates and reporting to a remote assistant. This keeps agents selling and makes lead handling consistent across the team.",
         points=[("ISA & inside sales", "Outbound calls, text and email follow-up, lead qualification and appointment setting."), ("CRM hygiene & pipelines", "Tags, stages, smart lists, duplicate cleanup and automation."), ("Listing coordination", "Consistent listing data across MLS, site and social."),
                 ("Website management", "Team pages, agent profiles, IDX search and landing pages."), ("Weekly reporting", "Written updates on activity and open items."), ("Scales with you", "Add hours or services month to month; no long lock-in.")],
         svc=["real-estate-isa-inside-sales", "real-estate-crm-follow-up", "mls-listing-management", "realtor-website-design"], post="speed-to-lead-follow-up-cadence",
         faqs=[("Can you work inside our existing CRM?", "Yes, GoHighLevel, Follow Up Boss, kvCORE and similar tools; I follow your processes and tagging."), ("How do you handle confidentiality?", "I'm happy to sign an NDA and work only inside the accounts you give me access to."), ("Can I start with one agent?", "Yes, the $100 trial can be scoped to one agent or one workflow.")]),
    dict(slug="real-estate-investors-wholesalers", name="Investors & Wholesalers", title="Lead Generation & Cold Email for Real Estate Investors and Wholesalers | Abdur Rauf",
         desc="Cold email outreach, landing pages, list preparation and follow-up for real estate investors and wholesalers. Compliance-aware and measured honestly.",
         h1="Deal-flow outreach for investors and wholesalers.", kicker="Investors & wholesalers",
         lede="Direct-to-seller and buyer-list outreach needs clean data, careful copy and disciplined follow-up. I build the pipeline and run it, without hype or guarantees.",
         qa="Investors and wholesalers can use compliant cold email, targeted landing pages and a documented follow-up sequence to generate seller and cash-buyer conversations. Results vary by market and list quality, and nothing is guaranteed.",
         points=[("Cold email campaigns", "Domain warm-up guidance, copy, sequencing and reply handling that respects CAN-SPAM."), ("Seller & buyer landing pages", "Fast pages with a simple form and click-to-call."), ("List preparation", "Cleaning, de-duplication and segmentation of your data."),
                 ("CRM & follow-up", "Pipelines for sellers, buyers and dispositions."), ("Lead-selling emails", "Experience with Domestic Real Estate lead-selling email outreach."), ("Honest reporting", "Sends, replies and booked calls, reported as they are.")],
         svc=["real-estate-cold-email-outreach", "real-estate-landing-pages", "real-estate-lead-generation", "real-estate-crm-follow-up"], post="real-estate-cold-email-guide",
         faqs=[("Is cold email legal?", "In the U.S., B2B cold email is allowed if you follow CAN-SPAM: honest headers, a physical address and a working opt-out. I build campaigns accordingly; this is not legal advice."), ("Do you guarantee deals?", "No. I improve the system, deliverability, copy, follow-up, but deals depend on your market and offers."), ("Can you run campaigns for me?", "Yes, setup, sending, reply triage and reporting.")]),
    dict(slug="new-realtors-solo-agents", name="New & Solo Agents", title="Affordable Marketing Setup for New Realtors & Solo Agents | Abdur Rauf",
         desc="A simple, affordable first system for new Realtors and solo agents: website, Google profile, CRM follow-up, social content and Facebook Marketplace. Start with a $100 month.",
         h1="An affordable first system for new agents.", kicker="New & solo agents",
         lede="When you're new, you can't afford wasted months. Start with a defined $100 month, get the basics in place, site, profile, follow-up and content, and grow from there.",
         qa="A new or solo Realtor needs five basics: a fast personal website, a complete Google Business Profile, a simple CRM follow-up routine, consistent social content and one or two lead sources such as Facebook Marketplace. A remote assistant can set up and run these affordably.",
         points=[("Personal website", "A clean, fast site with a lead form and your story."), ("Google Business Profile", "Set up and optimised for your service area."), ("Simple CRM routine", "Pipelines and reminders you will actually use."),
                 ("Social & Marketplace content", "Listing and market-update posts on a calendar."), ("Pay as you go", "Hourly or monthly; stop any time."), ("Learn as you grow", "Plain-English guidance, no jargon.")],
         svc=["realtor-website-design", "real-estate-social-media-marketing", "facebook-marketplace-real-estate", "real-estate-crm-follow-up"], post="facebook-marketplace-for-real-estate",
         faqs=[("What can $100 cover?", "A defined one-month scope, for example a website improvement list, a Google profile setup or a follow-up routine. We agree it in writing first."), ("Do I need a website first?", "Not necessarily. We can start with Google Business Profile and CRM follow-up, then build the site."), ("Do you teach as well?", "I explain what I do and why, so you understand your own system.")]),
]
def niche(n):
    path = f"for/{n['slug']}.html"; P = "../"; u = url_of(path)
    cards = "".join(f'<div class="fcard reveal"><span class="num">{i+1:02d}</span><h3>{esc(t)}</h3><p>{esc(b)}</p></div>' for i, (t, b) in enumerate(n["points"]))
    post = [p for p in POSTS if p["slug"] == n["post"]][0]
    main = f"""{crumbs([("Home", P + "index.html"), ("For Realtors", P + "for-realtors.html"), (n["name"], "")])}
{hero(n['kicker'], esc(n['h1']), esc(n['lede']), P)}
<div class="band tight"><div class="layout"><div>
<div class="qa"><b class="qa-h">Quick answer</b><p>{esc(n['qa'])}</p></div>
<p class="updated">Updated {TODAY_HUMAN} · by Abdur Rauf</p>
{(f'''<a class="shot-fig reveal" href="{VERONICA}" target="_blank" rel="noopener"><img src="{P}assets/images/projects/shots/veronica-medellin.webp" alt="Homepage of veronicasellshouston.com, bilingual Houston Realtor with HomeSmart" width="790" height="562" loading="lazy"><figcaption><b>Live client site</b> · veronicasellshouston.com, Houston Realtor website I support ↗</figcaption></a>''' if n['slug'] == 'houston-realtors' else '')}<h2 {H2}>What I can take off your plate</h2><div class="cards" style="grid-template-columns:repeat(auto-fill,minmax(250px,1fr))">{cards}</div>
<h2 {H2.replace('margin:0 0 20px','margin:56px 0 20px')}>Most relevant services</h2>{svc_cards(n['svc'], 1)}
<h2 {H2.replace('margin:0 0 20px','margin:56px 0 20px')}>Questions</h2>{faq_html(n['faqs'])}
<p class="note" style="margin-top:22px">{esc(COMMON_NOTE)}</p>
<h2 {H2.replace('margin:0 0 20px','margin:56px 0 20px')}>Recommended reading</h2><div class="post-grid"><a class="post" href="{P}blog/{post['slug']}.html"><span class="meta">{esc(post['tag'])} · {post['read']}</span><h3>{esc(post['h1'])}</h3><p>{esc(post['excerpt'])}</p><span class="go">Read guide →</span></a></div>
</div><aside class="side">{lead_form('lead-' + n['slug'][:22], 1, SVC_LABEL[n['svc'][0]], compact=True, heading='Get a free quote', sub='I reply within one business day.', subject='Niche page enquiry: ' + n['name'])}
<div class="side-card dark"><h3>$100 starter trial</h3><p>One month, one defined scope.</p><a class="btn btn-accent" href="{P}pricing.html#trial">See the trial →</a></div></aside></div>
{cta_band("Start with a free audit", "Send your website address and I'll reply with the first three fixes I would make.", 1, "Free website audit")}</div>"""
    jl = faq_ld_page(path, n["title"], n["desc"], n["faqs"], n["name"], [("For Realtors", "for-realtors.html")])
    write(path, shell(path, 1, "realtors", n["title"], n["desc"], main, jl))


def free_profile():
    path = "for/free-realtor-profile.html"; P = "../"; u = url_of(path)
    JOIN = "https://www.domesticrealestate.us/realtors/join"
    title = "Free Realtor Profile & Free Listing Promotion | Domestic Real Estate | Abdur Rauf"
    desc = "Realtors can add a profile to the Domestic Real Estate platform for free and get one listing promoted free of charge. Built by Abdur Rauf, who also offers remote real estate support."
    faqs = [("Is the Realtor profile really free?", "Yes. Adding your Realtor profile to Domestic Real Estate is free. Submit it using the join form."),
            ("What does the free listing promotion include?", "I can create or promote one of your property listings free of charge so you can judge the quality of my work. Send the listing details and photos you are authorised to use."),
            ("Do I have to hire you afterwards?", "No. The profile and the single listing promotion carry no obligation. If you want ongoing help, I also offer remote support from a 1-month $100 trial."),
            ("What can the platform do?", "Buyers and sellers can discover Realtors, view profiles and listings, and contact agents directly.")]
    main = f"""{crumbs([("Home", P + "index.html"), ("For Realtors", P + "for-realtors.html"), ("Free Realtor profile", "")])}
<section class="page-hero">{aurora()}<div class="wrap"><div><span class="kicker">Free for Realtors</span>
<h1>Get a free Realtor profile<br><span class="soft">on Domestic Real Estate.</span></h1>
<p class="lede">I built Domestic Real Estate so buyers and sellers can discover Realtors, view profiles and listings, and connect with agents directly. Add your profile for free, and I'll promote one of your listings at no charge so you can see how I work.</p>
<div class="hero-actions"><a class="btn btn-accent btn-lg shine" href="{JOIN}" target="_blank" rel="noopener" data-track="click_free_profile">Submit my free profile ↗</a><a class="btn btn-wa btn-lg" href="{wa('Yes, I would like the free Realtor profile and listing promotion.')}" target="_blank" rel="noopener">Reply “Yes” on WhatsApp</a></div></div>
<img class="avatar-hero" src="{P}assets/images/my-images/avatar-cartoon.webp" alt="Cartoon portrait of Abdur Rauf with a laptop and a house" width="360" height="360"></div></section>
<section class="band tight"><div class="band-h"><span class="kicker">How it works</span><h2>Three simple steps.</h2></div>
<div class="process-row"><div class="pstep reveal"><h3>1 · Submit</h3><p>Fill in the Realtor join form on Domestic Real Estate.</p></div><div class="pstep reveal"><h3>2 · Send a listing</h3><p>Email or WhatsApp a listing's details and photos you are authorised to use.</p></div><div class="pstep reveal"><h3>3 · See the result</h3><p>I add your profile and promote the listing. No obligation afterwards.</p></div></div>
<div class="contact-split" style="margin-top:50px"><div><span class="kicker">Recent work</span><h2 {H2}>See what I've built</h2><div class="contact-info">
<a class="cinfo" href="https://www.domesticrealestate.us/" target="_blank" rel="noopener"><span class="i">🏘️</span><div><b>domesticrealestate.us</b><span>Realtor directory &amp; listings platform</span></div></a>
<a class="cinfo" href="{VERONICA}" target="_blank" rel="noopener"><span class="i">🏠</span><div><b>veronicasellshouston.com</b><span>Houston Realtor website I support</span></div></a>
<a class="cinfo" href="https://domestic-re.vercel.app/" target="_blank" rel="noopener"><span class="i">🧪</span><div><b>domestic-re.vercel.app</b><span>Platform build preview</span></div></a></div>
<p class="note" style="margin-top:18px">{esc(COMMON_NOTE)}</p></div>
{lead_form("lead-free-profile", 1, "Free website audit", compact=False, heading="Prefer I set it up for you?", sub="Send your details and I'll reply within one business day.", subject="Free Realtor profile request")}</div>
<div style="margin-top:70px"><h2 {H2}>Questions</h2>{faq_html(faqs)}</div>
{cta_band("Want ongoing help too?", "I'm open to long-term remote work as a Virtual Assistant, Account Coordinator or Real Estate Support Specialist.", 1, "1-month $100 starter trial")}</section>"""
    write(path, shell(path, 1, "realtors", title, desc, main, faq_ld_page(path, title, desc, faqs, "Free Realtor profile", [("For Realtors", "for-realtors.html")])))

# ------------------------------------------------------------------ about
TIMELINE = [("2023", "Office Boy → office support", "Kept the office running while watching the developers work. Started learning how websites are built after hours."),
            ("Self-taught", "HTML, CSS, JavaScript and PHP", "Learned on evenings and weekends with free tutorials. No bootcamp, no degree, just consistency."),
            ("2023–24", "Junior Web Developer · SoftoSol", "First paid role writing code: bug fixes, small features and working inside someone else's codebase."),
            ("2024", "Web Developer · SoftoSol / AESYRIX", "Angular SPAs, Laravel and PHP back ends, MySQL, REST APIs and WordPress builds, plus performance and SEO work."),
            ("Real estate", "ISA / Real Estate Call Agent", "Outbound calling, lead qualification, CRM updates and SMS follow-up for U.S. campaigns."),
            ("Operations", "Technical Operations · AESYRIX", "IT support, WordPress projects, hosting, deployment and the workflows that keep client work moving."),
            ("Now", "Technical Operations Team Lead", "Team coordination, workflow management, hiring and interviews, while still writing code."),
            ("Now", "International freelancer", "Real estate platforms, CRM automation and custom web apps for direct clients, including a Houston Realtor.")]
MY_DIMS = {1: (720, 925), 2: (720, 720), 3: (720, 863), 4: (720, 720), 5: (640, 1079)}


def my_img(n, alt, depth=0, sizes="(max-width: 700px) 70vw, 360px", lazy=True, full=False, style=""):
    """Responsive <img> for the owner's photos (400w + base webp, optional lightbox source)."""
    P = "../" * depth
    w, h = MY_DIMS[n]
    d = f' data-full="{P}assets/images/my-images/about-{n}-lg.webp"' if full else ""
    load = 'loading="lazy" decoding="async"' if lazy else 'loading="eager" fetchpriority="high"'
    st = f' style="{style}"' if style else ""
    return (f'<img src="{P}assets/images/my-images/about-{n}.webp" srcset="{P}assets/images/my-images/about-{n}-400.webp 400w, '
            f'{P}assets/images/my-images/about-{n}.webp {w}w" sizes="{sizes}" alt="{esc(alt)}" width="{w}" height="{h}" {load}{d}{st}>')



def about():
    path = "about.html"; P = ""
    title = "About Abdur Rauf | Real Estate Support Specialist & Full Stack Developer in Rawalpindi"
    desc = "Abdur Rauf is a full stack developer, technical operations lead and real estate support specialist in Rawalpindi, Pakistan, supporting U.S. Realtors with websites, CRM, listings and marketing."
    faqs = [("Who is Abdur Rauf?", "Abdur Rauf is a full stack developer, technical operations team lead and real estate support specialist based in Rawalpindi, Punjab, Pakistan. He builds websites and applications and supports U.S. Realtors remotely."),
            ("What does Abdur Rauf do for Realtors?", "Realtor websites, MLS listing support, CRM follow-up, Facebook Marketplace marketing, AI listing videos, lead generation, landing pages, SEO audits, cold email and social media."),
            ("Is Abdur open to jobs?", "Yes, onsite in Rawalpindi or Islamabad, remote and abroad. See the hire me page for roles."),
            ("Where is Abdur based?", "Rawalpindi, Punjab, Pakistan (PKT, UTC+5). He works remotely and overlaps with U.S. business hours.")]
    tl = "".join(f'<div class="tl-item reveal"><span class="when">{esc(a)}</span><h3>{esc(b)}</h3><p>{esc(c)}</p></div>' for a, b, c in TIMELINE)
    skills = ["PHP", "Laravel", "WordPress / WooCommerce", "JavaScript", "React", "Angular", "MySQL", "REST APIs", "GoHighLevel", "Technical SEO", "GEO / AEO", "Meta Ads", "Cold email", "Team leadership"]
    person = {"@type": "Person", "@id": PERSON_ID, "name": "Abdur Rauf", "url": BASE, "image": OG_IMG, "email": EMAIL, "telephone": PHONE,
              "jobTitle": "Full Stack Developer & Real Estate Support Specialist", "address": {"@type": "PostalAddress", "addressLocality": "Rawalpindi", "addressRegion": "Punjab", "addressCountry": "PK"},
              "sameAs": ["https://www.linkedin.com/in/abdur-rauf-orakzai", "https://github.com/raufokz"], "knowsAbout": skills}
    jl = faq_ld_page(path, title, desc, faqs, "About", [], "AboutPage", extra=[person])
    M = "assets/images/my-images/"
    mq = "".join(f"<span>{esc(x)}</span>" for x in skills + ["Remote real estate support", "Lead follow-up", "AI listing videos", "Cold email", "Social media"])
    polaroids = [(1, "Offline mode", "Abdur Rauf outdoors by a lake, wearing a denim jacket", 720, 925),
                 (2, "Focused", "Portrait of Abdur Rauf in a black kurta", 720, 720),
                 (3, "Sky's the limit", "Abdur Rauf in a red checked shirt against a blue sky", 720, 863),
                 (4, "Recharge", "Abdur Rauf in sunglasses and a red checked shirt by a turquoise lake", 720, 720),
                 (5, "Orakzai", "Abdur Rauf wearing a cap that reads Orakzai", 640, 1079)]
    gal = "".join(f'<figure class="polaroid reveal"><div class="pi">{my_img(n, alt, full=True, sizes="280px")}</div><figcaption>{esc(cap)}</figcaption></figure>' for n, cap, alt, w, h in polaroids)
    flips = [("📍", "Where", "Rawalpindi, Pakistan", "Based in Rawalpindi, Punjab. Onsite roles in Rawalpindi or Islamabad are welcome, and remote work is my daily normal.", "var(--accent-soft)"),
             ("🕒", "When", "U.S. hours overlap", "I work on PKT (UTC+5) and schedule calls and quick replies inside U.S. Central and Eastern business hours.", "var(--mint)"),
             ("🗣️", "Languages", "English and Urdu", "I write and speak in English for U.S. clients, and in Urdu with local teams.", "var(--yellow)"),
             ("🏠", "Now", "Supporting a Houston Realtor", "Website work, listing promotion and AI property videos for Veronica Medellin of HomeSmart, plus my own Domestic Real Estate platform.", "var(--tile)")]
    fl = "".join(f'<button class="flip reveal" type="button" aria-pressed="false" aria-label="{esc(t)}: {esc(h)}. Tap to flip."><span class="flip-in"><span class="flip-f" style="--bg:{bg}"><span class="big" aria-hidden="true">{ico}</span><span><small>{esc(t)}</small><h3>{esc(h)}</h3></span></span><span class="flip-b"><small>{esc(t)}</small><p>{esc(back)}</p></span></span></button>' for ico, t, h, back, bg in flips)
    main = f"""{crumbs([("Home", "index.html"), ("About", "")])}
<section class="page-hero">{aurora()}<div class="wrap"><div><span class="kicker">About me</span><h1>Developer by training,<br><span class="soft">real estate operator by experience.</span></h1>
<p class="typed-line">I'm a <b data-typed="Full Stack Developer|Technical Ops Lead|Real Estate VA|Automation builder|Digital marketer"></b><span class="caret" aria-hidden="true"></span></p>
<p class="lede">I'm Abdur Rauf, based in Rawalpindi, Pakistan. I started in an office, taught myself to code, and now build websites and run follow-up, listings and marketing for U.S. Realtors, remotely and in overlap with your hours.</p>
<div class="hero-actions"><a class="btn btn-accent btn-lg shine" href="contact.html">Work with me →</a><a class="btn btn-ghost btn-lg" href="hire-me.html">Hire me</a><a class="btn btn-ghost btn-lg" href="assets/doc/pdf/AbdurRauf.pdf" target="_blank" rel="noopener">Download CV ↓</a></div></div>
<div class="photo-stack" data-parallax="0.05" data-confetti data-sparkle title="Click for confetti">
<figure class="ps-a">{my_img(2, "Portrait of Abdur Rauf in a black kurta", lazy=False, sizes="290px")}</figure>
<figure class="ps-b">{my_img(3, "Abdur Rauf in a red checked shirt against a blue sky", sizes="290px")}</figure>
<figure class="ps-c">{my_img(4, "Abdur Rauf in sunglasses by a turquoise lake", lazy=False, sizes="300px")}</figure>
<span class="ps-badge b1">💻 Full stack</span><span class="ps-badge b2">🏠 Real estate ops</span></div></div></section>
<div class="fx-marquee" aria-hidden="true"><div>{mq}{mq}</div></div>
<section class="band tight" id="story"><div class="band-h"><span class="kicker">My story</span><h2>Where you start isn't where you stop.</h2><p>Scroll and watch the line fill in.</p></div><div class="tl-split"><div class="tl">{tl}</div><figure class="tl-photo polaroid-lite" data-confetti title="Click for confetti">{my_img(5, "Abdur Rauf wearing a cap that reads Orakzai", sizes="320px")}<figcaption>Proudly Orakzai, from Rawalpindi to the world</figcaption></figure></div></section>
<section class="band tight"><div class="band-h"><span class="kicker">Behind the screen</span><h2>A few snapshots.</h2><p>Swipe the strip, and tap a photo to enlarge it. The person who answers your messages, in daylight.</p></div>
<div class="gallery" data-lightbox tabindex="0" aria-label="Photo gallery, scroll sideways. Click a photo to enlarge.">{gal}</div></section>
<section class="band tight"><div class="band-h"><span class="kicker">Fast facts</span><h2>Hover or tap to flip.</h2></div><div class="flips">{fl}</div></section>
{B.blk_ai("")}
{B.blk_desk("")}
<section class="band tight" id="play"><div class="lg" id="leadGame" data-cta="pricing.html#trial"><div><span class="kicker">Take a break</span><h2>Catch the leads.</h2><p>Real leads should never hit the floor. You have 30 seconds. Tap the houses, calls and messages. Avoid the bugs and fires.</p>
<div class="lg-stats"><span><b data-lg-score>0</b>Score</span><span><b data-lg-time>30</b>Seconds</span><span><b data-lg-best>0</b>Best</span></div>
<button class="btn btn-ink btn-lg shine" type="button" data-lg-start>Start game</button><p class="lg-msg" data-lg-msg aria-live="polite">Catch 🏠 📞 💬 📧, avoid 🐞 🔥</p>
<p style="font-size:14px">More games: <a href="https://shootergame-raufokz.netlify.app" target="_blank" rel="noopener">Shooter Game ↗</a> · <a href="https://quiz-by-rauf.vercel.app/home" target="_blank" rel="noopener">Quiz By Rauf ↗</a></p></div>
<div class="lg-arena" role="group" aria-label="Game area"><span class="lg-hint">Press start</span></div></div></section>
<section class="band"><div class="contact-split"><div><span class="kicker">Skills</span><h2 {H2}>What I work with</h2><div class="badges" style="gap:8px">{''.join(f'<span>{s}</span>' for s in skills)}</div>
<p class="note" style="margin-top:22px">{esc(COMMON_NOTE)}</p></div>
<div><span class="kicker">Proof</span><h2 {H2}>Work you can check</h2><div class="contact-info">
<a class="cinfo glow-card" data-glow href="{VERONICA}" target="_blank" rel="noopener"><span class="i">🏠</span><div><b>Veronica Medellin · HomeSmart</b><span>Ongoing Houston Realtor website &amp; marketing support</span></div></a>
<a class="cinfo glow-card" data-glow href="case-studies/domestic-real-estate.html"><span class="i">📖</span><div><b>Domestic Real Estate</b><span>Marketplace and lead-selling emails</span></div></a>
<a class="cinfo glow-card" data-glow href="projects/"><span class="i">🗂️</span><div><b>25+ projects</b><span>Browse everything I've built</span></div></a></div></div></div>
<div style="margin-top:70px"><h2 {H2}>About FAQ</h2>{faq_html(faqs)}</div>
{cta_band("Let's work together", "Whether it's a Realtor website, follow-up support or a full-time role, send me a message.", 0)}</section>"""
    write(path, shell(path, 0, "about", title, desc, main, jl, og_type="profile"))

# ------------------------------------------------------------------ hire me
ROLES = [("PHP / WordPress / Full Stack Developer", "Laravel, WordPress, React and Angular builds with REST APIs and MySQL."), ("Technical Operations Lead", "Team coordination, workflows, hosting, deployment and hiring."),
         ("Real Estate VA / ISA / Lead Manager", "Listings, CRM follow-up, outbound calling and lead qualification."), ("Digital Marketing / Meta Ads", "Facebook and Instagram campaigns, content and reporting."),
         ("Inside Sales / Business Development", "Prospecting, qualification and appointment setting."), ("Cold Email / Lead Generation", "List building, sequences and reply handling."),
         ("Team Lead / Project Coordinator", "Planning, delegation and delivery tracking."), ("Executive / Admin Assistant", "Scheduling, communication, documents and reporting.")]
def hire():
    path = "hire-me.html"; P = ""
    title = "Hire Abdur Rauf | Developer, Technical Ops Lead, Real Estate VA | Open to Work"
    desc = "Abdur Rauf is open to onsite roles in Rawalpindi and Islamabad, remote roles and opportunities abroad: PHP/WordPress/full stack, technical operations lead, real estate VA/ISA, digital marketing and more."
    faqs = [("Where can Abdur work?", "Onsite in Rawalpindi or Islamabad, remotely, or abroad where relocation and visa support are available."), ("What roles is he looking for?", "Full stack and PHP/WordPress development, technical operations lead, real estate VA/ISA/lead manager, digital marketing and Meta Ads, inside sales/BD, cold email and lead gen, team lead or project coordinator, and executive/admin assistant."), ("How can I get his CV?", "Download the PDF from this page or view the web CV.")]
    main = f"""{crumbs([("Home", "index.html"), ("Hire me", "")])}
{hero("Open to work", "Hire a developer who<br>also runs real estate ops.", "Onsite in Rawalpindi or Islamabad, fully remote, or abroad. Recruiters and employers: here are the roles I fit and the fastest ways to reach me.", P, actions='<a class="btn btn-accent btn-lg shine" href="assets/doc/pdf/AbdurRauf.pdf" target="_blank" rel="noopener">Download CV (PDF) ↓</a><a class="btn btn-ghost btn-lg" href="cv.html">View web CV</a><a class="btn btn-wa btn-lg" href="' + wa("Hi Abdur, I would like to discuss a role.") + '" target="_blank" rel="noopener">WhatsApp</a>', aside='<aside class="hero-photo" data-confetti><img src="assets/images/my-images/about-2.webp" srcset="assets/images/my-images/about-2-400.webp 400w, assets/images/my-images/about-2.webp 720w" sizes="(max-width: 860px) 90vw, 440px" alt="Portrait of Abdur Rauf in a black kurta" width="720" height="720" fetchpriority="high"><span class="hp-tag">Open to work · U.S. remote, Rawalpindi, Islamabad</span></aside>')}
<section class="band tight"><div class="band-h"><span class="kicker">Where I'm looking</span><h2>Three ways to work with me.</h2></div>
<div class="cards"><div class="fcard reveal"><span class="ico">🇺🇸</span><h3>U.S.-based remote roles</h3><p>Virtual Assistant, Account Coordinator, ISA / lead manager or Real Estate Support Specialist for a Realtor, investor, brokerage or team, long-term, with U.S. hours overlap.</p><a class="go" href="for-realtors.html">Realtor services →</a></div>
<div class="fcard reveal"><span class="ico">🏢</span><h3>Onsite, Rawalpindi / Islamabad</h3><p>PHP / WordPress / full stack developer, technical operations lead, digital marketing or team-lead roles at a local company or software house.</p><a class="go" href="cv.html">View CV →</a></div>
<div class="fcard reveal"><span class="ico">✈️</span><h3>Abroad &amp; international remote</h3><p>Open to relocation for the right role, and to remote positions with companies anywhere that value a developer who also understands sales and operations.</p><a class="go" href="contact.html">Contact me →</a></div></div></section>
<section class="band tight"><div class="band-h"><span class="kicker">Roles</span><h2>Eight roles I can step into.</h2></div><div class="cards">{''.join(f'<div class="fcard reveal"><span class="num">{i+1:02d}</span><h3>{esc(t)}</h3><p>{esc(b)}</p></div>' for i, (t, b) in enumerate(ROLES))}</div></section>
{B.blk_how("")}
{B.blk_ai("")}
{B.blk_locked("")}
<section class="band"><div class="contact-split"><div><span class="kicker">Availability</span><h2 {H2}>Where &amp; how</h2><ul class="ticks"><li>Onsite, Rawalpindi / Islamabad</li><li>Remote, worldwide, U.S. overlap hours available</li><li>Abroad, open to relocation</li><li>Full-time, part-time or contract</li></ul>
<div class="contact-info" style="margin-top:20px"><a class="cinfo" href="mailto:{EMAIL}"><span class="i">✉️</span><div><b>Email</b><span>{EMAIL}</span></div></a><a class="cinfo" href="https://www.linkedin.com/in/abdur-rauf-orakzai" target="_blank" rel="noopener"><span class="i">in</span><div><b>LinkedIn</b><span>Connect</span></div></a></div></div>
{lead_form("lead-hire", 0, "Job / hiring enquiry", heading="Send a role or message", sub="Company, role, location and salary range help me reply quickly.", subject="Hiring enquiry", button="Send to Abdur →")}</div>
<div style="margin-top:70px"><h2 {H2}>Hiring FAQ</h2>{faq_html(faqs)}</div></section>"""
    write(path, shell(path, 0, "about", title, desc, main, faq_ld_page(path, title, desc, faqs, "Hire me", [])))

# ------------------------------------------------------------------ sitemap + machine files
def sitemaps(PAGES):
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
           f'  <url><loc>{BASE}</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>']
    for p, t, g, pr, fr in sorted(PAGES, key=lambda x: (-float(x[3]), x[0])):
        loc = url_of(p)
        xml.append(f'  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><changefreq>{fr}</changefreq><priority>{pr}</priority></url>')
    xml.append("</urlset>")
    write("sitemap.xml", "\n".join(xml) + "\n")
    groups = {}
    for p, t, g, pr, fr in PAGES: groups.setdefault(g, []).append((t, p))
    order = ["Main", "Realtor services", "Development & ops", "Niche", "Guides", "Case studies", "Company"]
    body = "".join(f'<h2 {H2.replace("margin:0 0 20px","margin:40px 0 14px")}>{esc(g)}</h2><ul class="ticks" style="columns:2;column-gap:40px">' + "".join(f'<li><a href="{p}">{esc(t)}</a></li>' for t, p in sorted(groups[g])) + "</ul>" for g in order if g in groups)
    title = "Sitemap | All Pages | Abdur Rauf"
    desc = "A complete list of pages on Abdur Rauf's website: services, projects, guides, case studies and contact."
    main = f"""{crumbs([("Home", "index.html"), ("Sitemap", "")])}{hero("Sitemap", "Every page,<br>in one place.", "Browse services, guides, projects and resources.", "", actions=f'<a class="btn btn-accent btn-lg" href="contact.html">Contact me →</a>')}
<section class="band tight"><p><a href="index.html">Home</a></p>{body}</section>"""
    write("sitemap.html", shell("sitemap.html", 0, "", title, desc, main, ld(ld_webpage(url_of("sitemap.html"), title, desc))))
    write("robots.txt", f"""# robots.txt, Abdur Rauf
User-agent: *
Allow: /
Allow: /css/
Allow: /js/
Allow: /assets/

# AI search & answer engines are welcome to read and cite public pages
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /

Sitemap: {BASE}sitemap.xml
""")
    svc = "\n".join(f"- [{s['name']}]({BASE}services/{s['slug']}.html): {s['blurb']}" for s in SERVICES)
    posts = "\n".join(f"- [{p['h1']}]({BASE}blog/{p['slug']}.html): {p['excerpt']}" for p in POSTS)
    write("llms.txt", f"""# Abdur Rauf

> Abdur Rauf is a full stack developer, technical operations lead and real estate support specialist based in Rawalpindi, Punjab, Pakistan. He supports U.S. Realtors remotely with websites, MLS listing support, CRM follow-up, Facebook Marketplace marketing, AI listing videos, lead generation, landing pages, SEO/GEO/AEO audits, cold email and social media, and builds Laravel, WordPress and React/Angular applications.

Contact: {EMAIL} · {PHONE} · WhatsApp {WA}
Reference client: Veronica Medellin, HomeSmart Houston, {VERONICA}
Starter offer: 1-month trial for $100, scoped in writing. No guarantees of leads, rankings or sales are made.

## Key pages
- [Home]({BASE})
- [For U.S. Realtors]({BASE}for-realtors.html)
- [Pricing]({BASE}pricing.html)
- [Free realtor website audit]({BASE}free-realtor-website-audit.html)
- [Projects]({BASE}projects/)
- [About]({BASE}about.html)
- [Contact]({BASE}contact.html)
- [Hire me, open to U.S. remote, Rawalpindi/Islamabad onsite and international roles]({BASE}hire-me.html)
- [Free Realtor profile & listing promotion]({BASE}for/free-realtor-profile.html)

## Services for Realtors
{svc}

## Guides
{posts}
""")

def build_all(PAGES, reg, home_slider_html, project_list):
    contact(); reg("contact.html", "Contact", "Main", "0.9", "monthly")
    thank_you()
    pricing(); reg("pricing.html", "Pricing", "Main", "0.9", "monthly")
    audit(); reg("free-realtor-website-audit.html", "Free realtor website audit", "Main", "0.9", "monthly")
    demo(); reg("realtor-website-demo.html", "Realtor website demo", "Main", "0.7", "monthly")
    for_realtors(); reg("for-realtors.html", "For U.S. Realtors", "Main", "0.9", "weekly")
    for n in NICHES:
        niche(n); reg(f"for/{n['slug']}.html", f"For {n['name']}", "Niche", "0.8", "monthly")
    free_profile(); reg("for/free-realtor-profile.html", "Free Realtor profile", "Niche", "0.8", "monthly")
    about(); reg("about.html", "About", "Company", "0.8", "monthly")
    hire(); reg("hire-me.html", "Hire me", "Company", "0.7", "monthly")
    reg("cv.html", "CV / Resume", "Company", "0.6", "monthly")
    reg("sitemap.html", "Sitemap", "Company", "0.3", "monthly")
    sitemaps(PAGES)
