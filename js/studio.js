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
    const btn = form.querySelector('button[type=submit]');
    const set = (n, v) => { const el = form.elements[n]; if (el) el.value = v; };
    const qs = new URLSearchParams(location.search);
    set('page_url', location.href);
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'].forEach((k) => set(k, qs.get(k) || ''));
    btn.disabled = true; formMsg.style.color = ''; formMsg.textContent = 'Sending…';
    try {
      const res = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
      if (!res.ok) throw new Error();
      form.reset(); formMsg.textContent = 'Thanks! I’ll reply within one business day.';
      if (window.gtag) gtag('event', 'generate_lead', { form_id: 'home_contact' });
    } catch {
      formMsg.style.color = '#ff8a5c'; formMsg.textContent = 'Couldn’t send — please email rauforakzai10@gmail.com or WhatsApp +92 370 1913453.';
    } finally { btn.disabled = false; }
  });
})();
