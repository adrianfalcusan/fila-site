/* Doar pentru runda de alegere: arată în colțul din stânga sus pe ce direcție ești și te lasă să sari la celelalte.
   Dispare din site-ul final. */
(() => {
  const dirs = [['a', 'A', 'Foaia'], ['b', 'B', 'Trei gesturi'], ['c', 'C', 'Masa'], ['ac', 'A+C', 'Foaia, cu scanare']];
  const here = location.pathname.replace(/\/index\.html$/, '/').split('/').filter(Boolean).pop();
  const css = document.createElement('style');
  css.textContent = `
    .mark { visibility: hidden; }
    .pick { position: fixed; z-index: 50; left: var(--m); top: 14px; display: flex; align-items: center; gap: 2px; height: 40px; padding: 4px; border-radius: 20px;
      background: rgba(20, 22, 30, 0.72); -webkit-backdrop-filter: blur(20px); backdrop-filter: blur(20px); box-shadow: inset 0 0 0 1px rgba(255, 255, 255, 0.14); font: 600 13px/1 var(--ui); letter-spacing: -0.01em; }
    .pick a { display: grid; place-items: center; min-width: 32px; height: 32px; padding: 0 9px; border-radius: 16px; color: rgba(255, 255, 255, 0.6); }
    .pick a:hover { color: #fff; }
    .pick a.on { background: #fff; color: #000; }
    .pick span { padding: 0 12px 0 8px; color: #fff; white-space: nowrap; }
    @media (max-width: 720px) { .pick span { display: none; } .pick a { min-width: 28px; padding: 0 6px; } }`;
  document.head.appendChild(css);
  const nav = document.createElement('nav');
  nav.className = 'pick'; nav.setAttribute('aria-label', 'Direcții');
  nav.innerHTML = dirs.map(([p, k]) => `<a href="../${p}/"${p === here ? ' class="on" aria-current="page"' : ''}>${k}</a>`).join('') +
    `<span>${(dirs.find(d => d[0] === here) || [, , ''])[2]}</span>`;
  document.body.appendChild(nav);
})();
