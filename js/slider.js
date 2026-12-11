/* Slider for the homepage (same behaviour as js/ui.js sliders) */
(() => {
  'use strict';
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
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

})();
