/* =========================================================
   Abdur Rauf — shared UI (every page)
   Progressive enhancement only: all content is in the HTML.
   ========================================================= */
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(pointer: fine)').matches;
  const track = (name, params) => { try { if (window.gtag) gtag('event', name, params || {}); } catch (e) { /* analytics must never break the page */ } };

  /* ---------- toast + copy email ---------- */
  const toast = $('#toast');
  let toastT;
  const showToast = (msg) => {
    if (!toast) return;
    toast.textContent = msg; toast.classList.add('show');
    clearTimeout(toastT); toastT = setTimeout(() => toast.classList.remove('show'), 1800);
  };
  $$('[data-copy]').forEach((btn) => btn.addEventListener('click', async () => {
    const v = btn.dataset.copy;
    try { await navigator.clipboard.writeText(v); showToast('Email copied ✓'); track('copy_email'); }
    catch { location.href = 'mailto:' + v; }
  }));

  /* ---------- mobile menu ---------- */
  const menuBtn = $('#menuBtn'), mobileNav = $('#mobileNav');
  if (menuBtn && mobileNav) {
    const setMenu = (open) => {
      menuBtn.setAttribute('aria-expanded', open);
      menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      mobileNav.classList.toggle('open', open);
      document.body.style.overflow = open ? 'hidden' : '';
    };
    menuBtn.addEventListener('click', () => setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'));
    $$('a', mobileNav).forEach((a) => a.addEventListener('click', () => setMenu(false)));
    addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });
  }

  /* ---------- scroll progress + hide-on-scroll nav ---------- */
  const bar = $('#progress'), nav = $('#nav');
  let lastY = scrollY, ticking = false;
  const onScroll = () => {
    const h = document.documentElement;
    const max = h.scrollHeight - innerHeight;
    if (bar) bar.style.transform = `scaleX(${max > 0 ? Math.min(1, scrollY / max) : 0})`;
    if (nav) {
      const dy = scrollY - lastY;
      if (scrollY > 220 && dy > 6) nav.classList.add('nav-hide');
      else if (dy < -4 || scrollY < 120) nav.classList.remove('nav-hide');
      if (nav.contains(document.activeElement) && document.activeElement !== document.body) nav.classList.remove('nav-hide');
    }
    lastY = scrollY; ticking = false;
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* ---------- active nav link (home uses section spy, others use data-nav) ---------- */
  const navKey = document.body.dataset.nav;
  if (navKey) $$('.nav-pill [data-nav]').forEach((a) => a.classList.toggle('is-active', a.dataset.nav === navKey));

  /* ---------- reveal on scroll ---------- */
  const revEls = $$('.reveal');
  if ('IntersectionObserver' in window) {
    const rev = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); rev.unobserve(e.target); } });
    }, { threshold: 0.12 });
    revEls.forEach((el, i) => { el.style.transitionDelay = (i % 3) * 70 + 'ms'; rev.observe(el); });
  } else revEls.forEach((el) => el.classList.add('in'));

  /* ---------- cursor spotlight, tilt, magnetic (fine pointers only) ---------- */
  if (fine && !reduce) {
    document.addEventListener('pointermove', (e) => {
      const t = e.target.closest && e.target.closest('.fcard, .card');
      if (!t) return;
      const r = t.getBoundingClientRect();
      t.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      t.style.setProperty('--my', (e.clientY - r.top) + 'px');
    }, { passive: true });
    $$('.tilt').forEach((el) => {
      el.addEventListener('pointermove', (e) => {
        const r = el.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        el.style.setProperty('--ry', (x * 7).toFixed(2) + 'deg');
        el.style.setProperty('--rx', (-y * 7).toFixed(2) + 'deg');
      });
      el.addEventListener('pointerleave', () => { el.style.removeProperty('--rx'); el.style.removeProperty('--ry'); });
    });
    $$('.magnetic').forEach((el) => {
      el.addEventListener('pointermove', (e) => {
        const r = el.getBoundingClientRect();
        el.style.transform = `translate(${((e.clientX - r.left) / r.width - .5) * 10}px, ${((e.clientY - r.top) / r.height - .5) * 8}px)`;
      });
      el.addEventListener('pointerleave', () => { el.style.transform = ''; });
    });
  }

  /* ---------- table of contents highlight ---------- */
  const toc = $$('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    const map = new Map(toc.map((a) => [a.getAttribute('href').slice(1), a]));
    const spy = new IntersectionObserver((es) => es.forEach((e) => {
      if (e.isIntersecting) { toc.forEach((a) => a.classList.remove('on')); const a = map.get(e.target.id); if (a) a.classList.add('on'); }
    }), { rootMargin: '-20% 0px -70% 0px' });
    map.forEach((_, id) => { const el = document.getElementById(id); if (el) spy.observe(el); });
  }

  /* ---------- sliders ---------- */
  $$('[data-slider]').forEach((root) => {
    const track = $('.slider-track', root);
    const prev = $('[data-prev]', root), next = $('[data-next]', root);
    const dotsBox = $('.slider-dots', root), line = $('.progress-line i', root);
    if (!track) return;
    const slides = $$('.slide', track);
    const step = () => (slides[1] ? slides[1].offsetLeft - slides[0].offsetLeft : track.clientWidth * .8);
    const pages = () => Math.max(1, Math.ceil((track.scrollWidth - track.clientWidth) / step()) + 1);
    const buildDots = () => {
      if (!dotsBox) return;
      dotsBox.innerHTML = Array.from({ length: pages() }, (_, i) => `<button type="button" aria-label="Go to slide ${i + 1}"></button>`).join('');
      $$('button', dotsBox).forEach((b, i) => b.addEventListener('click', () => track.scrollTo({ left: i * step(), behavior: reduce ? 'auto' : 'smooth' })));
    };
    const sync = () => {
      const max = track.scrollWidth - track.clientWidth;
      if (prev) prev.disabled = track.scrollLeft < 4;
      if (next) next.disabled = track.scrollLeft > max - 4;
      if (line) line.style.width = (max > 0 ? Math.max(8, (track.scrollLeft / max) * 100) : 100) + '%';
      if (dotsBox) { const i = Math.min(pages() - 1, Math.round(track.scrollLeft / step())); $$('button', dotsBox).forEach((b, j) => b.classList.toggle('on', i === j)); }
    };
    if (prev) prev.addEventListener('click', () => track.scrollBy({ left: -step() * 1, behavior: reduce ? 'auto' : 'smooth' }));
    if (next) next.addEventListener('click', () => track.scrollBy({ left: step() * 1, behavior: reduce ? 'auto' : 'smooth' }));
    track.addEventListener('scroll', () => requestAnimationFrame(sync), { passive: true });
    track.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); next && next.click(); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); prev && prev.click(); }
    });
    // mouse drag (touch already scrolls natively)
    let down = false, sx = 0, sl = 0, moved = false;
    track.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse') return; down = true; moved = false; sx = e.clientX; sl = track.scrollLeft; });
    addEventListener('pointermove', (e) => {
      if (!down) return;
      const dx = e.clientX - sx;
      if (Math.abs(dx) > 6) { moved = true; track.classList.add('dragging'); }
      if (moved) track.scrollLeft = sl - dx;
    });
    addEventListener('pointerup', () => { if (!down) return; down = false; track.classList.remove('dragging'); });
    addEventListener('resize', () => { buildDots(); sync(); });
    buildDots(); sync();
  });

  /* ---------- filter + live search (projects, blog) ---------- */
  $$('[data-filter-root]').forEach((root) => {
    const items = $$('[data-tags]', root);
    const btns = $$('[data-filter]', root);
    const input = $('[data-search]', root);
    const count = $('[data-count]', root);
    const empty = $('[data-empty]', root);
    let cur = 'all';
    const apply = () => {
      const q = (input ? input.value : '').trim().toLowerCase();
      let n = 0;
      items.forEach((it) => {
        const okTag = cur === 'all' || it.dataset.tags.split(' ').includes(cur);
        const okQ = !q || (it.dataset.text || it.textContent).toLowerCase().includes(q);
        const show = okTag && okQ;
        it.hidden = !show; if (show) n++;
      });
      if (count) count.textContent = `${n} of ${items.length} projects`;
      if (empty) empty.style.display = n ? 'none' : 'block';
    };
    const set = (f) => {
      cur = f;
      btns.forEach((b) => b.classList.toggle('is-on', b.dataset.filter === f));
      apply();
    };
    btns.forEach((b) => b.addEventListener('click', () => { set(b.dataset.filter); if (history.replaceState) history.replaceState(null, '', b.dataset.filter === 'all' ? location.pathname : '#' + b.dataset.filter); }));
    if (input) input.addEventListener('input', apply);
    const h = location.hash.slice(1);
    set(btns.some((b) => b.dataset.filter === h) ? h : 'all');
  });

  /* ---------- lead forms ---------- */
  const emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  const fieldWrap = (el) => el.closest('label, fieldset') || el.parentElement;
  const setErr = (el, msg) => {
    const w = fieldWrap(el);
    let s = $('.err', w);
    if (!s) { s = document.createElement('span'); s.className = 'err'; s.setAttribute('role', 'alert'); w.appendChild(s); }
    w.classList.toggle('invalid', !!msg); s.textContent = msg || '';
    el.setAttribute('aria-invalid', msg ? 'true' : 'false');
  };
  const validate = (f) => {
    let first = null;
    const bad = (el, m) => { setErr(el, m); if (!first) first = el; };
    $$('input, select, textarea', f).forEach((el) => {
      if (el.type === 'hidden' || el.name === '_gotcha') return;
      const v = (el.type === 'checkbox' ? el.checked : el.value.trim());
      setErr(el, '');
      if (el.required && !v) return bad(el, el.type === 'checkbox' ? 'Please tick this box so I can reply.' : 'This field is required.');
      if (el.type === 'email' && v && !emailRe.test(v)) return bad(el, 'Enter a valid email, e.g. name@brokerage.com.');
      if (el.name === 'phone' && v && v.replace(/\D/g, '').length < 7) return bad(el, 'Enter a valid phone / WhatsApp number with country code.');
      if (el.name === 'website' && v && !/^(https?:\/\/)?[^\s.]+\.[^\s]{2,}$/i.test(v)) return bad(el, 'Enter a valid website, e.g. yourname.com.');
      if (el.tagName === 'TEXTAREA' && el.required && v.length < 10) return bad(el, 'Please add a few more details (10+ characters).');
    });
    if (first) first.focus({ preventScroll: false });
    return !first;
  };
  const params = new URLSearchParams(location.search);
  $$('form[data-lead-form]').forEach((f) => {
    // fill context fields
    const set = (n, v) => { const el = f.elements[n]; if (el && !el.value) el.value = v; };
    set('page_url', location.href.split('#')[0]);
    ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'].forEach((k) => set(k, params.get(k) || ''));
    const pre = params.get('service');
    if (pre && f.elements.service) { const o = [...f.elements.service.options].find((x) => x.value === pre || x.text === pre); if (o) f.elements.service.value = o.value; }
    f.noValidate = true;
    $$('input, select, textarea', f).forEach((el) => {
      el.addEventListener('blur', () => { if (el.value || el.type === 'checkbox') validate1(el); });
      el.addEventListener('input', () => { if (fieldWrap(el).classList.contains('invalid')) validate1(el); });
    });
    function validate1(el) {
      setErr(el, '');
      const v = el.type === 'checkbox' ? el.checked : el.value.trim();
      if (el.type === 'email' && v && !emailRe.test(v)) setErr(el, 'Enter a valid email, e.g. name@brokerage.com.');
    }
    f.addEventListener('submit', async (e) => {
      e.preventDefault();
      const msg = $('.form-msg', f), btn = $('button[type=submit]', f);
      if (msg) { msg.textContent = ''; msg.classList.remove('bad'); }
      if (f.elements._gotcha && f.elements._gotcha.value) return; // bot
      if (!validate(f)) { if (msg) { msg.textContent = 'Please fix the highlighted fields.'; msg.classList.add('bad'); } return; }
      const label = btn.textContent;
      btn.disabled = true; btn.textContent = 'Sending…';
      const ctrl = new AbortController(); const to = setTimeout(() => ctrl.abort(), 15000);
      try {
        const fd = new FormData(f);
        const res = await fetch(f.action, { method: 'POST', body: fd, headers: { Accept: 'application/json' }, signal: ctrl.signal });
        if (!res.ok) throw new Error('bad status ' + res.status);
        track('generate_lead', { form_id: f.id || 'lead_form', service: fd.get('service') || '', role: fd.get('role') || '', page: location.pathname });
        f.classList.add('sent'); f.reset();
        const ok = $('.ok-panel', f); if (ok) { ok.setAttribute('tabindex', '-1'); ok.focus(); }
        f.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' });
      } catch (err) {
        const name = f.elements.name.value, em = f.elements.email.value, body = f.elements.message.value;
        const mail = 'mailto:rauforakzai10@gmail.com?subject=' + encodeURIComponent('Website enquiry from ' + name) + '&body=' + encodeURIComponent(body + '\n\n' + name + ' <' + em + '>');
        if (msg) {
          msg.classList.add('bad');
          msg.innerHTML = 'Couldn’t send right now. <a href="' + mail + '">Email me instead</a> or <a href="https://wa.me/923701913453" target="_blank" rel="noopener">message on WhatsApp</a>.';
        }
        track('lead_form_error', { page: location.pathname });
      } finally { clearTimeout(to); btn.disabled = false; btn.textContent = label; }
    });
  });

  /* ---------- newsletter / quick email capture ---------- */
  $$('form[data-news]').forEach((f) => f.addEventListener('submit', async (e) => {
    e.preventDefault();
    const em = f.elements.email;
    if (!emailRe.test(em.value.trim())) { showToast('Enter a valid email'); em.focus(); return; }
    try {
      const res = await fetch(f.action, { method: 'POST', body: new FormData(f), headers: { Accept: 'application/json' } });
      if (!res.ok) throw new Error();
      f.reset(); showToast('Subscribed ✓'); track('generate_lead', { form_id: 'newsletter', page: location.pathname });
    } catch { showToast('Could not subscribe — email me instead'); }
  }));

  /* ---------- analytics: outbound contact clicks ---------- */
  document.addEventListener('click', (e) => {
    const a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    const h = a.getAttribute('href');
    if (h.startsWith('https://wa.me/')) track('click_whatsapp', { page: location.pathname });
    else if (h.startsWith('mailto:')) track('click_email', { page: location.pathname });
    else if (h.startsWith('tel:')) track('click_phone', { page: location.pathname });
    else if (a.dataset.track) track(a.dataset.track, { page: location.pathname });
  });

  /* ---------- clock + year ---------- */
  const clock = $('#clock');
  const tickClock = () => { clock.textContent = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Karachi' }).format(new Date()); };
  if (clock) { tickClock(); setInterval(tickClock, 30000); }
  $$('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });
})();
