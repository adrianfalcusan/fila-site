/* Restul paginii: antetul, trei gesturi (derularea e timpul), cuvântul schimbat, foile care aterizează. */
(() => {
  const F = window.FILA || {}, root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const onScroll = () => root.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ——— Trei gesturi ——— */
  const take = document.getElementById('gestures');
  if (take) {
    const pin = take.querySelector('.pin'), frames = [...take.querySelectorAll('.screen img')], words = [...take.querySelectorAll('.words span')];
    const sub = take.querySelector('.sub'), fill = take.querySelector('.rail i');
    const note = take.querySelector('.note');
    const chapter = f => F.chapters[Math.max(0, Math.min(frames.length - 1, Math.round(f)))];
    const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
    let target = 0, now = 0, shown = 0, raf = 0;
    const measure = () => {
      const r = take.getBoundingClientRect(), span = r.height - innerHeight;
      target = span > 0 ? Math.min(1, Math.max(0, -r.top / span)) : 0;
      enter = smooth(0.1, 0.92, 1 - r.top / innerHeight);
      if (!raf) raf = requestAnimationFrame(tick);
    };
    const lamp = take.querySelector('.lampline'), list = take.querySelector('.words');
    let cur = -1, enter = 1;
    const mark = c => { const w = words[c]; if (w) { list.style.setProperty('--wy', w.offsetTop + 'px'); list.style.setProperty('--wh', w.offsetHeight + 'px'); } };
    const tick = () => {
      raf = 0;
      now = calm ? target : now + (target - now) * 0.16;
      if (Math.abs(target - now) < 0.0004) now = target; else raf = requestAnimationFrame(tick);
      pin.style.setProperty('--in', calm ? 1 : enter.toFixed(3));
      const f = now * (frames.length - 1), n = Math.max(0, Math.min(frames.length - 1, Math.round(f)));
      if (n !== cur) {                                // alt ecran: topire în același pas, lumina de scaner între pași
        const jump = cur >= 0 && F.chapters[n] !== F.chapters[cur];
        frames.forEach((im, k) => { im.classList.toggle('was', k === cur); im.classList.remove('wipe'); im.classList.toggle('on', k === n); });
        if (jump && !calm) { void frames[n].offsetWidth; frames[n].classList.add('wipe'); lamp.classList.remove('go'); void lamp.offsetWidth; lamp.classList.add('go'); }
        cur = n;
      }
      const moving = now > 0.012, c = chapter(f);
      pin.classList.toggle('moving', moving);
      words.forEach((w, k) => w.classList.toggle('on', k === c)); mark(c);
      const want = moving ? c + 1 : 0;
      if (want !== shown) { shown = want; const put = () => { sub.textContent = F.gestures[shown]; note.textContent = F.notes[shown]; };
        if (calm) put(); else { sub.classList.add('swap'); note.classList.add('swap'); setTimeout(() => { put(); sub.classList.remove('swap'); note.classList.remove('swap'); }, 200); } }
      fill.style.transform = `scaleX(${now})`;
    };
    addEventListener('scroll', measure, { passive: true }); addEventListener('resize', measure); measure();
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
