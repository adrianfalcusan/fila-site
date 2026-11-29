#!/usr/bin/env python3
"""Construiește site-ul static Filă din src/ în folderul acesta.

    python3 build.py

Scrie: index.html, ro/index.html, privacy/, terms/, support/, ro/confidentialitate/, ro/termeni/, ro/suport/,
assets/site.css și assets/site.js. Fără dependențe. Tot ce e între [paranteze drepte] în texte iese subliniat (de confirmat).
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
from content import DOCS, DRAFT, HOME, LAST, UPDATED, URLS  # noqa: E402

ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2310131c'/%3E%3Crect x='18' y='11' width='28' height='42' rx='2' fill='%23fff'/%3E%3Cpath d='M23 42c3-7 5-7 7-1s4 5 6-1 3-5 5-1' fill='none' stroke='%231733a8' stroke-width='2.4' stroke-linecap='round'/%3E%3C/svg%3E"
X = '<svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg>'
UNDO = '<svg viewBox="0 0 24 24"><path d="M9 13L4.5 8.5 9 4"/><path d="M4.5 8.5H14a5.5 5.5 0 010 11h-3"/></svg>'
SHOTS = ["camera", "hold", "developing", "retext", "retextcheck", "pdfpick", "pdfsel", "retype", "retyped", "pick", "tick", "selected", "sign", "signing", "signed", "throw", "ready"]
CUTS = [0, 5.9, 10.5, 15.4, 20.0, 24.0, 26.2]   # secunda la care începe fiecare pas în assets/app/fila-flow.mp4 (ultimul = sfârșitul)
e = html.escape


def mark(text):
    """Scapă textul și subliniază ce e între [paranteze drepte] (de completat sau de confirmat)."""
    return re.sub(r"\[([^\]]+)\]", r'<span class="draft">[\1]</span>', e(text, quote=False))


def rel(page_url):
    return "../" * page_url.count("/")


def head(lang, title, desc, page, kind):
    r, other = rel(page), "ro" if lang == "en" else "en"
    boot = ", 'boot'" if kind == "home" else ""
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#171b28">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="alternate" hreflang="{lang}" href="{r}{URLS[lang][kind]}">
<link rel="alternate" hreflang="{other}" href="{r}{URLS[other][kind]}">
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="{r}assets/site.css">
<script>document.documentElement.classList.add('js'{boot})</script>
</head>
"""


def top(lang, page, kind):
    r, t, other = rel(page), HOME[lang], "ro" if lang == "en" else "en"
    return f"""<a class="skip" href="#main">{e(t['skip'])}</a>
<div class="sky scene" aria-hidden="true"></div>
<header class="top">
  <a class="mark" href="{r}{URLS[lang]['home']}">{e(t['name'])}</a>
  <nav>
    <a class="glass pill" href="{r}{URLS[other][kind]}" lang="{other}" hreflang="{other}">{e(t['other'])}</a>
    <a class="glass pill" href="{r}{URLS[lang]['home']}#get">{e(t['get'])}</a>
  </nav>
</header>
"""


def bottom(lang, page):
    r, t, u = rel(page), HOME[lang], URLS[lang]
    return f"""<footer class="bottom">
  <nav>
    <a href="{r}{u['privacy']}">{e(t['f_privacy'])}</a>
    <a href="{r}{u['terms']}">{e(t['f_terms'])}</a>
    <a href="{r}{u['support']}">{e(t['f_support'])}</a>
  </nav>
  <small>{e(t['f_copy'])}</small>
</footer>
"""


def words(parts):
    """["text", "cuvânt", "text", …] → text cu cuvintele de pe pozițiile impare făcute butoane."""
    return "".join(f'<button class="w" type="button">{e(p)}</button>' if i % 2 else e(p) for i, p in enumerate(parts))


def steps(t, where):
    rows = "".join(f'<li><button type="button" data-go="{i}" aria-label="{e(n)}"><i></i><span>{e(n)}</span>{"<small>Pro</small>" if i in (1, 2) else ""}</button></li>' for i, n in enumerate(t["steps"]))
    return f'<ol class="steps {where}">{rows}</ol>'


def home(lang):
    t, page = HOME[lang], URLS[lang]["home"]
    r, u = rel(page), URLS[lang]
    notes = [t["n_real"], t["n_real"], t["n_pro"], t["n_pro"], t["n_share"], t["n_sig"], t["n_real"]]
    js = {"hero": {k: t[k] for k in ("say", "hold", "scanned", "invite", "sent", "get", "pause", "play", "replay")}
          | {"word": [t["d_l2"][1], t["d_new"]], "name": t["d_person"]},
          "gestures": t["g6"], "notes": notes, "cuts": CUTS, "edit": {"label": t["e_label"], "ok": t["e_ok"]}}
    frames = "\n".join(f'        <img src="{r}assets/app/{n}.webp" alt="" width="603" height="1311"{"" if i < 2 else " loading=\"lazy\""}>' for i, n in enumerate(SHOTS))
    six = " ".join(f"<span>{e(w)}</span>" for w in t["words6"])
    free = "\n".join(f"          <li>{e(x)}<i></i><b>{e(t['free'])}</b></li>" for x in t["b_free"])
    pro = "\n".join(f'          <li class="in">{e(x)}</li>' for x in t["b_pro_items"])
    items = "\n".join(f"          <li>{e(x)}</li>" for x in t["p_items"])
    return head(lang, t["title"], t["desc"], page, "home") + f"""<body data-intro="find">
<div class="intro" id="intro" aria-hidden="true"><span class="wm"><em>{e(t['name'])}</em><b>{e(t['name'])}</b><i></i></span></div>
{top(lang, page, 'home')}
<main id="main">

<div class="reel" id="reel">
<section class="hero" id="hero" aria-label="{e(t['a_film'])}">
  <div class="say">
    <h1>{e(t['h1'][0])}<em>{e(t['h1'][1])}</em></h1>
    <p class="note">{e(t['h_note'])}</p>
  </div>
  {steps(t, 'side')}
  <div class="stage" id="stage">
    <div class="wrap" id="wrap">
      <div class="hatch" aria-hidden="true"></div>
      <article class="sheet paper" id="sheet">
        <div class="doc photo" id="doc">
          <h2 class="ln" style="--i:0">{e(t['d_h'])}</h2>
          <p class="no ln" style="--i:1">{e(t['d_no'])}</p>
          <div class="rule ln" style="--i:2"></div>
          <ol>
            <li class="ln" style="--i:3">{e(t['d_l1'])}</li>
            <li class="ln" style="--i:5"><span class="pick" id="pickrow">{e(t['d_l2'][0])}<button class="w" id="word" type="button">{e(t['d_l2'][1])}</button>{e(t['d_l2'][2])}</span></li>
            <li class="ln" style="--i:7">{e(t['d_l3'])}</li>
          </ol>
          <p class="box ln" style="--i:9"><span class="cb" id="cb"><svg viewBox="0 0 24 24"><path d="M4 12.5l5.5 6L21 4"/></svg></span>{e(t['d_box'])}</p>
          <div class="fields">
            <div class="field ln" style="--i:10"><span>{e(t['d_name'])}</span><span class="line"><b class="val" id="f-name"></b></span></div>
            <div class="field ln" style="--i:11"><span>{e(t['d_date'])}</span><span class="line"><b class="val" id="f-date"></b></span></div>
            <div class="field ln" style="--i:12"><span>{e(t['sig'])}</span><span class="line" id="line"><i class="dot" aria-hidden="true"></i></span></div>
          </div>
        </div>
        <canvas id="ink" aria-hidden="true"></canvas>
        <div class="raw" id="raw" aria-hidden="true"></div>
        <div class="band" id="band" aria-hidden="true"></div>
        <i class="finger" id="finger" aria-hidden="true"></i>
      </article>
      <div class="edge" aria-hidden="true"></div>
    </div>
  </div>
  <div class="dock">
    {steps(t, 'row')}
    <p class="status" id="status" aria-live="polite"></p>
    <div class="controls">
      <button class="glass round hide" id="left" aria-label="{e(t['pause'])}"></button>
      <button class="primary hide" id="main-action">{e(t['get'])}</button>
      <span class="shutter" id="shutter" aria-hidden="true"><svg viewBox="0 0 62 62"><circle cx="31" cy="31" r="29"/></svg></span>
      <button class="glass round hide" id="right" aria-label="{e(t['replay'])}">{UNDO}</button>
    </div>
  </div>
  <div class="scrim t"></div><div class="scrim b"></div>
</section>
</div>
<div class="flash" id="flash"></div>

<section class="take" id="gestures" aria-label="{e(' '.join(t['words6']))}">
  <div class="pin">
    <h2 class="words">{six}</h2>
    <div class="copy">
      <p class="sub">{e(t['g6'][0])}</p>
      <p class="note">{e(t['n_real'])}</p>
    </div>
    <div class="screen">
      <video muted playsinline preload="auto" poster="{r}assets/app/fila-flow.jpg" aria-label="{e(t['g_alt'])}"><source src="{r}assets/app/fila-flow.mp4" type="video/mp4"></video>
    </div>
    <div class="rail" aria-hidden="true"><i></i></div>
  </div>
</section>

<section class="desk two" id="papers">
  <div class="spread">
    <article class="leaf paper" id="privacy" data-reveal>
      <div class="page">
        <h2>{e(t['p_h'])}</h2>
        <div class="rule"></div>
        <p class="lead">{e(t['p_lead'])}</p>
        <ol>
{items}
        </ol>
        <p class="foot"><a href="{r}{u['privacy']}">{e(t['p_link'])}</a></p>
      </div>
    </article>
    <article class="leaf paper" id="price" data-reveal>
      <div class="page">
        <h2>{e(t['b_h'])}</h2>
        <div class="rule"></div>
        <ul class="bill">
{free}
          <li class="head">{e(t['b_pro'])}</li>
{pro}
          <li>{e(t['b_year'])}<i></i><b>{e(t['b_year_p'])}</b></li>
          <li>{e(t['b_once'])}<i></i><b>{e(t['b_once_p'])}</b></li>
        </ul>
        <p class="soft">{e(t['b_note'])}</p>
        <p class="soft foot"><span class="draft">{e(t['b_draft'])}</span></p>
      </div>
    </article>
  </div>
  <p class="status cap">{e(t['p_status'])} {e(t['b_status'])}</p>
</section>

<section class="last" id="get">
  <h2 data-rise>{e(t['l_h'][0])}<em>{e(t['l_h'][1])}</em></h2>
  <div class="store" data-rise style="--n:1">
    <a class="primary" role="link" aria-disabled="true">{e(t['l_btn'])}</a>
    <p class="note">{e(t['l_fine'])}</p>
  </div>
</section>

</main>
{bottom(lang, page)}
<script>window.FILA = {json.dumps(js, ensure_ascii=False)};</script>
<script src="{r}assets/site.js"></script>
</body>
</html>
"""


def doc(lang, kind):
    title, desc, sections = DOCS[kind][lang]
    page, name = URLS[lang][kind], HOME[lang]["name"]
    out = []
    for h, paras in sections:
        out.append(f"      <h2>{e(h)}</h2>")
        items = []
        for p in paras + [""]:
            if p.startswith("- "):
                items.append(f"        <li>{mark(p[2:])}</li>")
                continue
            if items:
                out.append("      <ul>\n" + "\n".join(items) + "\n      </ul>")
                items = []
            if p:
                p = re.sub(r"([\w.+-]+@[\w.-]+\.\w+)", r'<a href="mailto:\1">\1</a>', mark(p))
                out.append(f"      <p>{p}</p>")
    return head(lang, f"{title} — {name}", desc, page, kind) + f"""<body>
{top(lang, page, kind)}
<main id="main" class="docdesk">
  <article class="long paper">
    <div class="inner">
      <h1>{e(title)}</h1>
      <div class="rule"></div>
      <p class="soft">{e(LAST[lang] + UPDATED[lang])}</p>
{chr(10).join(out)}
    </div>
  </article>
</main>
{bottom(lang, page)}
<script src="{rel(page)}assets/site.js"></script>
</body>
</html>
"""


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    print(f"{path}  {len(text.encode()) / 1024:.1f} KB")


if __name__ == "__main__":
    src = ROOT / "src"
    css = (ROOT / "assets" / "base.css").read_text() + "\n" + (src / "hero.css").read_text() + "\n" + (src / "home.css").read_text()
    hero = (src / "hero.js").read_text()
    write("assets/site.css", css)
    write("assets/site.js", "if (document.getElementById('sheet')) {\n" + hero + "\n}\n" + (src / "home.js").read_text())
    for lang in ("en", "ro"):
        write(URLS[lang]["home"] + "index.html", home(lang))
        for kind in ("privacy", "terms", "support"):
            write(URLS[lang][kind] + "index.html", doc(lang, kind))
