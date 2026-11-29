if (document.getElementById('sheet')) {
/* Hero: filmul celor șase pași, pe o singură foaie. Curge singur; la semnătură îl invită pe om câteva secunde.
   Dacă omul pune degetul, semnează el; dacă nu, semnează filmul. Derularea nu e atinsă: dacă hero-ul iese din ecran, filmul sare la final. */
(() => {
  const F = window.FILA.hero, $ = id => document.getElementById(id);
  const body = document.body, hero = $('hero'), wrap = $('wrap'), sheet = $('sheet'), doc = $('doc'), line = $('line');
  const cv = $('ink'), ctx = cv.getContext('2d'), raw = $('raw'), band = $('band'), flash = $('flash'), finger = $('finger');
  const status = $('status'), main = $('main-action'), left = $('left'), right = $('right'), shutter = $('shutter');
  const word = $('word'), row = $('pickrow'), nameEl = $('f-name'), dateEl = $('f-date'), cb = $('cb');
  const lists = [...document.querySelectorAll('.steps')];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hover = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const DUR = [3900, 2300, 3300, 3400, 6400, 2400];        // durata fiecărui pas, pentru segmentele de progres
  const today = new Intl.DateTimeFormat(document.documentElement.lang === 'ro' ? 'ro-RO' : 'en-US', { day: 'numeric', month: 'long', year: 'numeric' }).format(new Date());
  const PAUSE = '<svg viewBox="0 0 24 24" class="fill"><rect x="6.5" y="5.5" width="4" height="13" rx="1.2"/><rect x="13.5" y="5.5" width="4" height="13" rx="1.2"/></svg>';
  const PLAY = '<svg viewBox="0 0 24 24" class="fill"><path d="M8.5 5.6v12.8a.8.8 0 001.2.7l10-6.4a.8.8 0 000-1.4l-10-6.4a.8.8 0 00-1.2.7z"/></svg>';

  const pill = document.createElement('div'); pill.className = 'typer'; pill.setAttribute('aria-hidden', 'true');
  pill.innerHTML = '<span></span><span class="ok"><svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></span>';
  sheet.appendChild(pill);
  const pillText = pill.firstChild, pillOk = pill.lastChild;

  let strokes = [], live = null, step = 0, run = 0, playing = false, paused = false, ended = false, el = 0, touched = false, lastInk = 0, speed = 1;
  class Stop extends Error {}
  /* Așteaptă ms, ținând cont de pauză; se oprește dacă între timp a pornit altă rulare. */
  const sleep = (ms, id) => new Promise((res, rej) => {
    let rest = ms, last = performance.now();
    const tick = now => { if (id !== run) return rej(new Stop()); if (!paused) rest -= (now - last) * speed; last = now; rest <= 0 ? res() : requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  });

  /* ——— Cerneala: grosime după viteză, capete subțiate (ca în aplicație) ——— */
  function fit() {
    const r = Math.min(4, (devicePixelRatio || 1) * 2.2);
    cv.width = Math.round(sheet.clientWidth * r); cv.height = Math.round(sheet.clientHeight * r);
    redraw();
  }
  function widths(pts) {
    const lo = 0.0019, hi = 0.0062; let w = lo, out = [];
    for (let i = 0; i < pts.length; i++) {
      if (i) { const a = pts[i - 1], b = pts[i], v = Math.hypot(b.x - a.x, b.y - a.y) / Math.max(1, b.t - a.t); w += (hi - (hi - lo) * Math.min(1, v / 0.0011) - w) * 0.28; }
      const head = Math.min(1, i / 4), tail = pts.done ? Math.min(1, (pts.length - 1 - i) / 4) : 1;
      out.push(w * (0.35 + 0.65 * Math.min(head, tail)));
    }
    return out;
  }
  function paint(pts) {
    if (!pts.length) return;
    const W = cv.width, ws = widths(pts);
    ctx.strokeStyle = ctx.fillStyle = '#1733a8'; ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    if (pts.length === 1) { ctx.beginPath(); ctx.arc(pts[0].x * W, pts[0].y * W, ws[0] * W * 0.7, 0, 7); ctx.fill(); return; }
    let px = pts[0].x * W, py = pts[0].y * W;
    for (let i = 1; i < pts.length; i++) {
      const a = pts[i - 1], b = pts[i], mx = (a.x + b.x) / 2 * W, my = (a.y + b.y) / 2 * W, last = i === pts.length - 1;
      ctx.beginPath(); ctx.moveTo(px, py); ctx.quadraticCurveTo(a.x * W, a.y * W, last ? b.x * W : mx, last ? b.y * W : my);
      ctx.lineWidth = (ws[i - 1] + ws[i]) / 2 * W; ctx.stroke(); px = mx; py = my;
    }
  }
  function redraw() { ctx.clearRect(0, 0, cv.width, cv.height); strokes.forEach(paint); if (live) paint(live); }
  function at(e) { const r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) / r.width, y: (e.clientY - r.top) / r.width, t: e.timeStamp }; }
  /* Semnătura filmului: o buclă mare, câteva bucle mici și o linie trasă dedesubt. */
  function synth() {
    const s = sheet.getBoundingClientRect(), l = line.getBoundingClientRect(), W = s.width;
    const x0 = (l.left - s.left) / W, y0 = (l.top - s.top) / W, L = l.width / W, H = L * 0.1, a = [], b = [];
    let t = 0;
    for (let i = 0; i <= 110; i++) {
      const u = i / 110, big = u < 0.2 ? Math.sin(Math.PI * u / 0.2) : 0;
      a.push({ x: x0 + L * (0.06 + 0.7 * u + 0.03 * Math.sin(u * 26)), y: y0 - H * (0.2 + 0.5 * Math.sin(u * 19.5 + 0.4) * (1 - 0.5 * u) + 0.75 * big), t });
      t += 7 + 10 * Math.abs(Math.cos(u * 19.5 + 0.4));
    }
    for (let i = 0; i <= 26; i++) { const u = i / 26; b.push({ x: x0 + L * (0.1 + 0.78 * u), y: y0 + H * (0.34 - 0.2 * u - 0.12 * Math.sin(u * Math.PI)), t: t + 120 + i * 5 }); }
    a.done = b.done = true; return [a, b];
  }
  async function draw(id) {
    for (const pts of synth()) {
      for (let i = 0; i < pts.length; i += 3) { live = pts.slice(0, i + 1); redraw(); await sleep(pts.length > 60 ? 30 : 16, id); }
      strokes.push(pts); live = null; redraw(); await sleep(140, id);
    }
  }

  /* ——— Ce se vede: segmentele, rândul de jos ——— */
  function prog(k, p) {
    lists.forEach(l => [...l.children].forEach((li, i) => {
      li.classList.toggle('on', i === k); li.classList.toggle('past', i < k);
      li.querySelector('i').style.setProperty('--p', i < k ? 1 : i === k ? p : 0);
    }));
  }
  function ui() {
    shutter.classList.toggle('hide', !body.dataset.intro);
    main.classList.toggle('hide', !ended); main.textContent = F.get;
    left.classList.toggle('hide', ended || calm); left.innerHTML = paused ? PLAY : PAUSE; left.setAttribute('aria-label', paused ? F.play : F.pause);
    right.classList.toggle('hide', !ended);
    hero.toggleAttribute('data-end', ended);
    if (ended) { status.textContent = F.sent; prog(6, 0); }
  }
  function zoom(on) {
    if (!on) { wrap.style.transform = ''; return; }
    sheet.style.setProperty('--rx', '0deg'); sheet.style.setProperty('--ry', '0deg');
    wrap.classList.add('cut'); wrap.style.transform = ''; wrap.getBoundingClientRect();
    const w = wrap.getBoundingClientRect(), l = line.getBoundingClientRect();
    const cx = l.left + l.width * 0.42, cy = l.top - l.height;
    const s = Math.min(2.7, Math.max(1.25, (innerWidth * 0.9) / (l.width * 1.5)));
    wrap.style.transformOrigin = `${cx - w.left}px ${cy - w.top}px`;
    wrap.getBoundingClientRect(); wrap.classList.remove('cut');
    wrap.style.transform = `translate(${innerWidth / 2 - cx}px, ${innerHeight * 0.44 - cy}px) scale(${s})`;
  }

  /* Atingerea simulată: un punct care apare, apasă și dispare, în coordonatele foii. */
  function put(el, fx = 0.5, fy = 0.5) {
    const r = el.getBoundingClientRect(), s = sheet.getBoundingClientRect();
    finger.style.left = (r.left + r.width * fx - s.left) / s.width * 100 + '%'; finger.style.top = (r.top + r.height * fy - s.top) / s.height * 100 + '%';
  }
  async function tap(id, el, fx, fy) {
    put(el, fx, fy); finger.classList.add('on'); await sleep(380, id);
    finger.classList.add('down'); await sleep(170, id); finger.classList.remove('down'); await sleep(130, id); finger.classList.remove('on');
  }

  /* Starea foii la începutul pasului k (k = 6: totul făcut). Așa se poate sări la orice pas. */
  function apply(k) {
    run++; playing = false; paused = false; live = null; touched = false;
    [raw, band].forEach(n => n.getAnimations().forEach(a => a.cancel()));
    wrap.classList.add('cut'); wrap.classList.remove('fly', 'rise'); wrap.style.transform = ''; wrap.style.transformOrigin = '';
    delete body.dataset.zoom; delete body.dataset.invite;
    if (k === 0) body.dataset.intro = 'find'; else delete body.dataset.intro;
    doc.classList.add('snap'); doc.classList.toggle('photo', k <= 1);
    row.classList.remove('on'); word.classList.remove('open', 'done'); word.textContent = F.word[k >= 3 ? 1 : 0]; pill.classList.remove('on');
    nameEl.classList.remove('caret'); nameEl.textContent = k >= 4 ? F.name : ''; dateEl.textContent = k >= 4 ? today : ''; cb.classList.toggle('on', k >= 4);
    finger.classList.remove('on', 'down');
    if (k < 5) strokes = []; else if (!strokes.length) strokes = synth();
    redraw(); void wrap.offsetWidth; wrap.classList.remove('cut'); doc.classList.remove('snap');
    step = Math.min(k, 5); ended = k >= 6; el = 0; prog(step, 0); ui();
  }

  /* ——— Cei șase pași ——— */
  const scenes = [
    async id => {                                   // 1. Scanezi: găsită → ține nemișcat → fulger → lumina → se desprinde
      status.textContent = F.say[0];
      await sleep(800, id); body.dataset.intro = 'hold'; status.textContent = F.hold;
      await sleep(1050, id); body.dataset.intro = 'scan';
      flash.animate([{ opacity: 0.5 }, { opacity: 0 }], { duration: 300, easing: 'ease-out' });
      await sleep(140, id);
      const o = { duration: 900, easing: 'cubic-bezier(0.45, 0, 0.55, 1)', fill: 'forwards' };
      band.animate([{ top: '0%', opacity: 1 }, { top: '112%', opacity: 1 }], o);
      raw.animate([{ clipPath: 'inset(0% 0 0 0)' }, { clipPath: 'inset(100% 0 0 0)' }], o);
      await sleep(930, id);
      [raw, band].forEach(n => n.getAnimations().forEach(a => a.cancel()));
      status.textContent = F.scanned; body.dataset.intro = 'lift'; ui();
      await sleep(950, id); delete body.dataset.intro; fit(); ui();
    },
    async id => {                                   // 2. Devine text: rândurile se limpezesc, apoi unul se lasă ales ca text
      status.textContent = F.say[1];
      await sleep(300, id);
      band.animate([{ top: '0%', opacity: 1 }, { top: '112%', opacity: 1 }], { duration: 1150, easing: 'cubic-bezier(0.45, 0, 0.55, 1)' });
      doc.classList.remove('photo');
      await sleep(1250, id); row.classList.add('on'); await sleep(750, id);
    },
    async id => {                                   // 3. Schimbi textul: atingere pe cuvânt, rescris literă cu literă
      status.textContent = F.say[2];
      await tap(id, word); row.classList.remove('on'); word.classList.add('open');
      const r = word.getBoundingClientRect(), s = sheet.getBoundingClientRect();
      pillText.textContent = F.word[0];
      pill.style.left = Math.max(6, Math.min(52, (r.left - s.left) / s.width * 100 - 6)) + '%'; pill.style.top = (r.bottom - s.top) / s.height * 100 + 1.6 + '%';
      pill.classList.add('on'); await sleep(480, id);
      for (let t = F.word[0]; t.length;) { t = t.slice(0, -1); pillText.textContent = t || '​'; await sleep(38, id); }
      pillText.textContent = '';
      for (const ch of F.word[1]) { pillText.textContent += ch; await sleep(82, id); }
      await sleep(220, id); await tap(id, pillOk);
      pill.classList.remove('on'); word.textContent = F.word[1]; word.classList.remove('open'); void word.offsetWidth; word.classList.add('done');
      await sleep(600, id);
    },
    async id => {                                   // 4. Completezi: nume, dată, bifă
      status.textContent = F.say[3];
      await tap(id, nameEl.parentElement, 0.14, 0); nameEl.classList.add('caret');
      for (const ch of F.name) { nameEl.textContent += ch; await sleep(68, id); }
      await sleep(180, id); nameEl.classList.remove('caret');
      await tap(id, dateEl.parentElement, 0.14, 0); dateEl.textContent = today; await sleep(220, id);
      await tap(id, cb); cb.classList.add('on'); await sleep(520, id);
    },
    async id => {                                   // 5. Semnezi: atingere pe linie, mărire, invitație; dacă omul nu vrea, semnează filmul
      status.textContent = F.say[4];
      await tap(id, line, 0.3, 0); zoom(true); body.dataset.zoom = '1';
      await sleep(850, id);
      body.dataset.invite = '1'; status.textContent = F.invite; touched = false;
      for (let w = 0; w < 2800 && !touched; w += 100) await sleep(100, id);
      if (touched) while (live || performance.now() - lastInk < 1800) await sleep(150, id);
      else { delete body.dataset.invite; status.textContent = F.say[4]; await draw(id); }
      delete body.dataset.invite; await sleep(450, id);
      zoom(false); delete body.dataset.zoom; await sleep(800, id);
    },
    async id => {                                   // 6. Trimiți: foaia e aruncată în sus; o copie rămâne la tine
      status.textContent = F.say[5];
      finger.style.left = '50%'; finger.style.top = '64%'; finger.classList.add('on'); await sleep(380, id); finger.classList.add('down'); await sleep(200, id);
      wrap.classList.add('fly'); await sleep(820, id); finger.classList.remove('on', 'down');
      wrap.classList.add('cut'); wrap.classList.remove('fly'); void wrap.offsetWidth; wrap.classList.remove('cut'); wrap.classList.add('rise');
      status.textContent = F.sent; await sleep(900, id);
    },
  ];
  async function start(k) {
    apply(k); if (k >= 6) return;
    const id = run; playing = true;
    try { for (let i = k; i < 6; i++) { step = i; el = 0; await scenes[i](id); } apply(6); }
    catch (e) { if (!(e instanceof Stop)) throw e; }
  }
  let before = performance.now();
  (function loop(now) { if (playing && !paused) { el += (now - before) * speed; prog(step, Math.min(1, el / DUR[step])); } before = now; requestAnimationFrame(loop); })(before);

  /* ——— Omul ——— */
  lists.forEach(l => l.addEventListener('click', e => { const b = e.target.closest('button'); if (b) calm ? apply(Math.min(6, +b.dataset.go + 1)) : start(+b.dataset.go); }));
  left.addEventListener('click', () => { paused = !paused; hero.getAnimations({ subtree: true }).forEach(a => (paused ? a.pause() : a.play())); ui(); });
  right.addEventListener('click', () => (calm ? apply(6) : start(0)));
  main.addEventListener('click', () => document.getElementById('get').scrollIntoView({ behavior: calm ? 'auto' : 'smooth' }));
  sheet.addEventListener('pointerdown', e => { if (!body.dataset.invite) return; touched = true; try { sheet.setPointerCapture(e.pointerId); } catch {} live = [at(e)]; redraw(); });
  sheet.addEventListener('pointermove', e => { if (!live || !touched) return; (e.getCoalescedEvents ? e.getCoalescedEvents() : [e]).forEach(c => live.push(at(c))); if (!live.length) live.push(at(e)); redraw(); });
  sheet.addEventListener('pointerup', () => { if (live && touched) { live.done = true; strokes.push(live); live = null; lastInk = performance.now(); redraw(); } });
  sheet.addEventListener('pointercancel', () => { if (!touched) return; live = null; lastInk = performance.now(); if (!strokes.length) touched = false; redraw(); });   // gestul a devenit derulare
  if (hover && !calm) addEventListener('pointermove', e => {
    if (body.dataset.zoom || body.dataset.intro) return;
    const x = e.clientX / innerWidth - 0.5, y = e.clientY / innerHeight - 0.5;
    sheet.style.setProperty('--ry', (x * 4).toFixed(2) + 'deg'); sheet.style.setProperty('--rx', (-y * 3).toFixed(2) + 'deg');
    sheet.style.setProperty('--sx', (-x * 28).toFixed(1) + 'px'); sheet.style.setProperty('--sy', (-y * 18).toFixed(1) + 'px');
  });
  addEventListener('resize', () => { fit(); if (body.dataset.zoom) zoom(true); });

  /* Derularea nu sare peste pași: hero-ul stă pe loc cât treci prin el, iar filmul se grăbește până ajunge din urmă derularea. */
  const reel = $('reel');
  function hurry() {
    const span = reel.offsetHeight - innerHeight, p = span > 0 ? Math.min(1, Math.max(0, -reel.getBoundingClientRect().top / span)) : 0;
    const want = Math.min(6, Math.floor(p * 6 + 0.02));
    speed = !playing ? 1 : p > 0.985 ? 14 : want > step ? 7 : 1;
  }
  addEventListener('scroll', hurry, { passive: true });
  setInterval(hurry, 200);

  /* Pornește când hero-ul e pe ecran; dacă a ieșit cu totul din ecran, filmul e dus la final. */
  fit();
  const frozen = new URLSearchParams(location.search).get('step');           // ?step=0…6: stare fixă, pentru capturi
  /* Intrarea: așteaptă pagina și fonturile (cel puțin cât ține lumina peste nume), apoi numele urcă în antet și foaia cade pe masă. */
  function boot(show) {
    const root = document.documentElement, intro = $('intro');
    if (!intro || !show) { root.classList.remove('boot'); if (intro) intro.remove(); return Promise.resolve(); }
    const loaded = new Promise(r => (document.readyState === 'complete' ? r() : addEventListener('load', r, { once: true })));
    const ready = Promise.race([Promise.all([loaded, document.fonts ? document.fonts.ready : 0]), new Promise(r => setTimeout(r, 2500))]);
    return Promise.all([ready, new Promise(r => setTimeout(r, 1300))]).then(() => new Promise(done => {
      const wm = intro.querySelector('.wm'), from = wm.getBoundingClientRect(), to = document.querySelector('.top .mark').getBoundingClientRect();
      wm.style.transform = `translate(${to.left - from.left}px, ${to.top - from.top}px) scale(${to.height / from.height})`;
      intro.classList.add('out'); root.classList.add('drop'); root.classList.remove('boot');
      setTimeout(() => { intro.remove(); root.classList.remove('drop'); done(); }, 1250);
    }));
  }
  if (frozen !== null) { boot(false); apply(+frozen); }
  else if (calm || !('IntersectionObserver' in window)) { boot(false); apply(6); }
  else {
    let began = false;
    new IntersectionObserver(([e]) => {
      if (e.intersectionRatio >= 0.35) { if (!began) { began = true; boot(true).then(() => start(0)); } }
      else if (playing) apply(6);
      else if (!began) { began = true; boot(false); apply(6); }
    }, { threshold: [0, 0.35] }).observe(hero);
  }
})();

}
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
