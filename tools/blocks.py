"""Reusable homepage / inner-page content blocks (How I work, AI, asks, lead-board demo, desk, locked work).
Each function returns an HTML string. P is the relative path prefix back to the site root ('' or '../')."""
from html import escape as esc


def _head(kicker, h2, soft="", p="", center=False):
    s = f'<br><span class="soft">{soft}</span>' if soft else ""
    pp = f"<p>{p}</p>" if p else ""
    return f'<div class="blk-h reveal{" center" if center else ""}"><span class="kicker">{kicker}</span><h2>{h2}{s}</h2>{pp}</div>'


def blk_how(P=""):
    steps = [
        ("01", "Find the real leak", "Analytics shows where people drop off. A few real conversations and page recordings show why.",
         '<div class="vz vz-funnel" aria-hidden="true"><i style="--w:100%"></i><i style="--w:74%"></i><i class="leak" style="--w:26%"></i><i style="--w:20%"></i></div>'),
        ("02", "Bet small", "One idea, the smallest change that could prove it, and one number we agree on before I start.",
         '<div class="vz vz-ab" aria-hidden="true"><span>A: long form</span><span class="win">B: short form ✓</span></div>'),
        ("03", "Ship it properly", "Mobile checked, forms tested, tracking on, backup taken. A rushed change gives you a wrong answer.",
         '<ul class="vz vz-check" aria-hidden="true"><li>Mobile checked</li><li>Form tested</li><li>Tracking on</li></ul>'),
        ("04", "Keep or kill", "What works stays. What does not gets written down and removed, my own ideas included.",
         '<div class="vz vz-kk" aria-hidden="true"><span class="k">✓ Short form</span><span class="x">✕ Auto popup</span><span class="k">✓ Clear price</span></div>'),
    ]
    cards = "".join(f'<article class="how-card reveal"><span class="how-n">{n}</span>{v}<h3>{t}</h3><p>{d}</p></article>' for n, t, d, v in steps)
    ship = ('<div class="ship reveal" data-ship><div class="ship-h"><b>Go-live checklist</b><span>sample</span></div><ul>'
            '<li>Mobile layout checked<i></i></li><li>Contact form sends to your inbox<i></i></li><li>Page speed checked<i></i></li>'
            '<li>Tracking and analytics on<i></i></li><li>Backup saved before the change<i></i></li></ul>'
            '<button class="btn btn-ink" type="button" data-ship-run>Go live</button>'
            '<p class="ship-msg" aria-live="polite">Nothing goes live until every box is ticked.</p></div>')
    return (f'<section class="blk" id="how">{_head("How I work", "Find the leak.", "Fix it. Keep what works.", "The same four steps on every Realtor website, CRM and funnel I touch.")}'
            f'<div class="how-grid">{cards}</div><div class="how-ship">{ship}<div class="how-note reveal"><h3>Before it goes live, it goes through this.</h3>'
            f'<p>A change is not finished when it looks right on my screen. It is finished when it works on a phone, the form reaches you, and you can undo it. Press the button to see the routine.</p></div></div></section>')


def blk_ai(P=""):
    cards = [("🧭", "I direct, it drafts", "AI writes the first version. I set the goal, give it the facts and edit the result."),
             ("🔍", "I know the limits", "Models guess. I check addresses, prices, names and claims against the real listing before anything goes out."),
             ("✋", "Every decision is mine", "Wording, offers and what gets published stay a human call, yours and mine."),
             ("🎯", "The bar does not move", "If it reads like a robot wrote it, it does not ship.")]
    cc = "".join(f'<article class="ai-card reveal"><span class="ai-i" aria-hidden="true">{i}</span><h3>{t}</h3><p>{d}</p></article>' for i, t, d in cards)
    return (f'<section class="blk blk-dark-wrap" id="ai"><div class="blk-panel">{_head("AI at work", "AI is my co-pilot.", "The judgement is still mine.", "I use AI to move faster on drafts, listing copy, scripts and property videos. I read every line before it reaches a client.")}'
            f'<div class="ai-grid">{cc}</div>'
            '<div class="ai-ex reveal"><span class="ai-tag">Example</span><p class="ai-before"><small>Generic AI draft</small>Beautiful home in a great location! Do not miss out!</p>'
            '<p class="ai-arrow" aria-hidden="true">↓ after my edit</p><p class="ai-after"><small>What gets published</small>3 bed, 2 bath, fenced yard, ten minutes from the school. Book a Saturday tour.</p></div>'
            f'<p class="blk-more reveal"><a class="btn btn-accent" href="{P}services/ai-property-listing-videos.html">See AI property videos →</a></p></div></section>')


def blk_asks(P=""):
    pairs = [("“My leads die in a spreadsheet.”", "I move them into a CRM with automatic follow-up reminders."),
             ("“Nobody calls back fast enough.”", "Instant text and email replies first, then a call task for a human."),
             ("“My website looks old and slow.”", "A fast, mobile-first rebuild with one clear call to action per page."),
             ("“I have no time to post listings.”", "I handle MLS entry, property descriptions and the social posts."),
             ("“We get visitors but no enquiries.”", "Shorter forms, a clearer offer and tracking to see where people drop."),
             ("“I need help I can trust remotely.”", "A written scope, regular updates and a small paid trial first.")]
    pc = "".join(f'<article class="ask reveal"><p class="ask-q">{q}</p><p class="ask-a"><b>What I do:</b> {a}</p></article>' for q, a in pairs)
    fun = [("“Can the logo be bigger?”", "Yes. And then we talk about the headline."),
           ("“Make it pop.”", "Pop is not a spec. I will find out what you mean."),
           ("“Just one tiny change.”", "I will tell you which of the fourteen it really is."),
           ("“Can we launch tonight?”", "Possible. After a backup and a mobile check."),
           ("“Like Zillow, but cheaper.”", "Same trust, smaller scope. I will show you what to cut."),
           ("“A popup on every page!”", "On one page. After a few seconds. With a close button.")]
    fc = "".join(f'<button class="flip reveal" type="button" aria-pressed="false" aria-label="{esc(q)} Tap to see my reply."><span class="flip-in"><span class="flip-f" style="--bg:{bg}"><span><small>Client says</small><h3>{q}</h3></span></span><span class="flip-b"><small>I say</small><p>{a}</p></span></span></button>'
                 for (q, a), bg in zip(fun, ["var(--accent-soft)", "var(--yellow)", "var(--mint)", "var(--tile)", "var(--accent-soft)", "var(--yellow)"]))
    return (f'<section class="blk" id="asks">{_head("Real asks", "Things I hear every week.", "And what I do about them.", "Plain problems from Realtors and teams, with the plain fix.")}'
            f'<div class="ask-grid">{pc}</div>'
            f'<div class="blk-h reveal" style="margin-top:56px"><span class="kicker">Just for fun</span><h3 class="blk-h3">Requests that make me smile.</h3><p>Tap a card to see my reply.</p></div>'
            f'<div class="flips sm">{fc}</div></section>')


def blk_demo(P=""):
    ui = ('<div class="demo-ui reveal" aria-label="Sample lead board">'
          '<div class="du-top"><i></i><i></i><i></i><span>Lead board, sample data</span><b>3 follow-ups due</b></div>'
          '<div class="du-cols">'
          '<div class="du-col"><h4>New</h4><div class="du-card"><b>Jordan C.</b><small>Buyer, asked about a 3 bed</small><em class="chip">Text sent in 2 min</em></div>'
          '<div class="du-card"><b>Priya S.</b><small>Seller, wants a valuation</small><em class="chip warn">Call today</em></div></div>'
          '<div class="du-col"><h4>Contacted</h4><div class="du-card"><b>Marcus T.</b><small>Investor, off-market list</small><em class="chip">Email opened</em></div>'
          '<div class="du-card"><b>Elena R.</b><small>Buyer, replied to text</small><em class="chip warn">Reply due</em></div></div>'
          '<div class="du-col"><h4>Tour booked</h4><div class="du-card done"><b>Sam W.</b><small>Buyer, Oak Lane</small><em class="chip ok">Sat 11:00 ✓</em></div></div></div>'
          '<div class="du-thread"><p class="bub bot">Hi Jordan, thanks for asking about the 3 bed on Oak Lane. Would a tour this weekend help?</p>'
          '<p class="bub me">Saturday morning works.</p><p class="bub bot">Booked for Saturday 11:00. I will text a reminder the day before.</p></div>'
          '<div class="du-steps" aria-hidden="true"><span>Sent</span><span>Delivered</span><span>Replied</span><span>Booked</span></div></div>')
    left = (f'<div class="demo-text">{_head("Follow-up, visible", "What fast follow-up", "looks like.", "New enquiries get a reply in minutes, every lead has a next step, and nothing sits unanswered over the weekend.")}'
            '<ul class="ticks reveal"><li>Instant text and email reply to every new lead</li><li>Clear stages so you see who needs a call</li><li>Reminders for tours, offers and check-ins</li></ul>'
            f'<p class="blk-more reveal"><a class="btn btn-ink" href="{P}services/real-estate-crm-follow-up.html">CRM and follow-up service →</a></p>'
            '<p class="demo-note">Sample data for illustration. Not a real client or result.</p></div>')
    return f'<section class="blk" id="followup"><div class="demo-grid">{left}{ui}</div></section>'


def blk_desk(P=""):
    items = [("🐘", "PHP and Laravel", "Back ends that stay tidy."), ("⚛️", "React", "Interfaces that respond."), ("🌐", "WordPress", "Sites you can edit yourself."),
             ("🅰️", "Angular", "Single page apps."), ("🗄️", "MySQL", "Data with a proper schema."), ("📞", "GoHighLevel", "CRM and follow-up."),
             ("🏠", "MLS", "Listings, entered right."), ("🔎", "Technical SEO", "Found by search and AI."), ("📣", "Meta Ads", "Ads with one clear goal."),
             ("🐙", "GitHub", "Every change tracked."), ("☁️", "Vercel and Netlify", "Deploy on push."), ("🫖", "Chai", "Fuel. Non-negotiable."), ("🎧", "Focus music", "Deep work mode.")]
    ch = "".join(f'<button class="dchip" type="button" data-tip="{esc(t)}: {esc(d)}"><span aria-hidden="true">{i}</span>{esc(t)}</button>' for i, t, d in items)
    return (f'<section class="blk" id="desk">{_head("My desk", "Everything in its place.", "Mostly.", "The tools I use every week. Drag them around, make a mess, then tidy up.")}'
            f'<div class="desk reveal" data-desk><div class="desk-bar"><button class="btn btn-ink" type="button" data-desk-mess>Make a mess</button><button class="btn btn-ghost" type="button" data-desk-tidy>Tidy up</button>'
            f'<span class="desk-tip" data-desk-tip aria-live="polite">Tap or hover a tool to see what I use it for.</span></div><div class="desk-board" data-desk-board>{ch}</div></div></section>')


def blk_locked(P=""):
    return ('<section class="blk blk-slim" id="locked"><div class="lock reveal" data-lock><div class="lock-ic" aria-hidden="true">🔒</div><div class="lock-body"><h3>Locked, for now.</h3>'
            '<p>Some client builds sit behind a login or an NDA. Ask me for a private walkthrough.</p>'
            '<form class="lock-f" autocomplete="off"><label class="sr-only" for="lockpw">Password</label><input id="lockpw" type="password" placeholder="Password" autocomplete="off"><button class="btn btn-ink" type="submit">Unlock</button></form>'
            '<p class="lock-msg" aria-live="polite"></p>'
            '<a class="lock-ask" href="mailto:rauforakzai10@gmail.com?subject=Private%20walkthrough%20request">No password? Ask me for one ↗</a></div></div></section>')
