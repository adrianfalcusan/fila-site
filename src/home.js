/* Restul paginii: antetul, trei gesturi (derularea e timpul), cuvântul schimbat, foile care aterizează. */
(() => {
  const F = window.FILA || {}, root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const onScroll = () => root.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ——— Cei șase pași pe telefon: o înregistrare reală a aplicației, care rulează singură.
         Cuvântul activ urmează filmul; derularea îl duce la pasul ei, fără să-l oprească. ——— */
  const take = document.getElementById('gestures');
  if (take) {
    const pin = take.querySelector('.pin'), v = take.querySelector('video'), words = [...take.querySelectorAll('.words span')], list = take.querySelector('.words');
    const sub = take.querySelector('.sub'), note = take.querySelector('.note'), fill = take.querySelector('.rail i');
    const cuts = F.cuts, last = cuts.length - 2, end = cuts[last + 1];
    const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
    const chapterAt = t => { let c = 0; while (c < last && t >= cuts[c + 1] - 0.04) c++; return c; };
    let shown = -1, scrollC = 0, inView = false, p = 0;
    const seek = c => { try { v.currentTime = calm ? cuts[c + 1] - 0.1 : cuts[c] + 0.03; } catch {} if (inView && !calm) v.play().catch(() => {}); };
    const measure = () => {
      const r = take.getBoundingClientRect(), span = r.height - innerHeight;
      p = span > 0 ? Math.min(1, Math.max(0, -r.top / span)) : 0;
      pin.style.setProperty('--in', calm ? 1 : smooth(0.1, 0.92, 1 - r.top / innerHeight).toFixed(3));
      const c = Math.min(last, Math.floor(p * (last + 1))), now = chapterAt(v.currentTime || 0);
      if (c !== scrollC) { if (c > now || c < scrollC) seek(c); scrollC = c; }
      const vis = r.top < innerHeight * 0.55 && r.bottom > innerHeight * 0.45;
      if (vis !== inView) { inView = vis; if (vis && !calm && !v.ended) v.play().catch(() => {}); else v.pause(); }
    };
    const frame = () => {
      const t = v.currentTime || 0, c = chapterAt(t), moving = t > 0.2 || p > 0.012;
      pin.classList.toggle('moving', moving);
      words.forEach((w, k) => w.classList.toggle('on', k === c));
      const w = words[c]; list.style.setProperty('--wy', w.offsetTop + 'px'); list.style.setProperty('--wh', w.offsetHeight + 'px');
      const want = moving ? c + 1 : 0;
      if (want !== shown) { shown = want; const put = () => { sub.textContent = F.gestures[shown]; note.textContent = F.notes[shown]; };
        if (calm) put(); else { sub.classList.add('swap'); note.classList.add('swap'); setTimeout(() => { put(); sub.classList.remove('swap'); note.classList.remove('swap'); }, 200); } }
      fill.style.transform = `scaleX(${Math.min(1, t / end)})`;
      requestAnimationFrame(frame);
    };
    addEventListener('scroll', measure, { passive: true }); addEventListener('resize', measure); measure(); frame();
  }

  /* ——— Un cuvânt subliniat se poate rescrie: scrii peste el, iar rândul se rearanjează singur ——— */
  let box = null;
  const close = () => { if (box) { box.word.classList.remove('open'); box.el.remove(); box = null; } };
  const apply = () => {
    if (!box) return;
    const v = box.input.value.trim(), w = box.word;
    if (v && v !== w.textContent) { w.textContent = v; w.classList.remove('done'); void w.offsetWidth; w.classList.add('done'); }
    close();
  };
  document.querySelectorAll('.w').forEach(w => w.addEventListener('click', () => {
    close();
    const el = document.createElement('form'); el.className = 'retype';
    el.innerHTML = `<input aria-label="${F.edit.label}" autocomplete="off" autocapitalize="off" spellcheck="false" enterkeyhint="done"><button aria-label="${F.edit.ok}"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></button>`;
    const input = el.querySelector('input'); input.value = w.textContent;
    const r = w.getBoundingClientRect();
    document.body.appendChild(el);
    el.style.left = Math.max(12, Math.min(innerWidth - el.offsetWidth - 12, r.left + r.width / 2 - el.offsetWidth / 2)) + 'px';
    el.style.top = scrollY + r.bottom + 12 + 'px';
    box = { el, input, word: w }; w.classList.add('open');
    el.addEventListener('submit', e => { e.preventDefault(); apply(); });
    input.addEventListener('keydown', e => { if (e.key === 'Escape') { close(); w.focus(); } });
    input.focus({ preventScroll: true }); input.select();
  }));
  addEventListener('pointerdown', e => { if (box && !box.el.contains(e.target) && e.target !== box.word) apply(); });
  addEventListener('resize', close);

  /* ——— Foile aterizează când ajung pe ecran; ce e scris pe ele apare rând cu rând ——— */
  const leaves = document.querySelectorAll('[data-reveal], [data-rise]');
  document.querySelectorAll('.leaf[data-reveal]').forEach(l => l.querySelectorAll('.page > :not(ol):not(ul), .page li').forEach((row, n) => { row.classList.add('in-row'); row.style.setProperty('--n', n); }));
  const seen = l => { l.classList.add('seen'); const d = l.closest('.desk'); if (d) d.classList.add('seen'); };
  if (calm || !('IntersectionObserver' in window)) leaves.forEach(seen);
  else { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { seen(e.target); io.unobserve(e.target); } }), { threshold: 0.18 }); leaves.forEach(l => io.observe(l)); }
})();
