/* Visual effects + small interactive extras (site-wide, progressive enhancement).
   - [data-particles] canvases: floating, linking particles that react to the pointer
   - [data-typed]: rotating typed phrases
   - [data-glow]: cursor-follow glow;  [data-parallax]: scroll parallax
   - .tl: timeline progress line;  [data-confetti]: confetti burst on click
   - #leadGame: "Catch the leads" mini game */
(() => {
  'use strict';
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const small = matchMedia('(max-width: 700px)').matches;

  /* ---------- particles ---------- */
  $$('canvas[data-particles]').forEach((cv) => {
    const ctx = cv.getContext('2d'); if (!ctx) return;
    const host = cv.parentElement; const dpr = Math.min(devicePixelRatio || 1, 2);
    const color = cv.dataset.color || '255,91,36';
    let w = 0, h = 0, pts = [], raf = 0, live = false, mx = -999, my = -999;
    const size = () => {
      const r = host.getBoundingClientRect(); w = r.width; h = r.height;
      cv.width = w * dpr; cv.height = h * dpr; cv.style.width = w + 'px'; cv.style.height = h + 'px'; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const n = Math.max(16, Math.min(small ? 28 : 64, Math.round((w * h) / 17000)));
      pts = Array.from({ length: n }, () => ({ x: Math.random() * w, y: Math.random() * h, vx: (Math.random() - .5) * .35, vy: (Math.random() - .5) * .35, r: Math.random() * 1.8 + .7 }));
    };
    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      for (const p of pts) {
        if (!reduce) { p.x += p.vx; p.y += p.vy; }
        if (p.x < 0 || p.x > w) p.vx *= -1; if (p.y < 0 || p.y > h) p.vy *= -1;
        const dx = p.x - mx, dy = p.y - my, d2 = dx * dx + dy * dy;
        if (d2 < 9000 && !reduce) { const f = (1 - d2 / 9000) * .9; p.x += dx * f * .05; p.y += dy * f * .05; }
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fillStyle = `rgba(${color},.55)`; ctx.fill();
      }
      for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) {
        const a = pts[i], b = pts[j], dx = a.x - b.x, dy = a.y - b.y, d = dx * dx + dy * dy;
        if (d < 11000) { ctx.strokeStyle = `rgba(${color},${(1 - d / 11000) * .22})`; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke(); }
      }
      if (live && !reduce) raf = requestAnimationFrame(draw);
    };
    size();
    if ('IntersectionObserver' in window) new IntersectionObserver((es) => es.forEach((e) => {
      live = e.isIntersecting; cancelAnimationFrame(raf); if (live) draw();
    })).observe(host); else { live = true; draw(); }
    addEventListener('resize', () => { size(); draw(); });
    host.addEventListener('pointermove', (e) => { const r = host.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; }, { passive: true });
    host.addEventListener('pointerleave', () => { mx = my = -999; });
    draw();
  });

  /* ---------- typed phrases ---------- */
  $$('[data-typed]').forEach((el) => {
    const words = el.dataset.typed.split('|'); if (!words.length) return;
    if (reduce) { el.textContent = words[0]; return; }
    let wi = 0, ci = 0, del = false;
    const tick = () => {
      const word = words[wi];
      el.textContent = word.slice(0, ci);
      if (!del && ci === word.length) { del = true; return setTimeout(tick, 1500); }
      if (del && ci === 0) { del = false; wi = (wi + 1) % words.length; return setTimeout(tick, 300); }
      ci += del ? -1 : 1; setTimeout(tick, del ? 28 : 65);
    };
    tick();
  });

  /* ---------- cursor glow ---------- */
  $$('[data-glow]').forEach((el) => el.addEventListener('pointermove', (e) => {
    const r = el.getBoundingClientRect(); el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px');
  }, { passive: true }));

  /* ---------- parallax + timeline progress ---------- */
  const par = $$('[data-parallax]'), tls = $$('.tl');
  if ((par.length || tls.length) && !reduce) {
    let ticking = false;
    const run = () => {
      ticking = false; const vh = innerHeight;
      par.forEach((el) => { const r = el.getBoundingClientRect(); if (r.bottom < -100 || r.top > vh + 100) return; el.style.setProperty('--py', ((r.top + r.height / 2 - vh / 2) * -(+el.dataset.parallax || .06)).toFixed(1) + 'px'); });
      tls.forEach((t) => { const r = t.getBoundingClientRect(); const p = Math.min(1, Math.max(0, (vh * .6 - r.top) / r.height)); t.style.setProperty('--p', (p * 100).toFixed(1) + '%'); });
    };
    addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(run); } }, { passive: true });
    run();
  } else tls.forEach((t) => t.style.setProperty('--p', '100%'));

  /* ---------- confetti ---------- */
  let cc, cctx, bits = [], crun = false;
  const ensureCanvas = () => {
    if (cc) return; cc = document.createElement('canvas'); cc.setAttribute('aria-hidden', 'true');
    cc.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:200';
    document.body.appendChild(cc); cctx = cc.getContext('2d');
    const fit = () => { cc.width = innerWidth; cc.height = innerHeight; }; fit(); addEventListener('resize', fit);
  };
  const confetti = (x, y, n = 70) => {
    if (reduce) return; ensureCanvas();
    const cols = ['#ff5b24', '#ffd23f', '#3ddc84', '#7aa7ff', '#111111', '#ff8fb1'];
    for (let i = 0; i < n; i++) { const a = Math.random() * 6.283, s = 3 + Math.random() * 7; bits.push({ x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s - 4, g: .22, r: Math.random() * 6, vr: (Math.random() - .5) * .4, w: 5 + Math.random() * 6, h: 3 + Math.random() * 4, c: cols[i % cols.length], life: 90 + Math.random() * 50 }); }
    if (!crun) { crun = true; requestAnimationFrame(step); }
  };
  const step = () => {
    cctx.clearRect(0, 0, cc.width, cc.height);
    bits = bits.filter((b) => b.life-- > 0);
    bits.forEach((b) => { b.vy += b.g; b.vx *= .99; b.x += b.vx; b.y += b.vy; b.r += b.vr; cctx.save(); cctx.translate(b.x, b.y); cctx.rotate(b.r); cctx.globalAlpha = Math.min(1, b.life / 30); cctx.fillStyle = b.c; cctx.fillRect(-b.w / 2, -b.h / 2, b.w, b.h); cctx.restore(); });
    if (bits.length) requestAnimationFrame(step); else { crun = false; cctx.clearRect(0, 0, cc.width, cc.height); }
  };
  $$('[data-confetti]').forEach((el) => el.addEventListener('click', (e) => confetti(e.clientX || innerWidth / 2, e.clientY || innerHeight / 2)));

  /* ---------- flip cards (touch / keyboard) ---------- */
  $$('.flip').forEach((f) => {
    f.addEventListener('click', () => { const on = f.classList.toggle('is-flipped'); f.setAttribute('aria-pressed', on); });
  });

  /* ---------- game: catch the leads ---------- */
  const game = $('#leadGame');
  if (game) {
    const arena = $('.lg-arena', game), startBtn = $('[data-lg-start]', game), sc = $('[data-lg-score]', game), tm = $('[data-lg-time]', game), best = $('[data-lg-best]', game), msg = $('[data-lg-msg]', game);
    const KEY = 'ar_leadgame_best'; let bestV = 0; try { bestV = +localStorage.getItem(KEY) || 0; } catch (e) {}
    best.textContent = bestV;
    const GOOD = ['🏠', '📞', '💬', '📧', '🔑', '📅'], BAD = ['🐞', '🔥'];
    let score = 0, left = 30, timer = 0, spawn = 0, running = false;
    const end = () => {
      running = false; clearInterval(timer); clearTimeout(spawn); $$('.lg-bub', arena).forEach((b) => b.remove());
      startBtn.disabled = false; startBtn.textContent = 'Play again';
      if (score > bestV) { bestV = score; best.textContent = bestV; try { localStorage.setItem(KEY, bestV); } catch (e) {} }
      const r = arena.getBoundingClientRect(); confetti(r.left + r.width / 2, r.top + r.height / 3, score > 15 ? 120 : 60);
      msg.innerHTML = score > 15 ? `🏆 ${score} leads caught. Imagine that follow-up speed on your real pipeline. <a href="${game.dataset.cta}">Start a $100 trial</a>` : `You caught ${score}. Try again, or <a href="${game.dataset.cta}">let me catch the real ones</a>.`;
    };
    const drop = () => {
      if (!running) return;
      const bad = Math.random() < .22, b = document.createElement('button'); b.type = 'button';
      b.className = 'lg-bub' + (bad ? ' bad' : ''); b.textContent = (bad ? BAD : GOOD)[Math.floor(Math.random() * (bad ? BAD : GOOD).length)];
      b.setAttribute('aria-label', bad ? 'Bug, avoid' : 'Lead, catch');
      b.style.left = (4 + Math.random() * 84) + '%'; b.style.animationDuration = (2.6 + Math.random() * 2.2) + 's';
      b.addEventListener('animationend', () => b.remove());
      b.addEventListener('pointerdown', (e) => {
        e.preventDefault(); if (!running) return;
        score += bad ? -2 : 1; if (score < 0) score = 0; sc.textContent = score;
        const r = b.getBoundingClientRect(); confetti(r.left + r.width / 2, r.top + r.height / 2, bad ? 8 : 16);
        b.classList.add('hit'); setTimeout(() => b.remove(), 160);
      });
      arena.appendChild(b);
      spawn = setTimeout(drop, 330 + Math.random() * 420);
    };
    startBtn.addEventListener('click', () => {
      score = 0; left = 30; sc.textContent = 0; tm.textContent = left; msg.textContent = 'Catch 🏠 📞 💬 📧, avoid 🐞 🔥'; running = true; startBtn.disabled = true; startBtn.textContent = 'Go!';
      timer = setInterval(() => { left--; tm.textContent = left; if (left <= 0) end(); }, 1000); drop();
    });
  }

  /* ---------- scroll progress bar ---------- */
  if (!$('.fx-progress')) {
    const bar = document.createElement('div'); bar.className = 'fx-progress'; bar.setAttribute('aria-hidden', 'true'); document.body.appendChild(bar);
    let tick = false;
    const upd = () => { tick = false; const h = document.documentElement.scrollHeight - innerHeight; bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, scrollY / h) : 0) + ')'; };
    addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true }); upd();
  }

  /* ---------- sparkle trail (fine pointers only, [data-sparkle] areas) ---------- */
  if (!reduce && matchMedia('(pointer: fine)').matches) {
    $$('[data-sparkle]').forEach((area) => {
      let last = 0;
      area.addEventListener('pointermove', (e) => {
        const now = performance.now(); if (now - last < 55) return; last = now;
        const sp = document.createElement('i'); sp.className = 'fx-spark'; sp.setAttribute('aria-hidden', 'true');
        sp.style.left = e.clientX + 'px'; sp.style.top = e.clientY + 'px';
        sp.style.setProperty('--dx', (Math.random() * 40 - 20) + 'px'); sp.style.setProperty('--s', (.6 + Math.random() * .9).toFixed(2));
        sp.textContent = ['✦', '✧', '•'][Math.floor(Math.random() * 3)];
        document.body.appendChild(sp); sp.addEventListener('animationend', () => sp.remove());
      });
    });
  }

  /* ---------- magnetic buttons ---------- */
  if (!reduce && matchMedia('(pointer: fine)').matches) {
    $$('[data-magnet]').forEach((el) => {
      el.addEventListener('pointermove', (e) => { const r = el.getBoundingClientRect(); el.style.transform = 'translate(' + ((e.clientX - r.left - r.width / 2) * .18).toFixed(1) + 'px,' + ((e.clientY - r.top - r.height / 2) * .25).toFixed(1) + 'px)'; });
      el.addEventListener('pointerleave', () => { el.style.transform = ''; });
    });
  }

  /* ---------- photo lightbox: [data-lightbox] container, images with data-full ---------- */
  const lbHosts = $$('[data-lightbox]');
  if (lbHosts.length) {
    let box = null, items = [], idx = 0, lastFocus = null;
    const show = (i) => {
      idx = (i + items.length) % items.length; const it = items[idx];
      $('img', box).src = it.full; $('img', box).alt = it.alt; $('.lb-cap', box).textContent = it.cap + '  (' + (idx + 1) + '/' + items.length + ')';
    };
    const close = () => { if (!box) return; box.dataset.closing = '1'; box.classList.remove('on'); document.body.classList.remove('lb-open'); const gone = box; box = null; setTimeout(() => gone.remove(), 250); if (lastFocus) lastFocus.focus(); };
    const open = (list, i) => {
      items = list; lastFocus = document.activeElement;
      box = document.createElement('div'); box.className = 'lb'; box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'true'); box.setAttribute('aria-label', 'Photo viewer');
      box.innerHTML = '<button class="lb-x" type="button" aria-label="Close">✕</button><button class="lb-n lb-prev" type="button" aria-label="Previous photo">‹</button><figure><img alt=""><figcaption class="lb-cap"></figcaption></figure><button class="lb-n lb-next" type="button" aria-label="Next photo">›</button>';
      document.body.appendChild(box); document.body.classList.add('lb-open'); show(i);
      const mine = box; requestAnimationFrame(() => { if (box === mine && !mine.dataset.closing) mine.classList.add('on'); });
      box.addEventListener('click', (e) => { if (e.target === box || e.target.classList.contains('lb-x')) close(); else if (e.target.classList.contains('lb-prev')) show(idx - 1); else if (e.target.classList.contains('lb-next')) show(idx + 1); });
      $('.lb-x', box).focus();
    };
    addEventListener('keydown', (e) => { if (!box) return; if (e.key === 'Escape') close(); else if (e.key === 'ArrowLeft') show(idx - 1); else if (e.key === 'ArrowRight') show(idx + 1); });
    lbHosts.forEach((host) => {
      const imgs = $$('img[data-full]', host);
      const list = imgs.map((im) => ({ full: im.dataset.full, alt: im.alt, cap: (im.closest('figure') && $('figcaption', im.closest('figure'))) ? $('figcaption', im.closest('figure')).textContent : im.alt }));
      imgs.forEach((im, i) => { im.tabIndex = 0; im.setAttribute('role', 'button'); im.style.cursor = 'zoom-in';
        im.addEventListener('click', () => open(list, i)); im.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(list, i); } }); });
    });
  }

  /* ---------- go-live checklist ---------- */
  $$('[data-ship]').forEach((box) => {
    const btn = $('[data-ship-run]', box), msg = $('.ship-msg', box), lis = $$('li', box); let busy = false;
    btn.addEventListener('click', () => {
      if (busy) return; busy = true; box.classList.remove('live'); lis.forEach((l) => l.classList.remove('ok')); btn.textContent = 'Checking...'; msg.textContent = 'Running the checks...';
      lis.forEach((l, i) => setTimeout(() => { l.classList.add('ok'); if (i === lis.length - 1) {
        box.classList.add('live'); msg.textContent = 'Live. Backup saved, forms tested, speed checked.'; btn.textContent = 'Run again'; busy = false;
        const r = btn.getBoundingClientRect(); confetti(r.left + r.width / 2, r.top, 90);
      } }, reduce ? 0 : 450 * (i + 1)));
    });
  });

  /* ---------- desk: draggable tool chips ---------- */
  $$('[data-desk]').forEach((desk) => {
    const board = $('[data-desk-board]', desk), chips = $$('.dchip', board), tip = $('[data-desk-tip]', desk);
    const place = (mode) => {
      const W = board.clientWidth, H = board.clientHeight; let x = 16, y = 16, rowH = 0;
      chips.forEach((c) => {
        const w = c.offsetWidth, h = c.offsetHeight;
        if (mode === 'tidy') { if (x + w > W - 16) { x = 16; y += rowH + 14; rowH = 0; } c.style.transform = 'translate(' + x + 'px,' + y + 'px) rotate(0deg)'; x += w + 12; rowH = Math.max(rowH, h); c._p = { x: x - w - 12, y }; }
        else { const px = Math.random() * Math.max(10, W - w - 10), py = Math.random() * Math.max(10, H - h - 10); c.style.transform = 'translate(' + px + 'px,' + py + 'px) rotate(' + (Math.random() * 16 - 8).toFixed(1) + 'deg)'; c._p = { x: px, y: py }; }
      });
      if (mode === 'tidy') { board.style.minHeight = Math.max(360, y + rowH + 40) + 'px'; }
    };
    const settle = () => place('tidy'); settle(); addEventListener('resize', settle); if (document.fonts && document.fonts.ready) document.fonts.ready.then(settle);
    $('[data-desk-tidy]', desk).addEventListener('click', settle);
    $('[data-desk-mess]', desk).addEventListener('click', () => { board.style.minHeight = '420px'; place('mess'); confetti(innerWidth / 2, innerHeight / 2, 30); });
    chips.forEach((c) => {
      const say = () => { tip.textContent = c.dataset.tip; };
      c.addEventListener('mouseenter', say); c.addEventListener('focus', say);
      let sx = 0, sy = 0, ox = 0, oy = 0, moved = false;
      c.addEventListener('pointerdown', (e) => { c.setPointerCapture(e.pointerId); c.classList.add('drag'); sx = e.clientX; sy = e.clientY; ox = c._p.x; oy = c._p.y; moved = false; say(); });
      c.addEventListener('pointermove', (e) => { if (!c.classList.contains('drag')) return; moved = true;
        const nx = Math.min(Math.max(0, ox + e.clientX - sx), board.clientWidth - c.offsetWidth), ny = Math.min(Math.max(0, oy + e.clientY - sy), board.clientHeight - c.offsetHeight);
        c._p = { x: nx, y: ny }; c.style.transform = 'translate(' + nx + 'px,' + ny + 'px) rotate(0deg)'; });
      const up = () => { c.classList.remove('drag'); }; c.addEventListener('pointerup', up); c.addEventListener('pointercancel', up);
    });
  });

  /* ---------- locked work (fun password box) ---------- */
  $$('[data-lock]').forEach((box) => {
    const form = $('form', box), input = $('input', box), msg = $('.lock-msg', box); let tries = 0;
    const lines = ['Nice try. That is not it.', 'Close. Not close enough.', 'Hint: it is not 1234.', 'Okay, okay. Just email me and I will send the walkthrough.'];
    form.addEventListener('submit', (e) => { e.preventDefault(); msg.textContent = lines[Math.min(tries, lines.length - 1)]; tries++; input.value = '';
      box.classList.remove('shake'); void box.offsetWidth; box.classList.add('shake'); });
  });
})();
