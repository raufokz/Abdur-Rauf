/* =========================================================
   Abdur Rauf — Studio portfolio interactions
   ========================================================= */
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- toast + copy email ---------- */
  const toast = $('#toast');
  let toastT;
  const showToast = (msg) => {
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastT);
    toastT = setTimeout(() => toast.classList.remove('show'), 1800);
  };
  $$('[data-copy]').forEach((btn) => btn.addEventListener('click', async () => {
    const v = btn.dataset.copy;
    try { await navigator.clipboard.writeText(v); showToast('Email copied ✓'); }
    catch { location.href = 'mailto:' + v; }
  }));

  /* ---------- mobile menu ---------- */
  const menuBtn = $('#menuBtn'), mobileNav = $('#mobileNav');
  const setMenu = (open) => {
    menuBtn.setAttribute('aria-expanded', open);
    mobileNav.classList.toggle('open', open);
    document.body.style.overflow = open ? 'hidden' : '';
  };
  menuBtn.addEventListener('click', () => setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'));
  $$('a', mobileNav).forEach((a) => a.addEventListener('click', () => setMenu(false)));

  /* ---------- active nav link ---------- */
  const navLinks = $$('.nav-pill a');
  const spy = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      navLinks.forEach((a) => a.classList.toggle('is-active', a.getAttribute('href') === '#' + e.target.id));
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  $$('main section[id]').forEach((s) => spy.observe(s));

  /* ---------- reveal on scroll ---------- */
  const rev = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); rev.unobserve(e.target); } });
  }, { threshold: 0.15 });
  $$('.reveal').forEach((el, i) => { el.style.transitionDelay = (i % 3) * 70 + 'ms'; rev.observe(el); });

  /* ---------- scroll-lit intro words ---------- */
  const lit = $('#lit');
  if (lit) {
    const wrapWords = (node) => {
      [...node.childNodes].forEach((n) => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            const s = document.createElement('span'); s.className = 'w'; s.textContent = part; frag.appendChild(s);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) wrapWords(n);
      });
    };
    wrapWords(lit);
    const words = $$('.w', lit);
    const tags = $$('.tag', lit);
    const update = () => {
      const r = lit.getBoundingClientRect();
      const vh = innerHeight;
      const p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
      const n = Math.round(p * words.length);
      words.forEach((w, i) => w.classList.toggle('on', i < n));
      tags.forEach((t) => t.classList.toggle('on', t.querySelector('.w.on') !== null));
    };
    addEventListener('scroll', update, { passive: true });
    update();
  }

  /* ---------- hero parallax on floating labels ---------- */
  const stage = $('#stage');
  if (stage && !reduce && matchMedia('(pointer: fine)').matches) {
    const floats = $$('[data-depth]', stage);
    stage.addEventListener('pointermove', (e) => {
      const r = stage.getBoundingClientRect();
      const dx = (e.clientX - r.left) / r.width - 0.5;
      const dy = (e.clientY - r.top) / r.height - 0.5;
      floats.forEach((el) => {
        const d = +el.dataset.depth;
        el.style.translate = `${-dx * d}px ${-dy * d}px`;
      });
    });
  }

  /* ---------- dot-drawn portrait (canvas halftone) ---------- */
  const canvas = $('#portrait');
  if (canvas) {
    const ctx = canvas.getContext('2d');
    const img = new Image();
    img.src = 'assets/images/my-images/Profile.png';
    let dots = [], W = 0, H = 0, dpr = 1, mouse = { x: -9999, y: -9999 }, raf = null, start = 0;

    const build = () => {
      const rect = canvas.getBoundingClientRect();
      if (!rect.width) return;
      dpr = Math.min(devicePixelRatio || 1, 2);
      W = canvas.width = Math.round(rect.width * dpr);
      H = canvas.height = Math.round(rect.height * dpr);
      const step = Math.max(3.6, rect.width / 140) * dpr;      // grid spacing
      const cols = Math.floor(W / step), rows = Math.floor(H / step);
      const off = document.createElement('canvas');
      off.width = cols; off.height = rows;
      const o = off.getContext('2d', { willReadFrequently: true });
      o.drawImage(img, 0, 0, cols, rows);
      const data = o.getImageData(0, 0, cols, rows).data;
      dots = [];
      for (let y = 0; y < rows; y++) {
        for (let x = 0; x < cols; x++) {
          const i = (y * cols + x) * 4;
          const r = data[i] / 255, g = data[i + 1] / 255, b = data[i + 2] / 255;
          const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
          const lum = 0.2126 * r + 0.7152 * g + 0.0722 * b;
          const sat = mx === 0 ? 0 : (mx - mn) / mx;
          // drop the flat grey studio backdrop
          if (sat < 0.16 && lum > 0.15 && lum < 0.42) continue;
          // soft oval vignette + fade out at the bottom
          const nx = x / cols - 0.5, ny = y / rows - 0.42;
          const oval = Math.sqrt((nx / 0.42) ** 2 + (ny / 0.6) ** 2);
          let fade = 1 - Math.max(0, (oval - 0.7) / 0.35);
          fade *= 1 - Math.max(0, (y / rows - 0.78) / 0.22);
          if (fade <= 0.02) continue;
          const t = Math.min(1, Math.pow(1 - Math.min(1, lum * 1.05), 0.95) * 1.08);
          const rad = (step * 0.56) * t * fade;
          if (rad < 0.35 * dpr) continue;
          const px = x * step + step / 2, py = y * step + step / 2;
          dots.push({
            bx: px, by: py, x: px + (Math.random() - 0.5) * W * 0.6, y: py + (Math.random() - 0.5) * H * 0.6,
            vx: 0, vy: 0, r: rad, d: Math.random() * 400,
          });
        }
      }
      if (reduce) dots.forEach((p) => { p.x = p.bx; p.y = p.by; });
      start = performance.now();
      kick();
    };

    const draw = (now) => {
      ctx.clearRect(0, 0, W, H);
      const t = now - start;
      let moving = false;
      const R = 70 * dpr;
      ctx.fillStyle = '#141414';
      ctx.beginPath();
      for (const p of dots) {
        if (t > p.d || reduce) {
          let ax = (p.bx - p.x) * 0.06, ay = (p.by - p.y) * 0.06;
          const dx = p.x - mouse.x, dy = p.y - mouse.y, dist = Math.hypot(dx, dy);
          if (dist < R) { const f = (1 - dist / R) * 3.2 * dpr; ax += (dx / (dist || 1)) * f; ay += (dy / (dist || 1)) * f; }
          p.vx = (p.vx + ax) * 0.8; p.vy = (p.vy + ay) * 0.8;
          p.x += p.vx; p.y += p.vy;
          if (Math.abs(p.vx) + Math.abs(p.vy) > 0.02 || Math.abs(p.x - p.bx) > 0.3) moving = true;
        } else moving = true;
        ctx.moveTo(p.x + p.r, p.y);
        ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      }
      ctx.fill();
      raf = moving ? requestAnimationFrame(draw) : null;
    };
    const kick = () => { if (!raf) raf = requestAnimationFrame(draw); };

    canvas.addEventListener('pointermove', (e) => {
      const r = canvas.getBoundingClientRect();
      mouse.x = (e.clientX - r.left) * dpr; mouse.y = (e.clientY - r.top) * dpr;
      kick();
    });
    canvas.addEventListener('pointerleave', () => { mouse.x = mouse.y = -9999; kick(); });
    img.onload = build;
    let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(build, 200); });
  }

  /* ---------- process tabs ---------- */
  const steps = $$('.step'), panes = $$('.pane');
  const titles = [
    ['inbox — new client brief', '5 new requests'],
    ['plan.md — scope & quote', '3 / 5 done'],
    ['LeadController.php', 'Laravel 11'],
    ['terminal — deploy', 'live ✓'],
    ['monitor — after launch', 'all green'],
  ];
  let stepIdx = 0, autoT;
  const setStep = (i, user) => {
    stepIdx = i;
    steps.forEach((s, j) => { s.classList.toggle('is-on', j === i); s.setAttribute('aria-selected', j === i); });
    panes.forEach((p, j) => p.classList.toggle('is-on', j === i));
    $('#winTitle').textContent = titles[i][0];
    $('#winBadge').textContent = titles[i][1];
    if (i === 4) buildBars();
    if (user) clearInterval(autoT);
  };
  steps.forEach((s, i) => s.addEventListener('click', () => setStep(i, true)));
  const win = $('.window');
  if (win && !reduce) {
    const io = new IntersectionObserver(([e]) => {
      clearInterval(autoT);
      if (e.isIntersecting) autoT = setInterval(() => setStep((stepIdx + 1) % steps.length), 4200);
    }, { threshold: 0.4 });
    io.observe(win);
    win.addEventListener('pointerenter', () => clearInterval(autoT));
  }
  function buildBars() {
    const bars = $('#bars');
    bars.innerHTML = Array.from({ length: 30 }, (_, i) => {
      const h = i === 11 ? 62 : 82 + Math.round(Math.random() * 18);
      return `<i class="${i === 11 ? 'warn' : ''}" style="height:${h}%;animation-delay:${i * 18}ms"></i>`;
    }).join('');
  }

  /* ---------- projects ---------- */
  const P = 'assets/images/projects/';
  const SH = P + 'shots/';
  // t = filter tags: realestate | php | wordpress | js | business
  const projects = [
    { name: 'OmniReferral', cat: 'Laravel · Lead engine', t: ['realestate', 'php'], img: P + 'omnireferral.webp', link: 'case-studies/omnireferral.html', tech: ['Laravel', 'PHP', 'MySQL', 'Bootstrap'], desc: 'Buyer & seller lead platform. A four-step intake qualifies each request, then routes it by ZIP code to the right agent’s dashboard.', featured: true, caseStudy: true },
    { name: 'iProply', cat: 'Core PHP · Property search', t: ['realestate', 'php'], img: P + 'iproply.webp', link: 'case-studies/iproply.html', tech: ['PHP', 'MySQL', 'JavaScript'], desc: 'Homes for sale and rent — filter by location, type, buy-or-rent and price, or connect directly with a local agent.', caseStudy: true },
    { name: 'LeadVault', cat: 'Lead marketplace', t: ['realestate', 'js'], img: SH + 'leadvault.jpg', link: 'https://axis.axisreferral.com', tech: ['Marketplace', 'Credits', 'ZIP search'], desc: 'Buy verified, TCPA-documented motivated-seller leads by county and ZIP in 60 seconds. No contracts, no sales calls.' },
    { name: 'PakFix.pk', cat: 'PHP · AI service platform', t: ['php', 'business'], img: SH + 'pakfix.jpg', link: 'https://pakfix.pk', tech: ['PHP', 'AI diagnosis', 'Marketplace'], desc: 'Describe a repair problem, get an instant AI diagnosis and upfront estimate, then book identity-verified local pros across Pakistan.' },
    { name: 'DealsDown', cat: 'WordPress · Real estate SaaS', t: ['realestate', 'wordpress'], img: SH + 'dealsdown.jpg', link: 'https://dealsdown.com', tech: ['WordPress', 'Lead flow', 'Follow-up'], desc: 'AI intelligence, professional callers and automated follow-up so realtors, wholesalers and brokers secure every seller lead.' },
    { name: 'Relowcaters', cat: 'PHP · Real estate ecosystem', t: ['realestate', 'php'], img: SH + 'relowcaters.jpg', link: 'https://relowcaters.com', tech: ['PHP', 'Directory', 'Quotes'], desc: 'One platform connecting people with real estate pros, mortgage providers, home services and virtual assistants.' },
    { name: 'TheScamAdvisor', cat: 'PHP · Trust & safety', t: ['php'], img: SH + 'thescamadvisor.jpg', link: 'https://thescamadvisor.com', tech: ['PHP', 'WHOIS', 'SSL checks'], desc: 'Website reputation checker — trust ratings, SSL history, WHOIS records and verified reviews before you browse or buy.' },
    { name: 'Aesyrix', cat: 'WordPress · Company site', t: ['wordpress', 'business'], img: SH + 'aesyrix.jpg', link: 'https://aesyrix.com', tech: ['WordPress', 'SEO', 'Performance'], desc: 'Site for the software development & digital marketing company where I lead technical operations.' },
    { name: 'Open Referral', cat: 'Web app · Referrals', t: ['realestate', 'js'], img: P + 'open-referral.webp', link: 'https://openreferral.us', tech: ['Web app', 'PHP', 'MySQL'], desc: 'Referral platform connecting buyers, sellers and agents — exclusive leads in each agent’s own ZIP codes, under tiered plans.' },
    { name: 'Open Referral Portal', cat: 'PHP · Admin dashboard', t: ['realestate', 'php'], img: SH + 'motivatedhomeleads.jpg', link: 'https://motivatedhomeleads.com', tech: ['PHP', 'Auth', 'Dashboard'], desc: 'Authenticated staff & admin portal for the exclusive lead network; agents work from the companion mobile app.' },
    { name: 'Leadiums', cat: 'WordPress · Lead generation', t: ['realestate', 'wordpress'], img: SH + 'leadiums.jpg', link: 'https://leadiums.com', tech: ['WordPress', 'Lead gen', 'VAs & ISAs'], desc: 'Done-for-you lead generation, virtual assistants, ISAs and digital marketing for real estate agents.' },
    { name: 'Motivated Seller Leads', cat: 'WordPress · Lead gen', t: ['realestate', 'wordpress'], img: SH + 'motivatedsellerleads.jpg', link: 'https://motivatedsellerleads.us', tech: ['WordPress', 'Landing page', 'SEO'], desc: 'Exclusive, verified seller leads for investors, wholesalers, flippers and agents.' },
    { name: 'Pay at Closing Leads', cat: 'WordPress · Lead gen', t: ['realestate', 'wordpress'], img: SH + 'payatclosing.jpg', link: 'https://payatclosingrealestateleads.us', tech: ['WordPress', 'Funnels', 'SEO'], desc: 'Buyer and seller referrals where agents pay a success fee only after a transaction closes.' },
    { name: 'Axis Referral', cat: 'Web app · Referrals', t: ['realestate', 'wordpress'], img: P + 'axis-referral.webp', link: 'https://axisreferral.com', tech: ['WordPress', 'PHP'], desc: 'Agents set their target market, client type and referral goals, then join the referral network instantly.' },
    { name: 'Xio Travel Ltd', cat: 'Travel · Flights & blog', t: ['business'], img: SH + 'xiotravel.jpg', link: 'https://xiotravelltd.co.uk', tech: ['Flight search', 'Blog', 'UK'], desc: 'London-based travel site — compare flights, read honest flight reviews and destination guides, then call to book.' },
    { name: 'T and T Global Services', cat: 'Travel · UK agency', t: ['business'], img: SH + 'tandt.jpg', link: 'https://tandt.services', tech: ['Travel', 'Articles', 'UK'], desc: 'UK travel services site with destination articles, contact and booking enquiries.' },
    { name: 'Trufijo', cat: 'Web app · Business support', t: ['business', 'wordpress'], img: P + 'trufijo.webp', link: 'https://trufijo.com', tech: ['Web app', 'Bilingual'], desc: 'Dedicated virtual assistants, ISAs, cold callers, 24/7 receptionists and marketing support for growing businesses.' },
    { name: 'Seven Tech LLC', cat: 'WordPress · Company site', t: ['wordpress', 'business'], img: P + 'seventechllc.webp', link: 'https://seventechllc.com', tech: ['WordPress', 'PHP'], desc: 'Tech company website with service pages and contact integration — “Built seven times better”.' },
    { name: 'TenantFlow', cat: 'React · Property management', t: ['realestate', 'js'], img: P + 'tenantflow.webp', link: 'https://tenantflow.app', tech: ['React', 'Dashboard', 'Role-based'], desc: 'Landlord dashboard — tenants, rent payments, maintenance complaints and property records in one view.' },
    { name: 'MRLink', cat: 'Next.js · SaaS', t: ['js'], img: P + 'mrlink.webp', link: 'https://mrlink.app', tech: ['Next.js', 'Laravel', 'Supabase'], desc: 'Link-in-bio platform: every social profile, product and contact method behind one branded link.' },
    { name: 'Company Hub', cat: 'Angular · Internal tool', t: ['js'], img: P + 'softoteam.png', link: 'https://github.com/SoftoSol/SoftoTeam-web', tech: ['Angular', 'TypeScript', 'REST'], desc: 'Team collaboration suite with HR management, task tracking and real-time updates.' },
    { name: 'Attendance System', cat: 'Laravel · Dashboard', t: ['php'], img: P + 'attendance-system.webp', link: 'https://github.com/raufokz/attendance-system', tech: ['Laravel', 'MySQL', 'Chart.js'], desc: 'Employee attendance management with an analytics dashboard.' },
    { name: 'One Church United', cat: 'Laravel · Community', t: ['php'], img: P + 'onechurchunited.webp', link: 'https://onechurchuniteddmv.com', tech: ['Laravel', 'PHP', 'MySQL'], desc: 'Church community platform with events and donor tools.' },
    { name: 'Quiz By Rauf', cat: 'Angular · App', t: ['js'], img: P + 'quiz-by-rauf.webp', link: 'https://quiz-by-rauf.vercel.app/home', tech: ['Angular', 'TypeScript'], desc: 'Quiz app with dynamic questions, live scoring and smooth animations.' },
    { name: 'Shooter Game', cat: 'JavaScript · Canvas', t: ['js'], img: P + 'shooter_game.webp', link: 'https://shootergame-raufokz.netlify.app', tech: ['JavaScript', 'Canvas'], desc: 'Browser arcade shooter with keyboard controls and score tracking.' },
  ];
  const grid = $('#projects');
  const moreBtn = $('#moreBtn');
  const LIMIT = 9;
  let curFilter = 'all', showAll = false;
  const arrow = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  const renderProjects = () => {
    const all = projects.filter((p) => curFilter === 'all' || p.t.includes(curFilter));
    const list = showAll ? all : all.slice(0, LIMIT);
    grid.innerHTML = list.map((p, i) => {
      const ext = p.link.startsWith('http');
      const host = ext ? new URL(p.link).hostname.replace(/^www\./, '') : 'case study';
      return `<a class="card${p.featured && curFilter === 'all' ? ' featured' : ''}" href="${p.link}"${ext ? ' target="_blank" rel="noopener"' : ''} style="animation-delay:${(i % LIMIT) * 45}ms">
        ${p.caseStudy ? '<span class="badge-case">Case study</span>' : ''}
        <div class="card-media"><img src="${p.img}" alt="${p.name} — ${p.cat}" loading="lazy" decoding="async" onerror="this.parentNode.classList.add('logo');this.onerror=null;this.src='${P}placeholder.svg'"></div>
        <div class="card-body">
          <div class="card-top"><span class="card-cat">${p.cat}</span><span class="card-arrow">${arrow}</span></div>
          <h3>${p.name}</h3>
          <p>${p.desc}</p>
          <div class="chips">${p.tech.map((t) => `<span>${t}</span>`).join('')}<span class="host">${host}</span></div>
        </div></a>`;
    }).join('');
    moreBtn.hidden = all.length <= LIMIT;
    moreBtn.textContent = showAll ? 'Show fewer' : `Show all ${all.length} projects`;
  };
  $('#countAll').textContent = projects.length;
  $$('.filter').forEach((b) => b.addEventListener('click', () => {
    $$('.filter').forEach((x) => x.classList.toggle('is-on', x === b));
    curFilter = b.dataset.filter; showAll = false;
    renderProjects();
  }));
  moreBtn.addEventListener('click', () => {
    showAll = !showAll; renderProjects();
    if (!showAll) $('#work').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
  });
  renderProjects();

  /* ---------- stack marquee ---------- */
  const tech = [
    ['Laravel', 'devicon-laravel-original colored'], ['PHP', 'devicon-php-plain colored'], ['React', 'devicon-react-original colored'],
    ['Angular', 'devicon-angularjs-plain colored'], ['WordPress', 'devicon-wordpress-plain'], ['MySQL', 'devicon-mysql-original colored'],
    ['JavaScript', 'devicon-javascript-plain colored'], ['TypeScript', 'devicon-typescript-plain colored'], ['Next.js', 'devicon-nextjs-plain'],
    ['Tailwind', 'devicon-tailwindcss-original colored'], ['Bootstrap', 'devicon-bootstrap-plain colored'], ['Git', 'devicon-git-plain colored'],
    ['GitHub', 'devicon-github-original'], ['Supabase', 'devicon-supabase-plain colored'], ['WooCommerce', 'devicon-woocommerce-plain colored'],
    ['CodeIgniter', 'devicon-codeigniter-plain colored'], ['Figma', 'devicon-figma-plain colored'], ['Linux', 'devicon-linux-plain'],
  ];
  const pill = ([n, c]) => `<span class="tech"><i class="${c}"></i>${n}</span>`;
  const half = Math.ceil(tech.length / 2);
  const fill = (el, arr) => { if (el) el.innerHTML = (arr.map(pill).join('')).repeat(2); };
  fill($('#track1'), tech.slice(0, half));
  fill($('#track2'), tech.slice(half));

  /* ---------- hold to deploy ---------- */
  const hold = $('#hold'), holdFill = $('#holdFill'), holdLabel = $('#holdLabel'), holdMsg = $('#holdMsg');
  if (hold) {
    const DUR = 1400;
    const msgs = ['running tests…', 'building assets…', 'migrating database…', 'warming cache…', 'almost there…'];
    let t0 = 0, p = 0, holding = false, frame, done = false;
    const tick = (now) => {
      if (holding) p = Math.min(1, (now - t0) / DUR);
      else p = Math.max(0, p - 0.04);
      holdFill.style.transform = `scaleX(${p})`;
      if (holding && p < 1) holdMsg.textContent = msgs[Math.min(msgs.length - 1, Math.floor(p * msgs.length))];
      if (p >= 1 && !done) return finish();
      if (holding || p > 0) frame = requestAnimationFrame(tick);
      else if (!done) holdMsg.textContent = 'rolled back. nothing broke. try again?';
    };
    const down = (e) => {
      if (done) { reset(); return; }
      e.preventDefault(); holding = true; t0 = performance.now() - p * DUR;
      hold.classList.add('pressing'); cancelAnimationFrame(frame); frame = requestAnimationFrame(tick);
    };
    const up = () => { if (!holding) return; holding = false; hold.classList.remove('pressing'); };
    const finish = () => {
      done = true; holding = false; hold.classList.remove('pressing'); hold.classList.add('done');
      holdLabel.textContent = 'Shipped ✓'; holdMsg.textContent = '✓ live in production · click to run it again';
      confetti();
    };
    const reset = () => { done = false; p = 0; hold.classList.remove('done'); holdFill.style.transform = 'scaleX(0)'; holdLabel.textContent = 'Hold to deploy'; holdMsg.textContent = 'waiting for input…'; };
    hold.addEventListener('pointerdown', down);
    ['pointerup', 'pointerleave', 'pointercancel'].forEach((ev) => hold.addEventListener(ev, up));
    hold.addEventListener('keydown', (e) => { if ((e.key === ' ' || e.key === 'Enter') && !e.repeat) down(e); });
    hold.addEventListener('keyup', (e) => { if (e.key === ' ' || e.key === 'Enter') up(); });
  }
  function confetti() {
    if (reduce) return;
    const box = $('#confetti');
    const colors = ['#ff5b24', '#111', '#12a366', '#ffc23d', '#9ad8ff', '#c9b8ff'];
    box.innerHTML = Array.from({ length: 70 }, () => {
      const a = Math.random() * Math.PI * 2, d = 160 + Math.random() * 320;
      return `<i style="background:${colors[(Math.random() * colors.length) | 0]};--dx:${Math.cos(a) * d}px;--dy:${Math.sin(a) * d - 80}px;--rot:${Math.random() * 720}deg;animation-delay:${Math.random() * 120}ms"></i>`;
    }).join('');
    setTimeout(() => { box.innerHTML = ''; }, 1800);
  }

  /* ---------- live clock (PKT) ---------- */
  const clock = $('#clock');
  const tickClock = () => {
    clock.textContent = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Karachi' }).format(new Date());
  };
  if (clock) { tickClock(); setInterval(tickClock, 30000); }
  $('#yr').textContent = new Date().getFullYear();

  /* ---------- contact form (Formspree, AJAX) ---------- */
  const form = $('#contactForm'), formMsg = $('#formMsg');
  if (form) form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!form.checkValidity()) { form.reportValidity(); return; }
    const btn = form.querySelector('button');
    btn.disabled = true; formMsg.style.color = ''; formMsg.textContent = 'Sending…';
    try {
      const res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
      if (!res.ok) throw new Error();
      form.reset(); formMsg.textContent = 'Thanks! I’ll reply within a day.';
    } catch {
      formMsg.style.color = '#ff8a5c'; formMsg.textContent = 'Couldn’t send — please email rauforakzai10@gmail.com.';
    } finally { btn.disabled = false; }
  });
})();
