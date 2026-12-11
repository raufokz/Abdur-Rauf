# -*- coding: utf-8 -*-
"""Blog / guide articles (trusted HTML bodies). Pages live in /blog/, so links use ../"""

DATE = "2026-12-11"

POSTS = [
 dict(
  slug="real-estate-seo-checklist", tag="SEO", read="7 min",
  title="Real Estate SEO Checklist for Realtors: 25 Fixes That Matter",
  desc="A practical real estate SEO checklist for Realtors: Google Business Profile, local pages, technical SEO, schema markup, Core Web Vitals, IDX pitfalls and reviews.",
  h1="Real estate SEO checklist for Realtors",
  excerpt="Google Business Profile, local pages, schema, speed and the IDX trap — a practical checklist you can work through in a weekend.",
  qa="Real estate SEO for Realtors comes down to five things: a verified Google Business Profile, one strong page per area you serve, a fast mobile site with clean technical SEO, structured data that identifies you as a local agent, and a steady stream of genuine reviews and local mentions.",
  body="""
<h2 id="gbp">1. Google Business Profile</h2>
<ul>
<li>Claim and verify your profile; choose “Real estate agent” as the primary category</li>
<li>Use the same name, address and phone number (NAP) you use on your website and directories</li>
<li>Set service areas, hours and a short description with your neighbourhoods</li>
<li>Add recent photos and post updates regularly</li>
<li>Ask every happy client for a review and reply to all reviews</li>
</ul>
<h2 id="local">2. Local pages that match how people search</h2>
<ul>
<li>Create one page per city or neighbourhood you want to be known for — not one page listing 40 areas</li>
<li>Include real local information: housing types, price ranges you have seen, commute notes, schools described factually, recent sales you represented</li>
<li>Add an obvious call to action: valuation, saved search or consultation</li>
<li>Link neighbourhood pages from your main navigation and from each other</li>
</ul>
<h2 id="technical">3. Technical SEO</h2>
<ul>
<li>HTTPS everywhere, one canonical version of each URL, no redirect chains</li>
<li>XML sitemap submitted in Google Search Console; <code>robots.txt</code> that does not block CSS, JS or images</li>
<li>Unique title (about 50–60 characters) and meta description for every page</li>
<li>One <code>h1</code> per page and a logical heading structure</li>
<li>Descriptive image file names and alt text; modern formats such as WebP</li>
<li>Fix broken links and soft-404s</li>
</ul>
<h2 id="speed">4. Speed and Core Web Vitals</h2>
<p>Google’s “good” thresholds are LCP under 2.5 seconds, INP under 200 milliseconds and CLS under 0.1. Large hero images, sliders, chat widgets and tracking scripts are the usual culprits on Realtor sites. Compress images, defer non-essential scripts and test on a mid-range phone, not your office computer.</p>
<h2 id="idx">5. The IDX trap</h2>
<p>Many IDX products show listings inside an iframe, which means the listing content often does not belong to your domain in search. Where your provider offers it, use a solution that creates crawlable, indexable property pages on your own domain, and still publish your own content — guides, neighbourhood pages and market notes — that no one else has.</p>
<h2 id="schema">6. Structured data</h2>
<ul>
<li><code>RealEstateAgent</code> or <code>LocalBusiness</code> on your home and contact pages with name, address, phone, area served, sameAs profiles</li>
<li><code>BreadcrumbList</code> on inner pages</li>
<li><code>FAQPage</code> where you genuinely answer questions (Google now shows FAQ rich results only for a limited set of sites, but the markup still describes your content clearly to machines)</li>
<li><code>Review</code> markup only for reviews you can show on the page and that follow Google’s guidelines</li>
</ul>
<h2 id="content">7. Content that earns links and citations</h2>
<ul>
<li>Local market updates you update on a schedule</li>
<li>Buyer and seller guides specific to your state’s process</li>
<li>Honest comparison pages: renting vs buying in your city, FHA vs conventional, first-time buyer programmes</li>
<li>Case-style posts about homes you helped sell, with client permission</li>
</ul>
<h2 id="track">8. Measure it</h2>
<p>Connect Google Search Console and Google Analytics, track form submits, calls and WhatsApp taps as conversions, and review queries monthly. Google Trends can show seasonality — for example when interest in “sell my house” rises in your area — so you publish before the peak, not during it.</p>
<p>If you would rather have someone else run through this list, I offer a <a href="../services/real-estate-seo-audit.html">real estate SEO, AEO and GEO audit</a> with a prioritised action plan. No one can promise rankings; the aim is to remove what is holding your site back.</p>""",
  faqs=[("How long does real estate SEO take to work?","Technical fixes can show effects within weeks, but ranking for competitive local terms usually takes several months of consistent work. Nobody can guarantee a position."),
        ("Do Realtors need a blog?","A blog is not mandatory, but local guides and market updates are the most reliable way to earn rankings for informational searches and to give AI assistants something to cite."),
        ("Is Google Business Profile more important than my website?","They work together. For map-pack and “near me” searches the profile is critical; the website supports it with relevance and trust.")],
  related=["geo-aeo-for-realtors","realtor-website-features-that-generate-leads"], svc=["real-estate-seo-audit","realtor-website-design"],
 ),
 dict(
  slug="geo-aeo-for-realtors", tag="GEO · AEO", read="8 min",
  title="GEO & AEO for Realtors: How to Get Cited by ChatGPT, Gemini and Google AI Overviews",
  desc="What GEO and AEO mean for Realtors and how to structure your website so AI assistants and answer engines can understand, trust and cite you. No hype, no guarantees.",
  h1="GEO and AEO for Realtors: getting cited by AI search",
  excerpt="Answer-first content, entity consistency, schema and crawler access — what actually helps AI assistants understand and cite a local agent.",
  qa="AEO (answer engine optimization) structures your content so it can be lifted as a direct answer. GEO (generative engine optimization) makes your brand, expertise and pages easy for AI tools such as ChatGPT, Gemini and Perplexity to understand and cite. For a Realtor that means clear answers, consistent local details, structured data and third-party proof — not tricks.",
  body="""
<h2 id="shift">What changed</h2>
<p>Buyers and sellers increasingly ask assistants questions such as “who is a good realtor in Katy for first-time buyers?” or “how much does it cost to sell a house in Texas?”. AI tools may answer directly and cite a few sources. Being understandable and trustworthy to those systems is a different job from ranking ten blue links — but the foundations overlap.</p>
<h2 id="definitions">SEO vs AEO vs GEO in one table</h2>
<table>
<tr><th>Term</th><th>Goal</th><th>What you do</th></tr>
<tr><td>SEO</td><td>Rank pages in search results</td><td>Technical health, relevant content, links, local signals</td></tr>
<tr><td>AEO</td><td>Be the direct answer (snippets, voice, answer boxes)</td><td>Question-style headings, a concise answer first, lists and tables</td></tr>
<tr><td>GEO</td><td>Be understood and cited by generative AI tools</td><td>Entity clarity, structured data, citations, crawler access, expert content</td></tr>
</table>
<h2 id="tactics">What helps in practice</h2>
<h3>Write answer-first pages</h3>
<p>Open each page with a two-to-three-sentence answer to the question the page targets, then expand. Use descriptive headings, short paragraphs, steps and tables. Date your content and show who wrote it.</p>
<h3>Make your entity unmistakable</h3>
<ul>
<li>Use the same name, brokerage, license number, phone and service area on your website, Google Business Profile, Zillow/Realtor.com profiles and social accounts</li>
<li>Add an About page with real credentials and link to your profiles using <code>sameAs</code> in structured data</li>
<li>Describe the areas you serve by name — cities, neighbourhoods and ZIP codes</li>
</ul>
<h3>Add structured data</h3>
<p>JSON-LD for <code>RealEstateAgent</code>, <code>Person</code>, <code>FAQPage</code>, <code>Article</code> and <code>BreadcrumbList</code> gives machines an unambiguous summary. It does not force a citation; it removes guesswork.</p>
<h3>Let crawlers in</h3>
<p>Do not block search and AI-search crawlers unintentionally in <code>robots.txt</code>, and make sure important content is in the HTML, not injected only by JavaScript. Whether to allow training crawlers is a business decision; allowing search crawlers is how assistants find you.</p>
<h3>Earn mentions beyond your own site</h3>
<p>Reviews, local news, community sponsorships, directory profiles and interviews give AI systems independent evidence that you exist and are trusted in your market.</p>
<h3>About llms.txt</h3>
<p>An <code>llms.txt</code> file is a proposed convention for giving language models a concise guide to your site. As far as publicly documented, major search and AI providers have not confirmed that they rely on it, so treat it as a harmless extra, not a ranking factor. This site publishes one anyway.</p>
<h2 id="honest">The honest bit</h2>
<p>No agency or tool can guarantee that an AI assistant will mention you. Models change, answers vary between users and sources are chosen by systems you cannot see. What you can control is whether your information is accurate, consistent, crawlable and genuinely useful.</p>
<p>If you want a review of your site against this checklist, request a <a href="../free-realtor-website-audit.html">free audit</a> or read about the <a href="../services/real-estate-seo-audit.html">SEO, AEO and GEO audit service</a>.</p>""",
  faqs=[("What is GEO in real estate?","Generative engine optimization is the practice of making a Realtor’s website and online presence easy for AI assistants to understand, trust and cite when users ask about local agents, markets or home-buying questions."),
        ("Is AEO different from SEO?","AEO is a part of modern SEO that focuses on giving concise, structured answers that search features and voice assistants can reuse."),
        ("Can I pay to be recommended by ChatGPT?","No. Assistants choose sources by their own systems. Improve clarity, consistency and third-party proof instead.")],
  related=["real-estate-seo-checklist","realtor-website-features-that-generate-leads"], svc=["real-estate-seo-audit","real-estate-landing-pages"],
 ),
 dict(
  slug="what-does-a-real-estate-virtual-assistant-do", tag="Operations", read="6 min",
  title="What Does a Real Estate Virtual Assistant Do? Tasks, Limits and Costs",
  desc="A clear guide to what a real estate virtual assistant can do for a Realtor, what must stay with a licensed agent, and how to start with a small trial.",
  h1="What does a real estate virtual assistant do?",
  excerpt="The tasks a remote assistant can safely own, the work that needs a licensee, and how to start small.",
  qa="A real estate virtual assistant handles the repeatable, non-licensed work behind an agent’s business: listing data entry, CRM updates, lead follow-up, scheduling, social media, marketing assets and website updates. Anything that needs a license — negotiating, giving advice or representing a client — stays with the agent.",
  body="""
<h2 id="tasks">Tasks a real estate VA can own</h2>
<ul>
<li><strong>Listings</strong>: collect details, prepare descriptions, enter or update listings where the brokerage authorizes it, organise photos</li>
<li><strong>CRM</strong>: clean contacts, update stages, set reminders, log calls and notes</li>
<li><strong>Lead follow-up</strong>: respond to new enquiries using your scripts, qualify and book appointments</li>
<li><strong>Marketing</strong>: social media posts, email newsletters, flyers, listing videos, Facebook Marketplace posts</li>
<li><strong>Website</strong>: update pages, add new listings, fix forms, light SEO tasks</li>
<li><strong>Admin</strong>: inbox, calendar, spreadsheets, transaction checklists</li>
</ul>
<h2 id="limits">What should stay with a licensed agent</h2>
<p>State real estate commissions publish guidance on what unlicensed assistants may do. As a general rule, activities such as negotiating, discussing contract terms, giving price opinions or representing a client require a license. Check your state’s rules and your brokerage’s policy, and write the boundary into your assistant’s instructions.</p>
<h2 id="how">How to start without risk</h2>
<ol>
<li>List five tasks you repeat every week and rank them by time spent</li>
<li>Pick two and write a short checklist or script for each</li>
<li>Start with a one-month trial and a small, reviewable scope</li>
<li>Meet weekly for 15 minutes to review work and adjust</li>
<li>Add tasks only when the first ones run without chasing</li>
</ol>
<h2 id="cost">What it costs</h2>
<p>Rates vary by skills and hours. My support starts from $10 per hour or a monthly retainer, and I offer a $100 one-month starter trial so you can judge the fit before committing. See <a href="../pricing.html">pricing</a> for details.</p>
<h2 id="dev">Why a developer-VA hybrid helps</h2>
<p>Because I also build websites and CRM integrations, a broken form or a failing automation is fixed rather than just reported. That is the difference described on the <a href="../services/real-estate-virtual-assistant.html">real estate virtual assistant page</a>.</p>""",
  faqs=[("Can a virtual assistant enter listings in the MLS?","Only when your brokerage authorizes it and local MLS rules allow it. The agent and brokerage remain responsible for accuracy and compliance."),
        ("How many hours does a Realtor need from a VA?","Many agents start with 10 to 20 hours a month on two or three recurring tasks and expand from there."),
        ("Is a VA different from an ISA?","An ISA focuses on lead conversion — calling, texting and booking appointments. A VA covers broader admin and marketing. Some people do both.")],
  related=["speed-to-lead-follow-up-cadence","facebook-marketplace-for-real-estate"], svc=["real-estate-virtual-assistant","real-estate-isa-inside-sales"],
 ),
 dict(
  slug="facebook-marketplace-for-real-estate", tag="Marketing", read="6 min",
  title="Facebook Marketplace for Real Estate: A Policy-Aware Listing Workflow",
  desc="How Realtors and property managers can use Facebook Marketplace for property listings without duplicate posts or policy trouble: workflow, photos, replies and tracking.",
  h1="Facebook Marketplace for real estate: a workflow that stays inside the rules",
  excerpt="Prepare, post, renew, reply and track — plus the policy and fair-housing points to check first.",
  qa="Facebook Marketplace can add local visibility for property listings if you follow Meta’s current Commerce Policies and housing rules. A reliable workflow is: verify account access, prepare accurate photos and copy, post one listing per property, renew rather than duplicate, reply fast with approved scripts and log every enquiry in your CRM.",
  body="""
<h2 id="check">1. Check what your account can do</h2>
<p>Property categories on Marketplace vary by country and account, and Meta updates its Commerce Policies from time to time. Read the current policy pages and confirm the listing type you want is available before you plan a campaign.</p>
<h2 id="prepare">2. Prepare the listing</h2>
<ul>
<li>Use your own, current photos with a clean cover image</li>
<li>Put price, beds, baths and area in the first lines; keep the facts identical to the MLS record</li>
<li>Avoid discriminatory language or steering — describe the property, not the “type of person” it suits</li>
<li>Check your MLS and brokerage rules about displaying listing data on third-party sites</li>
</ul>
<h2 id="post">3. Post once, renew carefully</h2>
<p>Duplicate listings can trigger removals. Edit or renew an existing listing instead of creating copies, and mark properties as pending or sold promptly.</p>
<h2 id="reply">4. Reply quickly</h2>
<p>Marketplace enquiries are often short (“Is this available?”). Use a friendly approved reply, ask one qualifying question and offer a showing time or a call. Move the conversation to your CRM or phone as soon as the person agrees.</p>
<h2 id="ads">5. Paid promotion needs the special category</h2>
<p>Ads for housing are subject to Meta’s Special Ad Category rules, which restrict targeting options. Keep paid campaigns separate from organic posting and follow the platform’s requirements.</p>
<h2 id="track">6. Track what happens</h2>
<p>Log the source (“Marketplace”) and the listing for every enquiry. After a month you will see which properties produced conversations and which need better photos or pricing.</p>
<p>I can run this workflow for you — see <a href="../services/facebook-marketplace-real-estate.html">Facebook Marketplace marketing for real estate</a>.</p>""",
  faqs=[("Can Realtors sell homes on Facebook Marketplace?","Meta allows certain property listings in supported regions under its policies. Verify the current rules for your account and local requirements before posting."),
        ("Why was my listing removed?","Common reasons are duplicate posts, misleading prices, prohibited content or a category mismatch. Review the removal notice and Meta’s policy page, then edit rather than repost.")],
  related=["what-does-a-real-estate-virtual-assistant-do","speed-to-lead-follow-up-cadence"], svc=["facebook-marketplace-real-estate","ai-property-listing-videos"],
 ),
 dict(
  slug="speed-to-lead-follow-up-cadence", tag="CRM", read="6 min",
  title="Speed to Lead: A Simple Follow-Up Cadence for Realtors (Template)",
  desc="A practical lead follow-up cadence for Realtors with timing, channels and message ideas, plus the consent and compliance points to respect.",
  h1="Speed to lead: a follow-up cadence Realtors can copy",
  excerpt="Minutes, hours, days and weeks — a plain follow-up plan with message ideas and compliance reminders.",
  qa="Respond to a new real estate lead within minutes, attempt a call the same day, then follow a spaced sequence of useful touches over several weeks before moving the contact to long-term nurture. Log every attempt in your CRM and respect consent and Do-Not-Call rules.",
  body="""
<h2 id="why">Why speed matters</h2>
<p>An enquirer who filled in a form is thinking about your area <em>now</em> and has often contacted other agents. Replying quickly generally improves your chance of starting a conversation — test your own numbers by comparing conversion for leads contacted within ten minutes and those contacted later.</p>
<h2 id="cadence">The cadence</h2>
<table>
<tr><th>When</th><th>Channel</th><th>Goal</th></tr>
<tr><td>Within minutes</td><td>Email (and SMS where consent exists)</td><td>Acknowledge and ask one easy question</td></tr>
<tr><td>Same day</td><td>Phone call + voicemail</td><td>Qualify timeline and motivation</td></tr>
<tr><td>Day 2</td><td>Email</td><td>Send something useful: matching listings or a valuation link</td></tr>
<tr><td>Day 4</td><td>Call or SMS</td><td>Offer a time to talk</td></tr>
<tr><td>Day 7</td><td>Email</td><td>Local market snapshot</td></tr>
<tr><td>Weeks 2–4</td><td>Weekly mixed touches</td><td>Stay helpful, not pushy</td></tr>
<tr><td>Month 2+</td><td>Monthly nurture</td><td>Newsletter, new listings, check-ins</td></tr>
</table>
<h2 id="messages">Message ideas</h2>
<ul>
<li><strong>First reply:</strong> “Hi [Name], thanks for reaching out about [address/area]. Are you hoping to move in the next 30 days or just exploring?”</li>
<li><strong>Useful touch:</strong> “Three homes just listed in [area] match what you described — want me to send them?”</li>
<li><strong>Soft close:</strong> “I will stop messages unless you want updates — reply YES to keep getting listings.”</li>
</ul>
<h2 id="rules">Compliance reminders</h2>
<ul>
<li>Get and record consent before marketing texts or autodialed calls; honour opt-outs immediately</li>
<li>Check the National Do-Not-Call Registry and state rules before calling</li>
<li>Include a clear unsubscribe and your postal address in marketing email (CAN-SPAM)</li>
<li>Keep scripts truthful; do not imply a relationship that does not exist</li>
</ul>
<h2 id="automate">What to automate and what not to</h2>
<p>Automate the first acknowledgement, task creation and stale-lead alerts. Keep calls and replies to questions human. I set this up in GoHighLevel and other CRMs — see <a href="../services/real-estate-crm-follow-up.html">CRM setup and lead follow-up</a> or the <a href="../services/real-estate-isa-inside-sales.html">remote ISA service</a>.</p>""",
  faqs=[("How many times should I follow up with a real estate lead?","Many agents use six to eight touches in the first few weeks, then move the contact to monthly nurture. Adjust by lead source and the person’s replies."),
        ("Should I text every lead?","Only where you have the consent required for marketing messages, and always with a way to opt out.")],
  related=["what-does-a-real-estate-virtual-assistant-do","real-estate-cold-email-guide"], svc=["real-estate-crm-follow-up","real-estate-isa-inside-sales"],
 ),
 dict(
  slug="real-estate-cold-email-guide", tag="Outreach", read="7 min",
  title="Cold Email for Real Estate Agents: A CAN-SPAM-Safe Guide",
  desc="How to run cold email outreach for real estate without burning your domain: setup, lists, copy examples, CAN-SPAM rules and reply handling.",
  h1="Cold email for real estate: a compliant, practical guide",
  excerpt="Authentication, lists, short copy and the CAN-SPAM requirements that keep outreach legal and deliverable.",
  qa="Cold email for real estate works when you send from an authenticated, separate domain, write short and truthful messages, use lawfully sourced lists and honour every opt-out. In the U.S., CAN-SPAM requires accurate sender details, a non-deceptive subject line, a physical postal address and a working unsubscribe.",
  body="""
<h2 id="setup">1. Infrastructure</h2>
<ul>
<li>Send from a separate domain that resembles your brand so your main domain is protected</li>
<li>Set up SPF, DKIM and DMARC; Gmail and Yahoo require authentication and easy unsubscribe from bulk senders, and keep spam complaint rates low</li>
<li>Warm mailboxes gradually and keep daily volume modest</li>
</ul>
<h2 id="lists">2. Lists</h2>
<p>Build lists from legitimate sources, verify addresses before sending and remove bounces quickly. Segment by audience: agents, investors, property managers or past clients each need a different message.</p>
<h2 id="copy">3. Copy that respects the reader</h2>
<ul>
<li>Subject lines that describe the email, not trick the reader</li>
<li>Two to five short sentences, one clear question</li>
<li>Plain text, no heavy images, limited links</li>
<li>Personalise with a real detail, not a mail-merge guess</li>
</ul>
<p>Example for lead-sharing:</p>
<blockquote>Subject: Seller valuation request — Romeoville, IL 60446<br>Hi Tiana, we received a seller valuation request for a single-family home (1 bed, 1 bath, excellent condition, selling ASAP) and are offering it to a limited number of agents. If you would like to discuss, reply to this email and we will share terms. — Abdur Rauf</blockquote>
<h2 id="law">4. What CAN-SPAM requires</h2>
<ul>
<li>Do not use false or misleading header information or subject lines</li>
<li>Identify the message as an advertisement where required</li>
<li>Include a valid physical postal address</li>
<li>Provide a clear way to opt out and honour requests within 10 business days</li>
<li>You remain responsible even if someone else sends the email for you</li>
</ul>
<p class="note">This is general information, not legal advice. State laws and rules for calls and texts differ.</p>
<h2 id="followup">5. Sequence and replies</h2>
<p>Three to four emails over about two weeks, each adding one useful point. Reply to positive responses within the hour and move them to your CRM. See <a href="../services/real-estate-cold-email-outreach.html">cold email outreach for real estate</a> if you want this run for you.</p>""",
  faqs=[("How many cold emails should I send a day?","Start low — a few dozen per mailbox per day — and increase slowly while watching bounces and replies."),
        ("Is it OK to email agents about leads I want to sell them?","Business email is allowed under CAN-SPAM if you follow its rules and your offer is accurate. Be clear about what is offered and how pricing works.")],
  related=["speed-to-lead-follow-up-cadence","real-estate-seo-checklist"], svc=["real-estate-cold-email-outreach","real-estate-lead-generation"],
 ),
 dict(
  slug="realtor-website-features-that-generate-leads", tag="Web design", read="8 min",
  title="Realtor Website Features That Actually Generate Leads (and Ones That Don’t)",
  desc="The Realtor website features that capture leads — search, property cards, valuation forms, calculators, maps, sticky CTAs — plus design effects worth using and ones to skip.",
  h1="Realtor website features that actually generate leads",
  excerpt="From floating search panels to mortgage calculators: what to build, what to keep subtle and what slows you down.",
  qa="The Realtor website features that most reliably produce leads are a fast mobile experience, a prominent search or valuation form, image-first property cards, a sticky call-to-action, neighbourhood content and a clear agent profile. Visual effects should support those goals and never slow the page.",
  body="""
<h2 id="hero">Hero and search</h2>
<ul>
<li>Full-screen or split-screen hero with a clear promise and one main action</li>
<li>Floating or glass search panel with Buy / Rent / Sell tabs, location suggestions, price range and beds</li>
<li>Mobile bottom search sheet so thumbs can reach everything</li>
</ul>
<h2 id="cards">Property cards</h2>
<ul>
<li>Image-first cards with price badge, status badges (Featured, Open House, Pending) and key facts</li>
<li>Hover zoom, save-to-favourites heart, quick-view modal and compare</li>
<li>Responsive grid, horizontal scroll rows for “similar homes” and a sticky map on desktop</li>
</ul>
<h2 id="details">Property detail pages</h2>
<ul>
<li>Full-width gallery with lightbox and optional video or 360° tour</li>
<li>Sticky inquiry or “Schedule viewing” card</li>
<li>Mortgage calculator, neighbourhood information and similar listings</li>
</ul>
<h2 id="trust">Trust and agent presence</h2>
<ul>
<li>Overlapping agent card with photo, license number, brokerage and reviews</li>
<li>Recent sales and testimonials linked to their source</li>
<li>Schedule consultation and WhatsApp or click-to-call buttons</li>
</ul>
<h2 id="effects">Design effects: use with restraint</h2>
<p>Scroll reveals, subtle parallax, glass panels, gradient overlays, micro-interactions and smooth page transitions can make a site feel premium. Rules I follow:</p>
<ul>
<li>Respect the “reduce motion” setting and never hide content behind an animation</li>
<li>Keep images compressed and lazy-loaded; avoid autoplaying heavy video on mobile</li>
<li>Prefer CSS and small scripts over large animation libraries unless a feature needs them</li>
<li>Check Core Web Vitals after every effect you add</li>
</ul>
<p>See these patterns in the <a href="../realtor-website-demo.html">interactive Realtor website demo</a>, then read about <a href="../services/realtor-website-design.html">Realtor website design and management</a>.</p>""",
  faqs=[("Which feature produces the most leads?","Usually a clear valuation or search form combined with fast mobile performance and a persistent way to contact you."),
        ("Do animations hurt SEO?","Not by themselves. Heavy scripts and layout shifts can hurt Core Web Vitals, which are a ranking input. Keep effects lightweight.")],
  related=["real-estate-seo-checklist","geo-aeo-for-realtors"], svc=["realtor-website-design","real-estate-landing-pages"],
 ),
]
BY_SLUG = {p["slug"]: p for p in POSTS}
