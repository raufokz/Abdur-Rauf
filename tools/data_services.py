# -*- coding: utf-8 -*-
"""Realtor-focused service pages. Plain text fields are escaped at render time;
`sections` bodies are trusted HTML written here."""

COMMON_NOTE = ("I do not guarantee rankings, leads or sales. I work through the access, scripts and approvals "
               "the agent or brokerage provides, and I am not a licensed real estate professional.")

SERVICES = [
 # ------------------------------------------------------------------ 1
 dict(
  slug="realtor-website-design", name="Realtor website design & management", icon="🖥️",
  blurb="Fast, mobile-first Realtor websites with IDX-ready search, property pages, agent profiles and lead capture — built and kept up to date.",
  title="Realtor Website Design & Management for U.S. Agents | Abdur Rauf",
  desc="Realtor website design, development and ongoing management for U.S. agents: mobile-first, IDX-ready, SEO-structured pages with lead capture wired to your CRM.",
  h1="Realtor website design & management for U.S. agents",
  lede="A Realtor website should do three jobs: look credible in the first five seconds, load fast on a phone, and turn a visitor into a conversation. I build and look after sites that do all three — from Rawalpindi, in overlap with U.S. hours.",
  qa="I design, build, update and maintain Realtor websites for U.S. agents and teams: mobile-first layouts, property and neighbourhood pages, agent profiles, IDX or MLS-feed integration through your provider, SEO and schema markup, and lead forms that route to your CRM or inbox.",
  bullets=["Mobile-first, fast-loading design","Property, neighbourhood & agent pages","IDX / MLS feed through your provider","Lead forms wired to your CRM","On-page SEO, schema & analytics"],
  sections=[
   ("what", "What I build and manage", """
<ul>
<li><strong>Agent brand sites</strong> — home, about, buyer and seller guides, testimonials, contact, blog</li>
<li><strong>Property pages</strong> — structured listing pages with galleries, key facts, map, mortgage calculator and a clear enquiry form</li>
<li><strong>Neighbourhood and city pages</strong> — local pages that help you rank for the areas you actually work</li>
<li><strong>IDX / MLS search</strong> — integration with the IDX provider your brokerage already licenses (I do not supply MLS data)</li>
<li><strong>Lead capture</strong> — home-valuation forms, buyer search alerts, schedule-a-showing, WhatsApp and click-to-call</li>
<li><strong>Ongoing management</strong> — content updates, new listings, plugin and security updates, backups, speed checks</li>
</ul>"""),
   ("design", "Design patterns that suit real estate", """
<p>Modern real estate sites borrow from editorial and hospitality design. I choose patterns by what they do for your visitors, not for decoration:</p>
<ul>
<li><strong>Split-screen or full-bleed hero</strong> with a glass search panel (Buy / Rent / Sell tabs, location suggestions, price and beds filters)</li>
<li><strong>Image-first property cards</strong> with badges (Featured, Open House, Pending), hover zoom, save-to-favourites and quick view</li>
<li><strong>Sticky inquiry card</strong> on property pages and a sticky mobile call/text bar</li>
<li><strong>Interactive elements</strong> such as mortgage and affordability calculators, compare, saved homes and neighbourhood maps</li>
<li><strong>Restrained motion</strong> — scroll reveals and micro-interactions that respect “reduce motion” settings and never block content</li>
</ul>
<p>See these patterns working together in the <a href="../realtor-website-demo.html">interactive Realtor website demo</a>.</p>"""),
   ("seo", "Built to be found: SEO, AEO and GEO", """
<p>Every page ships with a single clear topic, a descriptive title and meta description, semantic headings, structured data (<code>RealEstateAgent</code>, <code>LocalBusiness</code>, <code>FAQPage</code>, <code>BreadcrumbList</code>), clean URLs, an XML sitemap and fast Core Web Vitals. Answer-first copy and entity-consistent contact details help both Google and AI assistants understand who you serve and where. Read more in <a href="real-estate-seo-audit.html">the SEO, AEO and GEO audit service</a>.</p>"""),
   ("example", "Relevant work", """
<p>I have supported Houston Realtor Veronica Medellin with website development and improvements, listing promotion and AI-assisted property videos — see <a href="https://www.veronicasellshouston.com/" target="_blank" rel="noopener">veronicasellshouston.com</a>. I also built the U.S. real estate platforms <a href="../case-studies/domestic-real-estate.html">Domestic Real Estate</a>, <a href="../case-studies/omnireferral.html">OmniReferral</a> and <a href="../case-studies/iproply.html">iProply</a>.</p>
<p class="note">Project links show context; they are not a promise of a particular result for your business.</p>"""),
  ],
  steps=[("Discovery","Your market, brand, current site and how leads should reach you."),("Wireframe","Page map and a layout you approve before build."),("Build","Responsive build with SEO, schema and analytics in place."),("Launch","Hosting, DNS, SSL, Search Console and form testing."),("Manage","Monthly updates, new listings and fixes as needed.")],
  faqs=[("Can you build a Realtor website with IDX?","Yes. I integrate the IDX or MLS-feed product your brokerage or provider already licenses (for example through an iframe, plugin or API). I do not supply MLS data; access and compliance stay with you and your provider."),
        ("Do you work with WordPress or custom code?","Both. WordPress with a lightweight custom theme suits most agents who want to edit content themselves; Laravel or React suit teams that need dashboards or custom workflows."),
        ("Can you take over my existing site?","Yes. I start with a short audit of speed, SEO, security and lead capture, then tell you whether repair or rebuild is the cheaper path."),
        ("How long does a Realtor website take?","A focused brand site typically takes two to four weeks once content and photos are ready; larger builds are scoped with milestones."),
        ("Who owns the website?","You do. Domains, hosting and accounts are set up in your name or transferred at handover.")],
  related=["real-estate-landing-pages","real-estate-seo-audit","real-estate-crm-follow-up","mls-listing-management"],
  cta_h="Want a Realtor website that actually brings enquiries?", cta_p="Send your current site (or none) and I will reply with an honest plan and a fixed quote.",
  keywords="realtor website design; real estate website development; IDX website; agent website management",
 ),
 # ------------------------------------------------------------------ 2
 dict(
  slug="mls-listing-management", name="MLS & listing management", icon="🏡",
  blurb="Authorized MLS listing entry and updates, property descriptions, photo organisation and consistent listing data across every platform.",
  title="MLS Listing Management & Property Data Support for Realtors | Abdur Rauf",
  desc="Remote MLS listing management support for U.S. Realtors: authorized listing entry and updates, property descriptions, photo organisation and consistent listing data.",
  h1="MLS & property listing management for Realtors",
  lede="New listings, price changes, status updates and photo uploads are repetitive, deadline-driven and easy to get wrong. I take the data-entry load off your desk — inside the access and rules your brokerage authorizes.",
  qa="I help U.S. Realtors manage listings: entering and updating listing data through brokerage-authorized MLS access, writing and formatting property descriptions, organising photos, and keeping listing information consistent across your website, social channels and marketing materials.",
  bullets=["Authorized MLS entry & updates","Property descriptions that read well","Photo sets organised and labelled","Consistent data across platforms","Listing checklists & status tracking"],
  sections=[
   ("tasks", "What listing management covers", """
<ul>
<li><strong>Listing intake</strong> — collecting property facts, disclosures and photos from you into a clean checklist</li>
<li><strong>MLS entry and edits</strong> — new listings, price changes, status changes and photo uploads, only through access your brokerage grants</li>
<li><strong>Property descriptions</strong> — clear, honest copy that follows fair-housing-safe wording and your brand voice</li>
<li><strong>Photo organisation</strong> — ordering, naming and captions so the best images lead</li>
<li><strong>Cross-posting data</strong> — the same price, beds, baths and square footage on your website, social posts and flyers</li>
<li><strong>Tracking</strong> — a simple sheet of active, pending and expiring listings with next actions</li>
</ul>"""),
   ("rules", "How I stay inside the rules", """
<p>MLS membership, permissions and accuracy remain the agent’s and brokerage’s responsibility. I only work through credentials and workflows you authorize, follow your local MLS rules, and send you anything that needs a licensee’s judgement. I do not negotiate, give pricing advice or represent clients.</p>
<p class="note">Rules differ by MLS and by state. Confirm with your brokerage what an unlicensed assistant may do in your market before delegating.</p>"""),
   ("copy", "Listing descriptions that avoid common mistakes", """
<ul>
<li>Lead with features buyers search for (layout, upgrades, lot, school zone only as a verified fact)</li>
<li>Avoid steering language and anything that references protected classes</li>
<li>Keep facts consistent with the MLS record — no “approx.” numbers that differ between channels</li>
<li>Provide a short version for social posts and a long version for the MLS and website</li>
</ul>"""),
  ],
  steps=[("Access","You grant the access you are comfortable with."),("Checklist","We agree a listing intake checklist."),("Enter","I prepare and enter data for your review."),("Verify","You approve anything that needs a licensee."),("Track","Status sheet keeps every listing moving.")],
  faqs=[("Can you enter listings in the MLS for me?","I can help with entry and updates when your brokerage authorizes access and you review the information. The brokerage stays responsible for MLS membership, rules and accuracy."),
        ("Can you write property descriptions?","Yes — a long MLS version and short social versions, written to be accurate and fair-housing-safe. You approve everything before it is published."),
        ("Do you handle photography?","No. I organise, caption and order the photos you provide. I can also prepare them for AI-assisted listing videos."),
        ("Which MLS systems do you know?","Systems differ by region. I learn your MLS interface through a short walkthrough and work from your checklist.")],
  related=["real-estate-crm-follow-up","ai-property-listing-videos","facebook-marketplace-real-estate","real-estate-isa-inside-sales"],
  cta_h="Hand off the listing admin", cta_p="Tell me how many listings you manage in a typical month and which MLS you use.",
  keywords="mls listing management; real estate listing assistant; property description writing; real estate virtual assistant",
 ),
 # ------------------------------------------------------------------ 3
 dict(
  slug="real-estate-crm-follow-up", name="CRM setup & lead follow-up", icon="📬",
  blurb="Clean CRM pipelines, follow-up cadences, inbox monitoring and appointment setting so no buyer or seller lead goes cold.",
  title="Real Estate CRM Setup & Lead Follow-Up for Realtors | Abdur Rauf",
  desc="CRM management and structured lead follow-up for Realtors: GoHighLevel and other CRMs, pipelines, SMS and email cadences, inbox management and appointment setting.",
  h1="Real estate CRM management & lead follow-up",
  lede="Most leads are not lost because they were bad. They are lost because the second, third and fifth touch never happened. I keep your CRM clean and your follow-up consistent so your time goes to conversations that matter.",
  qa="I set up and manage real estate CRMs (such as GoHighLevel) and run agent-approved follow-up cadences by email, SMS and phone: pipeline stages, lead tagging, task reminders, inbox monitoring and appointment setting, with hot leads flagged to the agent immediately.",
  bullets=["Pipelines, tags & lead sources cleaned up","Agent-approved email / SMS cadences","Inbox & calendar monitoring","Appointment setting & hand-off","Weekly pipeline report"],
  sections=[
   ("setup", "CRM setup and hygiene", """
<ul>
<li>Pipeline stages for buyers, sellers, past clients and sphere of influence</li>
<li>Lead-source tracking so you know which channels produce real conversations</li>
<li>Duplicate cleanup, tagging, smart lists and consistent notes</li>
<li>Automations: instant reply, task creation, reminders, stale-lead alerts</li>
<li>Integrations with website forms, Facebook lead forms and calendars</li>
</ul>
<p>I work in GoHighLevel and Perfex CRM and can adapt to other systems. See <a href="../services/gohighlevel-crm-automation.html">GoHighLevel &amp; CRM automation</a> for the technical side.</p>"""),
   ("cadence", "A follow-up cadence you control", """
<p>A cadence is a written plan: who is contacted, through which channel, how often, and what to say. You approve the scripts; I run the plan and log every outcome.</p>
<ol>
<li><strong>Minutes</strong> — instant acknowledgement by email or SMS (where consent exists)</li>
<li><strong>Same day</strong> — call attempt and voicemail, then notes in the CRM</li>
<li><strong>Days 2–7</strong> — short, useful touches: a listing match, a market note, a question</li>
<li><strong>Weeks 2–8</strong> — lower-frequency nurture, then a tag for long-term follow-up</li>
</ol>
<p>Calls, texts and emails follow your brokerage’s approved scripts, consent records and applicable rules such as TCPA and CAN-SPAM.</p>"""),
   ("handoff", "Appointment setting and hand-off", """
<p>When a lead is ready, I book the call or showing on your calendar, add context to the CRM record and ping you with a short summary — so you start the conversation already informed.</p>"""),
  ],
  steps=[("Audit","I review your CRM, forms and current follow-up."),("Design","We agree stages, tags and the cadence."),("Build","Automations, templates and reports configured."),("Run","I follow up, log and flag hot leads."),("Report","Weekly summary of activity and next actions.")],
  faqs=[("Which CRMs do you work in?","GoHighLevel and Perfex CRM mainly, plus spreadsheet-based and other CRMs after a short walkthrough."),
        ("Can you call and text my leads?","Yes, using your approved scripts and only where consent and calling rules allow. I log every attempt and flag replies to you."),
        ("Will it sound robotic?","Templates are written in your voice and personalised with the lead’s details. You review them before anything is sent."),
        ("What do I need to provide?","CRM access, your scripts or preferences, your calendar link and a clear definition of a qualified lead.")],
  related=["real-estate-isa-inside-sales","real-estate-lead-generation","real-estate-landing-pages","mls-listing-management"],
  cta_h="Stop leads going cold", cta_p="Share how leads reach you today and I will map a follow-up plan.",
  keywords="real estate crm management; lead follow up realtor; gohighlevel real estate; appointment setting realtor",
 ),
 # ------------------------------------------------------------------ 4
 dict(
  slug="facebook-marketplace-real-estate", name="Facebook Marketplace marketing", icon="🛒",
  blurb="Compliant Facebook Marketplace posting and promotion for rentals and for-sale properties, with clean photos, copy and enquiry tracking.",
  title="Facebook Marketplace Marketing for Real Estate Listings | Abdur Rauf",
  desc="Facebook Marketplace marketing support for Realtors and property managers: policy-aware listing posts, photos, copy, renewals, enquiry handling and lead tracking.",
  h1="Facebook Marketplace marketing for real estate listings",
  lede="Facebook Marketplace puts property in front of people who are already browsing local listings. Done carelessly, it creates duplicate posts and policy problems. Done carefully, it is another channel feeding your CRM.",
  qa="I prepare and post property listings on Facebook Marketplace where permitted by Meta’s current policies, with accurate photos, copy and pricing, then manage renewals, messages and enquiry tracking so interested people are routed to the agent.",
  bullets=["Policy-aware posting & renewals","Photo selection and listing copy","Message triage & quick replies","Enquiries logged to your CRM","Fair-housing-safe wording"],
  sections=[
   ("what", "What the service includes", """
<ul>
<li>Preparing listing posts from your MLS or listing sheet: title, price, description, address precision and photos</li>
<li>Posting, editing, renewing and marking listings as sold or pending</li>
<li>Replying to first messages with an approved script and collecting name, contact details and intent</li>
<li>Logging every enquiry in your CRM or sheet with the listing it came from</li>
<li>Monthly summary of which listings produced conversations</li>
</ul>"""),
   ("rules", "Staying inside the rules", """
<p>Meta’s Commerce Policies and housing rules change. Before any posting I check the current rules for property listings, avoid duplicate or misleading posts, and keep wording free of discriminatory language. Any paid promotion for housing falls under Meta’s Special Ad Category requirements, and I set that up accordingly. Your brokerage’s advertising rules and any MLS display restrictions always come first.</p>
<p class="note">Availability of property categories on Marketplace varies by country and account. I confirm what is available on your account before planning a workflow.</p>"""),
   ("tips", "What makes a Marketplace listing perform", """
<ul>
<li>A real, well-lit cover photo — not a logo or a banner</li>
<li>Price and key facts in the first line; honest, specific details after</li>
<li>One listing per property, refreshed rather than duplicated</li>
<li>A fast first reply — the same speed-to-lead rule as every other channel</li>
</ul>"""),
  ],
  steps=[("Check","Confirm account access and current Meta rules."),("Prepare","Photos, copy and price approved by you."),("Post","Listings published and scheduled for renewal."),("Reply","Messages triaged with approved scripts."),("Track","Leads logged and reported monthly.")],
  faqs=[("Is it allowed to list real estate on Facebook Marketplace?","Meta permits certain property listings in supported regions, subject to its Commerce Policies. I verify the current rules for your account before posting."),
        ("Do you run Facebook ads?","This service covers organic Marketplace posting. Paid promotion of housing must use Meta’s Special Ad Category and is scoped separately."),
        ("Will you reply to buyers as me?","I reply as your assistant using approved scripts, collect contact details and pass real interest to you. I do not negotiate or discuss terms."),
        ("Can you manage rentals as well as sales?","Yes, for example property managers and landlords with several units.")],
  related=["real-estate-social-media-marketing","ai-property-listing-videos","real-estate-crm-follow-up","real-estate-lead-generation"],
  cta_h="Add Marketplace as a lead channel", cta_p="Tell me how many active listings you have and I will outline a posting routine.",
  keywords="facebook marketplace real estate; marketplace property listings; real estate social media assistant",
 ),
 # ------------------------------------------------------------------ 5
 dict(
  slug="ai-property-listing-videos", name="AI property listing videos", icon="🎬",
  blurb="Scroll-stopping listing videos for Reels, Shorts, TikTok and your website — assembled from your approved photos and facts.",
  title="AI Property Listing Videos for Realtors | Abdur Rauf",
  desc="AI-assisted property listing videos for Realtors: short vertical videos from agent-approved photos and details, with captions, music and branding for Reels, Shorts and TikTok.",
  h1="AI property listing videos for Realtors",
  lede="Video gets listings seen, but most agents do not have time to edit it. I turn your approved photos and listing facts into short, branded property videos you can post the same day.",
  qa="I create AI-assisted property listing videos from agent-approved photos and listing details: vertical and horizontal cuts, captions, price and feature callouts, music and your branding, delivered ready for Instagram Reels, Facebook, YouTube Shorts, TikTok and your website.",
  bullets=["Vertical 9:16 and horizontal 16:9 cuts","Captions, feature & price callouts","Your branding, logo and contact line","Hooks and descriptions for each platform","Fast turnaround on new listings"],
  sections=[
   ("what", "What you receive", """
<ul>
<li><strong>Listing teaser (15–30 seconds)</strong> for Reels, Shorts and TikTok</li>
<li><strong>Full property walkthrough slideshow</strong> with motion and captions for YouTube and your website</li>
<li><strong>Just-listed, open-house and price-improvement variants</strong> reusing the same assets</li>
<li><strong>Copy pack</strong> — caption, hashtags and a call to action for each platform</li>
</ul>"""),
   ("how", "How AI is used — and where a human checks", """
<p>AI tools help with motion, transitions, voice-over drafts and captions. Every video is built only from photos and facts you provide, and I do not add features the property does not have. Virtual staging or edited imagery, if used, is clearly disclosed and must follow your MLS and state rules. You approve each video before it is published.</p>
<p class="note">Check your MLS and brokerage guidance on altered or AI-generated images and on required disclosures.</p>"""),
   ("proof", "Where this has been used", """
<p>I have produced AI-assisted property videos and listing promotion for Houston Realtor Veronica Medellin — see her site at <a href="https://www.veronicasellshouston.com/" target="_blank" rel="noopener">veronicasellshouston.com</a>.</p>"""),
  ],
  steps=[("Send","Photos, listing facts and your logo."),("Script","Hook, key features and call to action."),("Produce","Edit, captions and branding."),("Review","You request changes before publishing."),("Publish","Optionally scheduled across your channels.")],
  faqs=[("How long does a listing video take?","Usually within one to two business days after receiving photos and facts, depending on volume."),
        ("Do you need video footage?","No. Videos can be built from photos. If you have walkthrough footage I can include it."),
        ("Will it look generic?","I use your branding, colours and a consistent template, with a hook tailored to the property’s strongest feature."),
        ("Can you post the videos too?","Yes, as part of social media management or Marketplace support.")],
  related=["real-estate-social-media-marketing","facebook-marketplace-real-estate","mls-listing-management","realtor-website-design"],
  cta_h="Turn your next listing into a video", cta_p="Send photos and the listing facts for one property and I will propose a format.",
  keywords="ai property video; real estate listing video; realtor reels; property video marketing",
 ),
 # ------------------------------------------------------------------ 6
 dict(
  slug="real-estate-lead-generation", name="Buyer & seller lead generation", icon="🎯",
  blurb="Landing pages, forms, valuation funnels and follow-up processes that bring buyer and seller enquiries to your pipeline.",
  title="Buyer & Seller Lead Generation Support for Realtors | Abdur Rauf",
  desc="Real estate lead generation support for Realtors: valuation and buyer funnels, landing pages, lead forms, outreach support and CRM follow-up — no guarantees, only process.",
  h1="Buyer & seller lead generation for Realtors",
  lede="Lead generation is a system: an offer, a page that converts, traffic you are allowed to send, and a follow-up process that answers quickly. I build and run the parts that sit between your marketing and your calendar.",
  qa="I build and operate the lead-generation system around a Realtor’s marketing: home-valuation and buyer funnels, landing pages and forms, tracking, outreach support and CRM follow-up. I do not guarantee lead volume; I make sure the leads you do get are captured, qualified and followed up.",
  bullets=["Seller valuation & buyer search funnels","Landing pages and tracked forms","Lead qualification questions","Traffic from SEO, social and approved outreach","Instant routing to CRM and phone"],
  sections=[
   ("funnels", "Funnels for each audience", """
<ul>
<li><strong>Sellers</strong> — “What is my home worth?” valuation requests with address, condition and timeline fields</li>
<li><strong>Buyers</strong> — saved-search and pre-approval funnels, neighbourhood guides and showing requests</li>
<li><strong>Investors</strong> — off-market deal alerts and buy-box sign-ups</li>
<li><strong>Past clients</strong> — referral and review campaigns through email and SMS</li>
</ul>"""),
   ("sources", "Where leads can come from", """
<p>Organic search and AI search (through <a href="real-estate-seo-audit.html">SEO, AEO and GEO</a>), social content, Facebook Marketplace, email outreach to opted-in or lawfully sourced lists, referral partners and your own paid campaigns. I advise on channel fit and set up tracking; ad spend is paid by you directly to the platform.</p>"""),
   ("example", "Experience on both sides of a lead", """
<p>I have worked as an ISA and real estate call agent on U.S. campaigns and built lead platforms such as <a href="../case-studies/omnireferral.html">OmniReferral</a> and <a href="../case-studies/domestic-real-estate.html">Domestic Real Estate</a>. That means forms, qualification questions and routing are designed around what the person calling the lead will actually need to know.</p>"""),
   ("honest", "What I will not promise", """
<p>No one can ethically guarantee a number of leads. I commit to a clear process, honest reporting by source and fast handling of every enquiry. Calls, texts and emails follow TCPA, CAN-SPAM and your brokerage’s rules.</p>"""),
  ],
  steps=[("Offer","Choose the audience and the offer."),("Page","Landing page and form built and tracked."),("Traffic","Channels agreed and connected."),("Qualify","Questions and routing configured."),("Improve","Monthly review of sources and conversion.")],
  faqs=[("How many leads will I get?","I cannot responsibly promise a number. Volume depends on market, budget, offer and channel. I focus on capturing and following up every enquiry and reporting honestly by source."),
        ("Do you buy or sell leads?","I support lead generation for agents. Separately, I am connected with the Domestic Real Estate lead network; any lead offer is discussed individually, with pricing agreed first."),
        ("Can you run my ads?","I can set up tracking and landing pages for ads and advise on structure; ad accounts and spend stay in your name."),
        ("What should I prepare?","Your target areas, ideal client, any existing lists or CRM and what a good lead is worth to you.")],
  related=["real-estate-landing-pages","real-estate-crm-follow-up","real-estate-cold-email-outreach","real-estate-seo-audit"],
  cta_h="Build a lead system that follows up", cta_p="Tell me your market and whether you want more buyers or sellers.",
  keywords="real estate lead generation; buyer leads; seller leads; home valuation funnel; realtor lead generation",
 ),
 # ------------------------------------------------------------------ 7
 dict(
  slug="real-estate-landing-pages", name="Real estate landing pages", icon="🚀",
  blurb="Single-purpose, fast landing pages for valuations, open houses, new listings and neighbourhood campaigns — with tracked forms.",
  title="Real Estate Landing Pages for Realtors & Teams | Abdur Rauf",
  desc="High-converting, fast real estate landing pages: home valuation, buyer search, open house and listing campaign pages with tracked forms, schema and CRM hand-off.",
  h1="Real estate landing pages that capture leads",
  lede="A landing page has one job. I build focused pages for valuations, new listings, open houses and neighbourhood campaigns that load quickly, read clearly and send every enquiry straight into your follow-up.",
  qa="I design and build fast, single-purpose real estate landing pages — home valuation, buyer search, open house, just-listed and neighbourhood pages — with tracked forms, trust elements, schema markup and CRM hand-off.",
  bullets=["Valuation, buyer & open-house pages","One goal, one form, one call to action","Core Web Vitals-conscious build","Form tracking and UTM capture","A/B-ready layouts"],
  sections=[
   ("types", "Pages I build most often", """
<ul>
<li><strong>Home valuation</strong> — address, condition and timeline fields with a clear promise of what happens next</li>
<li><strong>Buyer search</strong> — neighbourhood-focused pages with a saved-search sign-up</li>
<li><strong>Open house / just listed</strong> — gallery, key facts, map, RSVP and showing request</li>
<li><strong>Relocation and neighbourhood guides</strong> — long-form local content with a lead form</li>
<li><strong>Investor deal alerts</strong> — buy-box sign-up for off-market opportunities</li>
</ul>"""),
   ("elements", "Elements that earn trust and clicks", """
<ul>
<li>Headline that names the area and the outcome</li>
<li>Agent photo, license number and brokerage — verifiable details, not vague badges</li>
<li>Real reviews with links to their source where available</li>
<li>Short forms first; extra qualifying questions after the first submit</li>
<li>Click-to-call, text and WhatsApp options for people who do not like forms</li>
<li>Privacy and consent wording appropriate to your messaging plans</li>
</ul>"""),
   ("tech", "Built properly under the hood", """
<p>Pages use semantic HTML, compressed images, minimal scripts and accessible forms. Analytics events fire on form submit, click-to-call and WhatsApp taps, and UTM parameters are stored with every lead so you can see what worked. See also <a href="real-estate-lead-generation.html">lead generation</a> and <a href="real-estate-crm-follow-up.html">CRM follow-up</a>.</p>"""),
  ],
  steps=[("Offer","Pick one goal and audience."),("Copy","Headline, proof and form wording."),("Design","Mobile-first layout."),("Track","Analytics, UTM and CRM connection."),("Launch","Test on real devices, then publish.")],
  faqs=[("How fast can a landing page be ready?","A single campaign page can usually be live within a few days once copy, photos and branding are provided."),
        ("Where will the page be hosted?","On your domain or a subdomain, on fast static or WordPress hosting. I can set it up and transfer ownership to you."),
        ("Can the form send leads to my CRM?","Yes — directly to GoHighLevel, by email, or through a webhook or Zapier-style connector."),
        ("Do you write the copy?","Yes, in your voice, using only claims you can verify.")],
  related=["real-estate-lead-generation","realtor-website-design","real-estate-seo-audit","real-estate-crm-follow-up"],
  cta_h="Launch a page for your next campaign", cta_p="Tell me the goal — valuations, buyers or an open house — and the area.",
  keywords="real estate landing page; home valuation landing page; open house page; realtor landing page design",
 ),
 # ------------------------------------------------------------------ 8
 dict(
  slug="real-estate-seo-audit", name="SEO, AEO & GEO audit", icon="🔎",
  blurb="Technical and content audits for Realtor sites covering classic SEO, answer-engine (AEO) and generative-engine (GEO) visibility.",
  title="Real Estate SEO, AEO & GEO Audit for Realtor Websites | Abdur Rauf",
  desc="SEO, AEO and GEO audits for Realtor websites: technical SEO, local SEO, schema markup, Core Web Vitals and AI-search readiness, with a prioritised action list.",
  h1="Real estate SEO, AEO & GEO audit for Realtor websites",
  lede="People now find agents in Google, in map results and in AI assistants. An audit shows what stops your site from being understood, trusted and cited — and which fixes come first.",
  qa="A real estate SEO, AEO and GEO audit reviews your Realtor website’s technical health, local SEO signals, structured data, content and AI-search readiness, then delivers a prioritised list of fixes. SEO helps pages rank, AEO structures answers for search features and voice, and GEO makes your content easier for generative AI tools to understand and cite.",
  bullets=["Technical SEO & Core Web Vitals","Local SEO & Google Business Profile","Schema markup & entity consistency","AEO / GEO content structure","Prioritised fix list with owners"],
  sections=[
   ("what", "What the audit covers", """
<dl class="spec-grid">
<div class="spec"><dt>Technical SEO</dt><dd>Crawling, indexing, sitemaps, redirects, canonicals, mobile usability, speed</dd></div>
<div class="spec"><dt>Local SEO</dt><dd>Google Business Profile, NAP consistency, citations, reviews, location pages</dd></div>
<div class="spec"><dt>On-page</dt><dd>Titles, headings, internal links, image alt text, thin or duplicate content</dd></div>
<div class="spec"><dt>Structured data</dt><dd>RealEstateAgent, LocalBusiness, FAQPage, BreadcrumbList, Review</dd></div>
<div class="spec"><dt>AEO</dt><dd>Answer-first blocks, FAQs, definitions and step lists that suit featured answers</dd></div>
<div class="spec"><dt>GEO</dt><dd>Entity clarity, citations, author and brand signals, crawler access for AI search</dd></div>
</dl>"""),
   ("keyword", "Keyword research that follows demand", """
<p>I start from how clients actually search — “sell my house fast [city]”, “best realtor in [neighbourhood]”, “homes for sale near me” — and check relative interest and seasonality in Google Trends and Search Console before choosing page topics. Trends shows relative interest, not search volume, so I pair it with real query data from your own Search Console where available.</p>"""),
   ("ai", "What “AI search readiness” really means", """
<ul>
<li>Pages that answer a question in the first paragraph, then support it with detail</li>
<li>Consistent name, address, phone, license and service-area details everywhere you appear</li>
<li>Schema that states who you are, where you work and what you offer</li>
<li>Crawlers allowed in <code>robots.txt</code> and pages that render without JavaScript</li>
<li>Mentions and reviews on trustworthy third-party sites that models and search engines can cite</li>
</ul>
<p>Nobody can guarantee being cited by an AI assistant or ranking in a position; the audit improves the odds by removing obstacles. Details in <a href="../blog/geo-aeo-for-realtors.html">GEO and AEO for Realtors</a> and the <a href="../blog/real-estate-seo-checklist.html">real estate SEO checklist</a>.</p>"""),
   ("deliver", "What you receive", """
<ul>
<li>A written report in plain English with screenshots and examples</li>
<li>A prioritised list: quick wins this week, bigger fixes this quarter</li>
<li>Suggested page and content plan with target topics</li>
<li>Optional implementation by me, or a hand-off sheet for your developer</li>
</ul>"""),
  ],
  steps=[("Crawl","Full-site crawl and speed tests."),("Review","Local, on-page and schema review."),("Research","Topic and keyword opportunities."),("Report","Prioritised written action plan."),("Fix","Optional implementation and re-check.")],
  faqs=[("What is the difference between SEO, AEO and GEO?","SEO helps pages rank in search results. AEO (answer engine optimization) structures content so it can be used as a direct answer, in featured snippets or by voice assistants. GEO (generative engine optimization) makes content and brand signals easier for AI tools such as ChatGPT, Gemini and Perplexity to understand and cite."),
        ("Can you guarantee first-page rankings?","No. Rankings depend on competition, authority and many factors outside anyone’s control. The audit removes technical and content obstacles and builds a plan."),
        ("Do you offer a free audit?","Yes, a short checklist-style review of your site is available — request it on the free audit page. A full written audit is a paid deliverable."),
        ("Do you use Google Trends?","Yes, for relative interest and seasonality, combined with Search Console data when available.")],
  related=["realtor-website-design","real-estate-landing-pages","technical-seo-performance","real-estate-social-media-marketing"],
  cta_h="See what is holding your site back", cta_p="Send your website address and I will reply with the first three fixes I would make.",
  keywords="real estate seo audit; realtor seo; aeo geo seo; ai search optimization real estate; local seo realtor",
 ),
 # ------------------------------------------------------------------ 9
 dict(
  slug="real-estate-cold-email-outreach", name="Cold email outreach", icon="✉️",
  blurb="Compliant, plain-text cold email campaigns for agents, investors and lead sellers — domain setup, copy, sequences and reply handling.",
  title="Cold Email Outreach for Real Estate Agents & Investors | Abdur Rauf",
  desc="CAN-SPAM-compliant cold email outreach for real estate: domain warm-up, SPF/DKIM/DMARC, targeted lists, short sequences and reply management.",
  h1="Cold email outreach for real estate agents & investors",
  lede="Cold email works when it is relevant, honest and sent from a healthy domain. I set up the infrastructure, write short sequences and manage replies so that your outreach opens conversations without burning your reputation.",
  qa="I run compliant cold email outreach for real estate businesses: sending-domain setup (SPF, DKIM, DMARC), list building and verification, short plain-text sequences, opt-out handling and reply management, with interested prospects passed to you or booked on your calendar.",
  bullets=["Domain & mailbox setup and warm-up","Targeted, verified lists","Short plain-text sequences","Opt-out & CAN-SPAM compliance","Reply triage & calendar booking"],
  sections=[
   ("setup", "Infrastructure first", """
<ul>
<li>Separate sending domains so your main brand domain stays safe</li>
<li>SPF, DKIM and DMARC configured and tested</li>
<li>Gradual warm-up and sensible daily limits</li>
<li>Bounce monitoring and list verification before sending</li>
</ul>"""),
   ("copy", "Messages people will actually read", """
<p>Good outreach is short, specific and easy to decline. A typical sequence has three to four emails over two weeks, each adding one useful point and a clear question. Example angle for agents:</p>
<blockquote>“Hi Tiana — we received a seller valuation request for a single-family home in Romeoville, IL and are offering it to a limited number of agents. If you would like details, just reply and we can discuss next steps.”</blockquote>
<p>Every message uses true sender details, a real subject line, a physical postal address and a working opt-out, as the U.S. CAN-SPAM Act requires.</p>"""),
   ("who", "Who it suits", """
<ul>
<li>Agents and teams looking to reach referral partners, property managers or investors</li>
<li>Lead-selling businesses offering leads to agents (offers must be accurate and priced upfront)</li>
<li>Investors and wholesalers contacting owners through lawfully sourced lists</li>
</ul>
<p class="note">Outreach to consumers by phone or text has stricter rules than business email. I only work with lists you are entitled to use.</p>"""),
  ],
  steps=[("Plan","Audience, offer and compliance check."),("Setup","Domains, mailboxes, authentication."),("List","Build and verify the list."),("Send","Run short sequences with safe limits."),("Reply","Triage replies and book calls.")],
  faqs=[("Is cold email legal in the U.S.?","Business-to-business and permission-light email is allowed under CAN-SPAM when you identify yourself honestly, include a postal address and honour opt-outs promptly. Rules for calls and texts (TCPA) differ and are stricter."),
        ("Will my domain get blocked?","Risk is reduced, not removed, through authentication, warm-up, low volume, verified lists and relevant copy. Separate sending domains protect your main one."),
        ("Do you scrape lists?","I do not use lists that violate platform terms or privacy laws. I help you build lists from legitimate sources."),
        ("How are results measured?","Delivery, open and reply rates and meetings booked — reported without invented benchmarks.")],
  related=["real-estate-lead-generation","real-estate-crm-follow-up","real-estate-isa-inside-sales","real-estate-landing-pages"],
  cta_h="Open conversations with the right people", cta_p="Tell me who you want to reach and what you can offer them.",
  keywords="real estate cold email; cold email for realtors; investor outreach; email campaign real estate",
 ),
 # ------------------------------------------------------------------ 10
 dict(
  slug="real-estate-social-media-marketing", name="Social media marketing", icon="📱",
  blurb="Content planning, scheduling and community management for Realtors across Instagram, Facebook, LinkedIn, YouTube and TikTok.",
  title="Real Estate Social Media Marketing & Management | Abdur Rauf",
  desc="Social media management for Realtors: content calendar, listing posts, reels, captions, scheduling and community replies across Instagram, Facebook, LinkedIn, YouTube and TikTok.",
  h1="Real estate social media marketing & management",
  lede="Consistency beats perfection on social. I plan, create and schedule the posts that keep you visible — listings, local content, client stories and market updates — so your audience remembers you when they are ready to move.",
  qa="I manage Realtor social media: a monthly content calendar, listing and open-house posts, short video, captions and hashtags, scheduling, and replies to comments and messages, with enquiries logged to your CRM.",
  bullets=["Monthly content calendar","Listing, open-house & just-sold posts","Reels / Shorts with AI-assisted video","Captions, hashtags & scheduling","Comment and DM triage"],
  sections=[
   ("mix", "A content mix that works for agents", """
<ul>
<li><strong>Listings</strong> — just listed, price improvement, open house, just sold (with permission)</li>
<li><strong>Local</strong> — neighbourhood guides, events, restaurants and schools described factually</li>
<li><strong>Education</strong> — buyer and seller tips, process explainers, myth-busting</li>
<li><strong>Proof</strong> — reviews and client stories shared with consent</li>
<li><strong>Personal</strong> — the agent behind the brand</li>
</ul>"""),
   ("ops", "How it runs", """
<p>You approve the monthly calendar; I produce graphics and videos, write captions, schedule posts and respond to comments with approved answers. Enquiries move to your CRM or inbox the same day. Content follows platform policies, fair-housing rules and your brokerage’s advertising requirements.</p>"""),
   ("platforms", "Platforms", """
<p>Instagram and Facebook for local reach, LinkedIn for referrals and commercial work, YouTube Shorts and TikTok for short property video, and Google Business Profile posts for local search. See also <a href="ai-property-listing-videos.html">AI property listing videos</a> and <a href="facebook-marketplace-real-estate.html">Facebook Marketplace marketing</a>.</p>"""),
  ],
  steps=[("Brand","Voice, visuals and goals."),("Plan","Monthly calendar for approval."),("Create","Graphics, video and captions."),("Publish","Scheduled and monitored."),("Review","Monthly insights and tweaks.")],
  faqs=[("How many posts per week?","Most agents do well with three to five posts a week plus daily stories; we set the rhythm to your time and budget."),
        ("Do you run paid ads?","Organic management is the core. Paid campaigns (with Meta’s housing special ad category where required) can be scoped separately."),
        ("Will you post as me?","With your approval and access, yes — and every post follows the calendar you approved."),
        ("Can I see results?","You get a simple monthly report: reach, engagement, enquiries and top posts.")],
  related=["ai-property-listing-videos","facebook-marketplace-real-estate","real-estate-lead-generation","real-estate-seo-audit"],
  cta_h="Stay visible without living on your phone", cta_p="Tell me which platforms you use and how many listings you promote.",
  keywords="real estate social media management; realtor instagram; social media for real estate agents",
 ),
 # ------------------------------------------------------------------ 11
 dict(
  slug="real-estate-isa-inside-sales", name="Remote ISA / inside sales", icon="📞",
  blurb="Remote inside sales agent support: lead qualification, call and text follow-up, appointment setting and hot-lead hand-off.",
  title="Remote ISA (Inside Sales Agent) for Realtors | Abdur Rauf",
  desc="Remote ISA and lead manager support for Realtors: lead qualification, follow-up calls, SMS and email, appointment setting and CRM updates using your approved scripts.",
  h1="Remote ISA & inside sales support for Realtors",
  lede="An ISA turns raw enquiries into booked appointments so the agent can spend time with clients. I have worked as an ISA and real estate call agent on U.S. campaigns and can run that role remotely for you.",
  qa="As a remote inside sales agent (ISA) I qualify buyer and seller leads, follow up by call, SMS and email using your approved scripts, book appointments on your calendar, update the CRM and hand hot leads to you with notes.",
  bullets=["Lead qualification to your criteria","Call, SMS & email follow-up","Appointment setting","CRM notes & lead handoff","Daily or weekly activity summary"],
  sections=[
   ("role", "What an ISA does day to day", """
<ul>
<li>Responds to new leads quickly and qualifies timeline, motivation, location and financing status</li>
<li>Works through a follow-up plan for older and long-term leads</li>
<li>Books buyer consultations, listing appointments and showings</li>
<li>Updates records so you always know the next action for every contact</li>
<li>Flags hot leads and DNC requests immediately</li>
</ul>"""),
   ("boundaries", "Clear boundaries", """
<p>An ISA qualifies and schedules; the licensed agent advises, negotiates and represents. I do not give pricing advice or discuss contract terms. All calling and texting follows your scripts, consent records and applicable laws (including TCPA and Do-Not-Call rules). Calling hours overlap U.S. business hours by arrangement.</p>"""),
   ("tools", "Tools and reporting", """
<p>I work in your CRM, dialer and SMS tools (GoHighLevel, VoIP and SMS platforms), and share a short end-of-day or weekly summary with attempts, contacts, appointments set and issues to resolve.</p>"""),
  ],
  steps=[("Scripts","Your scripts and qualification criteria."),("Access","CRM, dialer and calendar set up."),("Pilot","A short pilot on a small lead set."),("Scale","Add leads and hours as results are clear."),("Report","Regular summaries and call notes.")],
  faqs=[("Do you work U.S. hours?","I work from Pakistan Standard Time and can overlap with U.S. business hours by agreement, for example evening PKT for U.S. mornings."),
        ("Can you make outbound calls?","Yes, using your approved scripts and a compliant dialer, and only to leads you are permitted to contact."),
        ("What is the cost?","Hourly or monthly retainer; see the pricing page. A one-month trial is available so you can judge the fit."),
        ("Can you also handle admin tasks?","Yes — inbox, calendar, data entry and spreadsheets can be combined with ISA hours.")],
  related=["real-estate-crm-follow-up","real-estate-lead-generation","real-estate-cold-email-outreach","mls-listing-management"],
  cta_h="Get leads called back the same day", cta_p="Share your lead volume and CRM and I will propose a pilot.",
  keywords="remote isa realtor; inside sales agent real estate; real estate lead manager; appointment setter real estate",
 ),
]

from data_services_more import MORE
SERVICES += MORE

BY_SLUG = {s["slug"]: s for s in SERVICES}
