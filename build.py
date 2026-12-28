#!/usr/bin/env python3
"""Build the static site for 《A Bakery Called Spring》 (Hearthline #1) by Vivienne Seo.

v2 — warm winter magazine redesign (2026-12-24).
v3 — Kindle eBook live (Amazon) + Special Illustrated Edition preview (2026-12-27).
v3.2 — all three editions AVAILABLE NOW: Kindle · Special Illustrated Edition paperback · Japanese illustrated edition (2026-12-28).

Reads:
  content/prologue.md  — the original free prologue
Generates:
  index.html · 404.html · robots.txt · sitemap.xml
CSS and JS live in assets/style.css and assets/site.js (hand written).
Images live in assets/ (see prepare_assets.py for the WebP conversions).
"""
from pathlib import Path
import html
import re

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://a-bakery-called-spring.vercel.app/"
AMAZON_URL = "https://www.amazon.com/dp/B0HXXV5MGC"
AMAZON_ILLUSTRATED_URL = "https://www.amazon.com/dp/B0HXYR3YKT"
AMAZON_JA_URL = "https://www.amazon.co.jp/dp/B0HY12TXMY"
BRIDGE_URL = "https://kpop-inc-daily.vercel.app/?utm_source=hearthline_site&utm_medium=footer&utm_campaign=bakery_called_spring"
PDF_PATH = "downloads/hearthline-winter-bookmark-and-recipe-cards.pdf"
ILLUSTRATED_SPEC = "1990s Korean sunjeong manhwa ink-and-screentone style · 24 full-chapter black & white illustrations · 196 pages · 5 × 8 in paperback"

ANALYTICS = """<!-- Vercel Web Analytics (free Hobby) -->
<script>
  window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
</script>
<script defer src="/_vercel/insights/script.js"></script>"""


def smart_quotes(s: str) -> str:
    out = []
    for i, ch in enumerate(s):
        prev = s[i - 1] if i > 0 else " "
        nxt = s[i + 1] if i + 1 < len(s) else " "
        if ch == '"':
            out.append("\u201c" if (i == 0 or prev in " \t\n([") else "\u201d")
        elif ch == "'":
            if prev.isalnum():
                out.append("\u2019")
            elif nxt.isalnum():
                out.append("\u2018")
            else:
                out.append("\u2019")
        else:
            out.append(ch)
    return "".join(out)


def inline_md(text: str) -> str:
    esc = html.escape(smart_quotes(text), quote=False)
    esc = re.sub(r"\*(.+?)\*", r"<em>\1</em>", esc)
    return esc


def load_prologue():
    raw = (ROOT / "content" / "prologue.md").read_text(encoding="utf-8").strip()
    lines = raw.splitlines()
    title = lines[0].lstrip("# ").strip()
    dateline = ""
    paras = []
    buf = []
    for ln in lines[1:]:
        s = ln.strip()
        if not s:
            if buf:
                paras.append(" ".join(buf))
                buf = []
            continue
        buf.append(s)
    if buf:
        paras.append(" ".join(buf))
    if paras and re.fullmatch(r"\*.+\*", paras[0]):
        dateline = paras.pop(0).strip("*").strip()
    words = sum(len(re.sub(r"\*", "", p).split()) for p in paras)
    return title, dateline, paras, words


PROLOGUE_TITLE, PROLOGUE_DATELINE, PROLOGUE_PARAS, PROLOGUE_WORDS = load_prologue()


# ---------------------------------------------------------------- icons ------
ICONS = {
    "whisk": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M24 4v11"/><path d="M18.5 15c0 11 2.2 19 5.5 19s5.5-8 5.5-19"/><path d="M21 15c0 9 1.2 16 3 19"/><path d="M27 15c0 9-1.2 16-3 19"/><path d="M17 15h14"/></svg>',
    "key": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="15" cy="24" r="7.5"/><path d="M22.5 24H43"/><path d="M36 24v8"/><path d="M42 24v5"/></svg>',
    "jar": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 19h20v18a5 5 0 0 1-5 5H19a5 5 0 0 1-5-5z"/><rect x="12" y="13" width="24" height="6" rx="2"/><circle cx="21" cy="28" r="2"/><circle cx="28" cy="34" r="1.5"/><circle cx="26" cy="25" r="1"/></svg>',
    "cassette": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="13" width="38" height="24" rx="3"/><circle cx="16" cy="25" r="4.5"/><circle cx="32" cy="25" r="4.5"/><path d="M14 37l3 5h14l3-5"/><path d="M20 25h8"/></svg>',
    "mic": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="17" y="5" width="14" height="23" rx="7"/><path d="M11 23c0 8 6 13 13 13s13-5 13-13"/><path d="M24 36v7"/><path d="M17 43h14"/><path d="M21 12h6"/><path d="M21 17h6"/></svg>',
}


# ------------------------------------------------------------------ cast -----
CAST = [
    {
        "id": "mira", "monogram": "MC", "name": "Mira Cho", "icon": "whisk",
        "tag": "The one who left",
        "role": "29 · Pastry chef · Born in Hearthline, made in Seattle",
        "hook": "Grumpy on the outside, exact on the inside — she shows love by feeding people.",
    },
    {
        "id": "grady", "monogram": "GH", "name": "Grady Hale", "icon": "key",
        "tag": "The one who stayed",
        "role": "31 · Hale Hardware · Host of The Long Night, 88.7 The Hearth",
        "hook": "Sunshine with a toolbox — he makes a favor sound like a natural law.",
    },
    {
        "id": "halmoni", "monogram": "YH", "name": "Young-hee Cho — “Halmoni”", "icon": "jar",
        "tag": "The one who started it",
        "role": "Founder of Bom Bakery · 14 Main Street, since 1987",
        "hook": "She sells spring in the darkest month of the year.",
    },
    {
        "id": "josie", "monogram": "JH", "name": "Josie Hale", "icon": "cassette",
        "tag": "The one who tells the truth",
        "role": "8 · Second grader · The town's youngest broadcaster",
        "hook": "Eight years old and more accurate than most adults.",
    },
    {
        "id": "wend", "monogram": "WP", "name": "Wendell “Wend” Pike", "icon": "mic",
        "tag": "The one who keeps the line open",
        "role": "71 · Operator & engineer · KHTH 88.7 since 1980",
        "hook": "The voice that answers “The line is open” — and refuses, to this day, to replace the old tape machine.",
    },
]


# -------------------------------------------------------------- lookbook -----
PHOTOCARDS = [
    {"key": "mira-01-winter-editorial", "no": "01", "who": "Mira", "full": "Mira Cho", "season": "Winter",
     "concept": "Winter Bakery Editorial",
     "alt": "Mira Cho, seen from behind in a camel coat and cream scarf, walking down snowy Main Street with a paper bag of bread."},
    {"key": "grady-01-winter-editorial", "no": "02", "who": "Grady", "full": "Grady Hale", "season": "Winter",
     "concept": "Midnight Radio Editorial",
     "alt": "Grady Hale in profile under a snowy streetlamp, charcoal turtleneck, wool coat and vintage headphones."},
    {"key": "mira-02-seoul-hip", "no": "03", "who": "Mira", "full": "Mira Cho", "season": "Seoul",
     "concept": "Seoul Street-Idol Chic",
     "alt": "Mira Cho on a neon-lit Seoul side street at dusk, oversized black leather jacket and slick trousers."},
    {"key": "grady-02-seoul-hip", "no": "04", "who": "Grady", "full": "Grady Hale", "season": "Seoul",
     "concept": "Hip Idol Off-Duty",
     "alt": "Grady Hale from behind on a Seoul night street, minimal black bomber jacket, hood and silver earphones."},
    {"key": "mira-03-summer-breeze", "no": "05", "who": "Mira", "full": "Mira Cho", "season": "Summer",
     "concept": "Summer Getaway",
     "alt": "Mira Cho in a white linen dress with a rattan bag on a sunlit beach."},
    {"key": "grady-03-summer-breeze", "no": "06", "who": "Grady", "full": "Grady Hale", "season": "Summer",
     "concept": "Summer Afternoon",
     "alt": "Grady Hale from behind on a beach at sunset, white linen shirt, ivory trousers and a jacket over one shoulder."},
]

FILTERS = [
    ("all", "All"), ("mira", "Mira"), ("grady", "Grady"),
    ("winter", "Winter"), ("seoul", "Seoul"), ("summer", "Summer"),
]

ILLUSTRATED_GALLERY = [
    {"file": "cover-special.webp", "w": 640, "h": 1025, "kicker": "The Book",
     "title": "Special Illustrated Edition — front cover", "sub": "Paperback · 5 × 8 in · 196 pages",
     "alt": "Front cover of the Special Illustrated Edition: snowy Main Street at blue hour, warm bakery windows, a figure carrying a lantern, and a gold SPECIAL ILLUSTRATED EDITION badge."},
    {"file": "sample-ch09-p067.webp", "w": 600, "h": 960, "kicker": "Page 67",
     "title": "Chapter Nine — The Girl Who Left", "sub": "Mira · Thursday, December 17",
     "alt": "Page 67 of the Special Illustrated Edition: a black-and-white manhwa panel of Mira and Grady at the bakery table with a speech balloon, above the novel prose."},
    {"file": "sample-ch22-p167.webp", "w": 600, "h": 960, "kicker": "Page 167",
     "title": "Chapter Twenty-Two — Live from Bom", "sub": "Grady · Thursday, December 31 · 10 p.m. – midnight",
     "alt": "Page 167 of the Special Illustrated Edition: a black-and-white manhwa panel of Grady at the microphone and Mira in her apron, the whole town watching from the bakery."},
]

PREVIEWS = [
    {"file": "pdf-p1.webp", "no": "01", "title": "Two winter bookmarks",
     "sub": "The Long Night · Bom, like home with a B", "alt": "Page 1 of the keepsake PDF: two winter bookmarks to cut out."},
    {"file": "pdf-p2.webp", "no": "02", "title": "Recipe card 01 — Snow Buns",
     "sub": "Grandmother's Snow Buns · Bom Bakery", "alt": "Page 2 of the keepsake PDF: the Grandmother's Snow Buns recipe card."},
    {"file": "pdf-p3.webp", "no": "03", "title": "Recipe card 02 — Yuja Cream Brioche",
     "sub": "Warm Yuja Cream Brioche · Bom Bakery", "alt": "Page 3 of the keepsake PDF: the Warm Yuja Cream Brioche recipe card."},
]


# -------------------------------------------------------------- moodboard ----
SIDE_A = [
    ("Lantern Hill", "The Frostline Trio", "3:12", "the drive up Quarry Road, headlights on the snow"),
    ("Snow on the Awning", "", "2:48", "the town before anyone's awake"),
    ("Quarry Road, 11:40", "", "3:26", "a call you almost didn't make"),
    ("The Hearthline Waltz", "The Frostline Trio", "2:57", "the Longest Night, lanterns along Main"),
    ("Flour and Pine", "", "3:05", "five a.m. at the bakery, the oven warming"),
]
SIDE_B = [
    ("Second Snow", "", "3:40", "falls on what you choose"),
    ("The Line Is Open", "", "2:31", "Wend, answering the studio phone"),
    ("Candlelight, Wood Oven", "", "3:18", "no power on the street — except one window"),
    ("What You'd Carry", "", "2:55", "the night-line question, instrumental"),
    ("Good Night, Hearthline", "", "1:58", "the sign-off, after the last record"),
]


def track_list(side, tracks):
    items = []
    for i, (title, artist, length, note) in enumerate(tracks, start=1):
        by = f'<span class="track-artist">{html.escape(artist)}</span>' if artist else ""
        items.append(
            f'<li class="track"><span class="track-no">{side}{i}</span>'
            f'<span class="track-body"><span class="track-title">{html.escape(title)}</span>{by}'
            f'<span class="track-note">{html.escape(note)}</span></span>'
            f'<span class="track-len">{length}</span></li>'
        )
    return "\n".join(items)


# ------------------------------------------------------------------ HTML -----
def cast_card(p):
    return f"""
          <article class="cast-card" id="person-{p['id']}">
            <div class="cast-top">
              <span class="cast-monogram" aria-hidden="true">{p['monogram']}</span>
              <span class="cast-icon" aria-hidden="true">{ICONS[p['icon']]}</span>
            </div>
            <p class="cast-tag">{html.escape(p['tag'])}</p>
            <h3 class="cast-name">{html.escape(p['name'])}</h3>
            <p class="cast-role">{html.escape(p['role'])}</p>
            <p class="cast-hook">{html.escape(p['hook'])}</p>
          </article>"""


def photocard(p, idx):
    tags = f"{p['who'].lower()} {p['season'].lower()}"
    return f"""
          <button type="button" class="photocard" data-lb-group="photocards" data-lb-index="{idx}"
                  data-tags="{tags}" data-title="{html.escape(p['full'])}" data-sub="Card {p['no']} · {html.escape(p['concept'])}"
                  aria-label="Open photocard {p['no']}: {html.escape(p['who'])} — {html.escape(p['concept'])}">
            <span class="photocard-frame">
              <img src="assets/photocards/{p['key']}.webp" width="1080" height="1350" loading="lazy" alt="{html.escape(p['alt'])}">
            </span>
            <span class="photocard-meta">
              <span class="pc-line"><span class="pc-no">{p['no']}</span><span class="pc-name">{html.escape(p['full'])}</span><span class="pc-season">{html.escape(p['season'])}</span></span>
              <span class="pc-concept">{html.escape(p['concept'])}</span>
            </span>
          </button>"""


def illus_card(p, idx):
    return f"""
          <figure class="illus-item">
            <button type="button" class="illus-btn" data-lb-group="illustrated" data-lb-index="{idx}"
                    data-title="{html.escape(p['title'])}" data-sub="{html.escape(p['sub'])}"
                    aria-label="Enlarge {html.escape(p['title'])}">
              <img src="assets/illustrated/{p['file']}" width="{p['w']}" height="{p['h']}" loading="lazy" alt="{html.escape(p['alt'])}">
              <span class="illus-zoom" aria-hidden="true">View page</span>
            </button>
            <figcaption>
              <span class="illus-kicker">{html.escape(p['kicker'])}</span>
              <strong>{html.escape(p['title'])}</strong>
              <span>{html.escape(p['sub'])}</span>
            </figcaption>
          </figure>"""


def preview_card(p, idx):
    return f"""
          <figure class="postcard">
            <button type="button" class="postcard-btn" data-lb-group="postcards" data-lb-index="{idx}"
                    data-title="{html.escape(p['title'])}" data-sub="Keepsake PDF · Page {p['no']}"
                    aria-label="Enlarge PDF page {p['no']}: {html.escape(p['title'])}">
              <img src="assets/previews/{p['file']}" width="980" height="1268" loading="lazy" alt="{html.escape(p['alt'])}">
              <span class="postcard-zoom" aria-hidden="true">View page</span>
            </button>
            <figcaption>
              <span class="pc-page">Page {p['no']}</span>
              <strong>{html.escape(p['title'])}</strong>
              <span>{html.escape(p['sub'])}</span>
            </figcaption>
          </figure>"""


def build_index():
    leading = PROLOGUE_PARAS[:3]
    rest = PROLOGUE_PARAS[3:]
    read_min = max(1, round(PROLOGUE_WORDS / 230))

    lead_html = "\n        ".join(f"<p>{inline_md(p)}</p>" for p in leading)
    rest_html = "\n        ".join(f"<p>{inline_md(p)}</p>" for p in rest)

    cast_html = "".join(cast_card(p) for p in CAST)
    photo_html = "".join(photocard(p, i) for i, p in enumerate(PHOTOCARDS))
    filter_html = "".join(
        f'<button type="button" class="filter{" is-active" if key == "all" else ""}" data-filter="{key}" '
        f'aria-pressed="{"true" if key == "all" else "false"}">{label}</button>'
        for key, label in FILTERS
    )
    preview_html = "".join(preview_card(p, i) for i, p in enumerate(PREVIEWS))
    illus_html = "".join(illus_card(p, i) for i, p in enumerate(ILLUSTRATED_GALLERY))

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>A Bakery Called Spring — A Hearthline Novel by Vivienne Seo</title>
<meta name="description" content="A Bakery Called Spring: a closed-door small-town winter second chance romance by Vivienne Seo (Hearthline #1). Available now on Amazon: Kindle ($4.99 · Kindle Unlimited · KDP Select), the Limited Special Illustrated Edition paperback ($16.99 · 24 black-and-white manhwa illustrations), and the Japanese illustrated edition 『春という名のベーカリー』 (¥580). Read the free prologue, browse the lookbook, and print the winter keepsake PDF.">
<meta name="author" content="Vivienne Seo">
<meta name="theme-color" content="#0a1c22">
<link rel="canonical" href="{SITE_URL}">
<meta property="og:type" content="book">
<meta property="og:site_name" content="Hearthline">
<meta property="og:title" content="A Bakery Called Spring — A Hearthline Novel by Vivienne Seo">
<meta property="og:description" content="She came home to sell her grandmother's bakery before the New Year. He's the small-town radio host who's been waiting for the second snow — and he's already in love with her voice.">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:image" content="{SITE_URL}assets/cover.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="A Bakery Called Spring — A Hearthline Novel by Vivienne Seo">
<meta name="twitter:description" content="Available now: Kindle ($4.99), the Limited Special Illustrated Edition paperback ($16.99), and the Japanese edition 『春という名のベーカリー』. A small-town winter second chance romance — read the free prologue.">
<meta name="twitter:image" content="{SITE_URL}assets/cover.jpg">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/playfair-display-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/cormorant-garamond-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip-link" href="#book">Skip to content</a>

<header class="site-header" id="site-header">
  <div class="header-inner">
    <a class="brand" href="#book" aria-label="A Bakery Called Spring — back to top">
      <span class="brand-mark" aria-hidden="true">B</span>
      <span class="brand-text">A Bakery Called Spring</span>
    </a>
    <button type="button" class="nav-toggle" id="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">
      <span></span><span></span><span></span>
    </button>
    <nav class="site-nav" id="site-nav" aria-label="Sections of this page">
      <a href="#book">The Book</a>
      <a href="#editions">Editions</a>
      <a href="#prologue">Prologue</a>
      <a href="#characters">Characters</a>
      <a href="#lookbook">Lookbook</a>
      <a href="#postcards">Postcards</a>
      <a href="#radio">Radio</a>
      <a href="#event">Event</a>
    </nav>
  </div>
  <div class="scroll-progress" aria-hidden="true"><span id="scroll-bar"></span></div>
</header>

<main>

  <!-- 1 · HERO / THE BOOK -->
  <section class="hero" id="book" aria-labelledby="hero-title">
    <canvas id="snow" class="snow" aria-hidden="true"></canvas>
    <div class="hero-glow" aria-hidden="true"></div>
    <div class="hero-inner">
      <figure class="hero-cover">
        <div class="cover-frame">
          <img src="assets/cover.jpg" width="900" height="1440" alt="Cover of A Bakery Called Spring by Vivienne Seo: a snowy Main Street at blue hour, warm bakery windows, a figure carrying a lantern toward the red light of a hilltop radio tower." fetchpriority="high">
        </div>
        <figcaption>A Hearthline Novel · Book One</figcaption>
      </figure>
      <div class="hero-copy">
        <p class="eyebrow gold">A Hearthline Novel · Book One</p>
        <h1 class="hero-title" id="hero-title">A Bakery Called <span class="script">Spring</span></h1>
        <p class="hero-sub">A Small-Town Winter Second Chance Romance</p>
        <p class="hero-author">by <strong>Vivienne Seo</strong></p>
        <p class="hero-hook">She came home to sell her grandmother's bakery before the New Year. He's the small-town radio host who's been waiting for the second snow — and he's already in love with her voice.</p>
        <ul class="chips" aria-label="About the book">
          <li>Hearthline, Washington</li>
          <li>Closed-door · PG-13</li>
          <li>Guaranteed HEA</li>
          <li>No cliffhanger</li>
        </ul>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{AMAZON_URL}" target="_blank" rel="noopener">Buy on Amazon Kindle · $4.99</a>
          <a class="btn btn-secondary" href="#prologue">Read the Prologue</a>
          <a class="btn btn-secondary" href="#event">Pitch Hearthline #2 Idea</a>
        </div>
        <p class="launch-pill is-live">
          <span class="live-badge"><span class="live-dot" aria-hidden="true"></span>3 Editions · Available Now</span>
          <span class="pill-sep" aria-hidden="true">·</span><span>Kindle · Illustrated Paperback · 日本語版</span>
        </p>
        <div class="hero-editions" aria-label="Buy each edition">
          <span class="hero-editions-label">Buy now</span>
          <a href="{AMAZON_URL}" target="_blank" rel="noopener">Kindle · $4.99</a>
          <a href="{AMAZON_ILLUSTRATED_URL}" target="_blank" rel="noopener">Illustrated Paperback · $16.99</a>
          <a href="{AMAZON_JA_URL}" target="_blank" rel="noopener">日本語版 · ¥580</a>
        </div>
        <p class="hero-note"><a class="text-link light" href="#editions">All three editions are available now — compare them →</a></p>
      </div>
    </div>
    <div class="hero-foot" aria-hidden="true">
      <span>88.7 FM · The Long Night</span><span>Tuesday &amp; Friday</span><span>10 p.m. – midnight</span>
    </div>
  </section>

  <!-- 2 · EDITIONS — ALL THREE AVAILABLE NOW: KINDLE · SPECIAL ILLUSTRATED PAPERBACK · JAPANESE ILLUSTRATED EDITION -->
  <section class="editions scene-cream" id="editions" aria-labelledby="editions-heading">
    <div class="wrap">
      <header class="sec-head center">
        <p class="eyebrow amber">The Book · Three Editions</p>
        <h2 id="editions-heading">One Story, Three Ways to <span class="script dark-script">Hold It</span></h2>
        <p class="lede">Originally written as a text-only novel, it's available now in three editions — the Kindle eBook, a limited Special Illustrated Edition paperback with 24 black-and-white manhwa illustrations added, and the Japanese illustrated edition <span class="ja-keep" lang="ja">『春という名のベーカリー』</span>. All three are on sale now.</p>
      </header>

      <div class="edition-grid">
        <article class="edition-card edition-live">
          <div class="edition-top">
            <span class="edition-kind">Standard Edition · Kindle</span>
            <span class="live-badge"><span class="live-dot" aria-hidden="true"></span>Available Now</span>
          </div>
          <h3 class="edition-name">A Bakery Called Spring <span>Kindle &amp; standard paperback — pure cozy prose</span></h3>
          <p class="edition-desc">Originally written as a text-only novel: the Kindle eBook and the standard paperback are pure prose — 24 chapters, 38,000 words, closed-door slow burn. Read it on your phone, tablet, or Kindle.</p>
          <ul class="edition-facts">
            <li><b>$4.99</b><span>Kindle price</span></li>
            <li><b>Kindle Unlimited</b><span>Read free in KU</span></li>
            <li><b>KDP Select</b><span>Kindle eBook</span></li>
          </ul>
          <a class="btn btn-primary" href="{AMAZON_URL}" target="_blank" rel="noopener">Buy on Amazon Kindle · $4.99</a>
          <p class="edition-fine">$4.99 · Kindle Unlimited · KDP Select · Available now on Amazon</p>
        </article>

        <article class="edition-card edition-illustrated edition-live">
          <div class="edition-top">
            <span class="edition-kind">Limited Edition · Paperback 5 × 8 in</span>
            <span class="live-badge"><span class="live-dot" aria-hidden="true"></span>Available Now</span>
          </div>
          <h3 class="edition-name">Special Illustrated Edition <span>Limited Edition Paperback — same story, 24 illustrated chapters</span></h3>
          <p class="edition-desc">Normally, even the paperback is pure text only. This <strong>limited Special Illustrated Edition</strong> adds 24 full-chapter 1990s Korean sunjeong manhwa-style black &amp; white illustrations — ink panels, speech balloons and screentone narration woven into the pages.</p>
          <ul class="edition-facts">
            <li><b>$16.99</b><span>Paperback</span></li>
            <li><b>24</b><span>Chapter illustrations</span></li>
            <li><b>196</b><span>Pages · black &amp; white</span></li>
          </ul>
          <a class="btn btn-primary" href="{AMAZON_ILLUSTRATED_URL}" target="_blank" rel="noopener">Buy the Paperback · $16.99</a>
          <p class="edition-fine">$16.99 · Paperback · ISBN 979-8-157-19521-2 · Available now on Amazon</p>
          <a class="text-link" href="#illustrated">Preview the pages inside →</a>
        </article>

        <article class="edition-card edition-ja edition-live">
          <div class="edition-top">
            <span class="edition-kind">Japanese Edition · Kindle</span>
            <span class="live-badge"><span class="live-dot" aria-hidden="true"></span>Available Now</span>
          </div>
          <h3 class="edition-name" lang="ja">春という名のベーカリー <span class="ja-sub">日本語イラスト特別版 · 小さな町の冬、もう一度の恋</span></h3>
          <p class="edition-desc">The complete story in Japanese, published as <strong lang="ja">『春という名のベーカリー』</strong> — an illustrated special edition with 24 black-and-white manga-style chapter cuts (<span lang="ja">全24章 モノクロ漫画カット収録</span>) across all 24 chapters. Read it on Amazon.co.jp or in Kindle Unlimited.</p>
          <ul class="edition-facts">
            <li><b>¥580</b><span>Kindle price</span></li>
            <li><b>Kindle Unlimited</b><span>Read free in KU</span></li>
            <li><b lang="ja">全24章</b><span lang="ja">漫画カット収録</span></li>
          </ul>
          <a class="btn btn-primary" href="{AMAZON_JA_URL}" target="_blank" rel="noopener">Buy on Amazon.co.jp · ¥580</a>
          <p class="edition-fine">¥580 · Kindle Unlimited · <span lang="ja">全24章 モノクロ漫画カット収録</span> · Available now on Amazon.co.jp</p>
        </article>
      </div>

      <div class="illus-block" id="illustrated">
        <div class="illus-head">
          <p class="eyebrow amber">A First Look Inside</p>
          <h3>Special Illustrated Edition <span class="live-badge"><span class="live-dot" aria-hidden="true"></span>Available Now</span></h3>
        </div>
        <div class="illus-grid">{illus_html}
        </div>
        <p class="illus-caption">{html.escape(ILLUSTRATED_SPEC)}</p>
      </div>

      <div class="edition-story">
        <p class="eyebrow amber">About the Book</p>
        <h3>A Hearthline Novel · Book One</h3>
        <div class="story-copy">
          <p>She came home to sell her grandmother's bakery before the New Year. He's the small-town radio host who's been waiting for the second snow — and he's already in love with her voice.</p>
          <p>Han Mira Cho left Hearthline, Washington ten years ago. Now she's back for two weeks to settle her halmoni's bakery, Bom, and sell the brick building on Main Street before the New Year — but Halmoni promised the whole town snow buns for the Longest Night festival, and Mira has never broken a promise.</p>
          <p>Snowed in at the bakery, trading repairs for flour, falling for each other one late-night call at a time, they have until the solstice to decide what the tape was worth — and whether the second snow can be a second chance.</p>
        </div>
        <p class="edition-imprint">Hearthline · Vivienne Seo</p>
      </div>
    </div>
  </section>

  <!-- 3 · FREE PROLOGUE (art background + collapsible paper card) -->
  <section class="prologue scene" id="prologue" aria-labelledby="prologue-heading">
    <div class="scene-bg" aria-hidden="true"></div>
    <div class="wrap">
      <header class="sec-head center light">
        <p class="eyebrow gold">Free Prologue · Read it right here</p>
        <h2 id="prologue-heading">Before the <span class="script">Second Snow</span></h2>
        <p class="lede">Five winters before Mira comes home, the town's night radio host takes a call he can't forget. No sign-up, no email.</p>
      </header>

      <article class="paper-card prologue-card" aria-label="Prologue of A Bakery Called Spring">
        <div class="paper-head">
          <span class="paper-series">Hearthline #1 · Prologue</span>
          <span class="paper-meta">5 winters before · {PROLOGUE_WORDS:,} words · {read_min} min</span>
        </div>
        <h3 class="prologue-title">{html.escape(PROLOGUE_TITLE)}</h3>
        <p class="dateline">{html.escape(PROLOGUE_DATELINE)}</p>
        <div class="prose">
        {lead_html}
        </div>
        <div class="prose prose-more" id="prologue-more" hidden>
        {rest_html}
        </div>
        <div class="prologue-toggle-wrap">
          <button type="button" class="btn btn-ghost prologue-toggle" id="prologue-toggle" aria-expanded="false" aria-controls="prologue-more">Read the full prologue <span class="toggle-arrow" aria-hidden="true">↓</span></button>
          <p class="prologue-toggle-note" id="prologue-toggle-note">Showing the opening — tap to read all {PROLOGUE_WORDS} words.</p>
        </div>
        <div class="paper-end" aria-hidden="true"><span></span><b>❄</b><span></span></div>
        <p class="prologue-foot">End of prologue — Chapter One begins on launch day.<br><a class="text-link" href="#event">Now pitch an idea for Hearthline #2 →</a></p>
      </article>
    </div>
  </section>

  <!-- 3 · CHARACTERS -->
  <section class="characters scene-cream" id="characters" aria-labelledby="characters-heading">
    <div class="wash-bg" aria-hidden="true"></div>
    <div class="wrap">
      <header class="sec-head center">
        <p class="eyebrow amber">The People of Hearthline</p>
        <h2 id="characters-heading">Meet the People of <span class="script dark-script">Hearthline</span></h2>
        <p class="lede">Five faces from the town that raised Mira — spoiler-free, one line each.</p>
      </header>
      <div class="cast-grid">{cast_html}
      </div>
    </div>
  </section>

  <!-- 4 · LOOKBOOK / PHOTOCARDS -->
  <section class="lookbook dark" id="lookbook" aria-labelledby="lookbook-heading">
    <div class="wrap">
      <header class="sec-head center light">
        <p class="eyebrow gold">Fashion Photocards · Collection 01</p>
        <h2 id="lookbook-heading">The <span class="script">Lookbook</span></h2>
        <p class="lede">Six collectible photocards — Mira and Grady in Winter, Seoul and Summer. No faces, only backs and silhouettes: keep imagining them.</p>
      </header>

      <div class="filters" id="lookbook-filters" role="group" aria-label="Filter photocards">{filter_html}</div>

      <div class="lookbook-grid" id="lookbook-grid">{photo_html}
      </div>
      <p class="lookbook-note">Tap any card to enlarge. <span aria-hidden="true">·</span> Filters: All · Mira · Grady · Winter · Seoul · Summer</p>
    </div>
  </section>

  <!-- 5 · POSTCARDS / KEEPSAKE PDF PREVIEW -->
  <section class="postcards" id="postcards" aria-labelledby="postcards-heading">
    <div class="wrap">
      <header class="sec-head center">
        <p class="eyebrow amber">Free Printable · Keepsake PDF</p>
        <h2 id="postcards-heading">Postcards &amp; <span class="script dark-script">Bookmarks</span></h2>
        <p class="lede">Three real pages from the free keepsake PDF — two winter bookmarks and both Bom Bakery recipe cards.</p>
      </header>

      <div class="postcard-grid">{preview_html}
      </div>

      <div class="pack-cta">
        <div class="pack-copy">
          <p class="pack-title">Hearthline Winter Bookmark &amp; Recipe Cards</p>
          <p class="pack-meta">3 pages <span aria-hidden="true">·</span> US Letter &amp; A4 <span aria-hidden="true">·</span> print at 100% <span aria-hidden="true">·</span> no sign-up <span aria-hidden="true">·</span> no QR codes</p>
        </div>
        <a class="btn btn-primary" href="{PDF_PATH}" download>Download the free PDF</a>
      </div>
    </div>
  </section>

  <!-- 6 · RADIO / 88.7 THE HEARTH -->
  <section class="radio dark" id="radio" aria-labelledby="radio-heading">
    <div class="wrap">
      <header class="sec-head center light">
        <p class="eyebrow gold">88.7 FM · The Hearth</p>
        <h2 id="radio-heading">The <span class="script">Long Night</span></h2>
        <p class="lede">Tuesdays and Fridays, ten p.m. to midnight, from the old Grange school annex. Weather, lost dogs, one last song — and then the night line.</p>
      </header>

      <div class="radio-grid">
        <div class="radio-card">
          <div class="radio-top">
            <span class="radio-band">FM</span>
            <span class="radio-freq">88.7</span>
            <span class="on-air"><i class="pulse-dot" aria-hidden="true"></i>ON AIR</span>
          </div>
          <p class="radio-station">KHTH · The Hearth · Hearthline, Washington</p>
          <p class="radio-show">The Long Night · Tuesday &amp; Friday · 10 p.m. – midnight</p>
          <div class="radio-weather">
            <p class="weather-label">Tonight in Hearthline</p>
            <ul>
              <li>Snow, heavy after midnight</li>
              <li>−4 °C · wind off the ridge</li>
              <li>Quarry Road may close</li>
              <li>Lantern Hill tower light: blinking</li>
            </ul>
          </div>
          <p class="radio-lost">Lost &amp; found: one black dog, red collar, no manners. Call it in.</p>
        </div>

        <div class="question-card">
          <p class="question-label">The night line asks one question</p>
          <blockquote>“Tell me what you'd carry out of a fire.”</blockquote>
          <p class="question-sub">One thing. Good night.</p>
          <p class="question-meta">Call the studio, leave forty seconds, don't leave your name.<br><span>— The Long Night, KHTH 88.7 The Hearth</span></p>
        </div>
      </div>

      <div class="cassette" role="group" aria-label="Moodboard cassette: side A and side B">
        <div class="cassette-head">
          <span class="cassette-chip">CASSETTE · SIDE A / SIDE B</span>
          <span class="cassette-hint">An imagined cassette from the novel's world — fictional tracks; no real recordings.</span>
        </div>
        <div class="cassette-cols">
          <div class="side">
            <h3><span>Side A</span> The Long Night</h3>
            <ol class="tracklist">{track_list("A", SIDE_A)}</ol>
          </div>
          <div class="side">
            <h3><span>Side B</span> After the Last Song</h3>
            <ol class="tracklist">{track_list("B", SIDE_B)}</ol>
          </div>
        </div>
      </div>

      <aside class="epilogue-teaser" aria-labelledby="epilogue-heading">
        <div class="epilogue-copy">
          <p class="eyebrow gold">Bonus Epilogue · One Year Later</p>
          <h3 id="epilogue-heading">A second Longest Night — coming with the book launch</h3>
          <p>One year on, the lanterns go up on Main Street again. The bonus epilogue ships with the launch-day edition on <strong>December 27, 2026</strong>.</p>
        </div>
        <div class="epilogue-date" aria-hidden="true"><span>DEC</span><b>27</b><span>2026</span></div>
      </aside>
    </div>
  </section>

  <!-- 7 · EVENT / READER INVITATION -->
  <section class="event" id="event" aria-labelledby="event-heading">
    <div class="wrap">
      <header class="sec-head center">
        <p class="eyebrow amber">Reader Invitation · Free to Enter</p>
        <h2 id="event-heading">Pitch an Idea for <span class="script dark-script">Hearthline #2</span></h2>
        <p class="lede">Hearthline #2 is next winter's book, and most of it is still blank snow. One detail in it could come from you.</p>
      </header>

      <div class="ticket" role="group" aria-label="Reader invitation ticket">
        <div class="ticket-main">
          <p class="ticket-kicker">Hearthline Reader Invitation</p>
          <p class="ticket-title">Pitch <em>Hearthline #2</em></p>
          <p class="ticket-sub">A café menu item, a prop, a name, a trope — one detail from you in next winter's book.</p>
          <ul class="ticket-meta">
            <li><span>Admit</span><b>One Reader</b></li>
            <li><span>Entry</span><b>Free</b></li>
            <li><span>Doors</span><b>Dec 27, 2026</b></li>
            <li><span>Series</span><b>Hearthline #2</b></li>
          </ul>
        </div>
        <div class="ticket-stub" aria-hidden="true">
          <span class="stub-top">Admit One</span>
          <span class="stub-big">H2</span>
          <span class="stub-no">No. 0001</span>
          <span class="stub-foot">88.7 The Hearth</span>
        </div>
      </div>

      <ol class="steps" aria-label="How the invitation works">
        <li class="step">
          <span class="step-no" aria-hidden="true">1</span>
          <h3>Choose the idea</h3>
          <p>Café menu item, prop, character name or trope idea.</p>
        </li>
        <li class="step">
          <span class="step-no" aria-hidden="true">2</span>
          <h3>Write a one-line pitch</h3>
          <p>Give it a name and one or two sentences — 280 characters at most.</p>
        </li>
        <li class="step">
          <span class="step-no" aria-hidden="true">3</span>
          <h3>Submit on launch day</h3>
          <p>Copy your pitch card and email it in from December 27, 2026.</p>
        </li>
      </ol>

      <div class="rewards" aria-label="Three rewards">
        <article class="reward">
          <span class="reward-no" aria-hidden="true">01</span>
          <h3>Your name in <em>Hearthline #2</em> Acknowledgments</h3>
          <p>If your pitch makes it into the book, your name — or your initials — is printed in the Acknowledgments.</p>
        </article>
        <article class="reward">
          <span class="reward-no" aria-hidden="true">02</span>
          <h3>Free ARC of <em>Hearthline #2</em></h3>
          <p>Winners receive an advance reader copy before anyone else reads it.</p>
        </article>
        <article class="reward">
          <span class="reward-no" aria-hidden="true">03</span>
          <h3>Printable winter bookmark &amp; recipe PDF</h3>
          <p>Free for every reader right now — no entry needed.</p>
          <a class="text-link" href="{PDF_PATH}" download>Get the keepsake PDF →</a>
        </article>
      </div>

      <div class="categories">
        <h3 class="mini-heading">Four ways to pitch</h3>
        <div class="cat-grid">
          <div class="cat"><span class="cat-icon" aria-hidden="true">☕</span><h4>Café menu item</h4><p>What's chalked on the board at the new café on Main Street?</p></div>
          <div class="cat"><span class="cat-icon" aria-hidden="true">🔑</span><h4>Prop</h4><p>Something small that carries a whole memory with it.</p></div>
          <div class="cat"><span class="cat-icon" aria-hidden="true">✒️</span><h4>Character name</h4><p>A first name, a last name, and what the town calls them.</p></div>
          <div class="cat"><span class="cat-icon" aria-hidden="true">❄️</span><h4>Trope idea</h4><p>Winter, small town, second chance — make it clever.</p></div>
        </div>
      </div>

      <div class="examples">
        <h3 class="mini-heading">What a good pitch looks like <span>— examples from the editorial desk, not entries</span></h3>
        <div class="example-grid">
          <div class="example-card"><span>Café menu item</span><h4>The 7-to-7</h4><p>A cardamom cortado for the night nurse getting off shift at sunrise.</p></div>
          <div class="example-card"><span>Prop</span><h4>The lookout radio</h4><p>A hand-cranked weather radio with a cracked dial, kept on the fire lookout desk.</p></div>
          <div class="example-card"><span>Character name</span><h4>Mara Whitlock</h4><p>The night nurse who takes the winter contract up on Lantern Hill.</p></div>
        </div>
      </div>

      <div class="pitch-builder" id="pitch-builder">
        <div class="pitch-form-wrap">
          <h3 class="mini-heading">Build your pitch card</h3>
          <p class="pitch-intro">Fill this in and we'll turn it into a clean pitch card you can save in your browser and copy. <strong>Nothing leaves this page</strong> — see “How to send it” below.</p>
          <form id="pitch-form" class="pitch-form" novalidate>
            <div class="field">
              <label for="pitch-category">Idea category</label>
              <select id="pitch-category" name="category">
                <option value="Café menu item">Café menu item</option>
                <option value="Prop">Prop</option>
                <option value="Character name">Character name</option>
                <option value="Trope idea">Trope idea</option>
              </select>
            </div>
            <div class="field">
              <label for="pitch-name">Give your idea a name</label>
              <input id="pitch-name" name="name" type="text" maxlength="60" autocomplete="off" placeholder="e.g. Cardamom Snow Latte">
            </div>
            <div class="field">
              <label for="pitch-text">Your pitch <span class="hint">(one or two sentences)</span></label>
              <textarea id="pitch-text" name="pitch" rows="4" maxlength="280" placeholder="What is it, and why would it belong in Hearthline #2?"></textarea>
              <div class="counter" aria-hidden="true"><span id="pitch-count">0</span> / 280</div>
            </div>
            <div class="field">
              <label for="pitch-credit">Credit name <span class="hint">(optional — a first name or initials is fine)</span></label>
              <input id="pitch-credit" name="credit" type="text" maxlength="40" autocomplete="off" placeholder="e.g. J. from Tacoma">
            </div>
            <div class="pitch-actions">
              <button type="submit" class="btn btn-primary">Save my pitch card</button>
              <button type="button" class="btn btn-ghost" id="pitch-copy">Copy my pitch</button>
            </div>
            <p class="pitch-status" id="pitch-status" role="status" aria-live="polite"></p>
          </form>
        </div>

        <div class="pitch-preview-wrap">
          <h3 class="mini-heading">Your pitch card</h3>
          <article class="pitch-card is-empty" id="pitch-card" aria-live="polite">
            <div class="pitch-card-empty">Your saved pitch card will appear here.<br><span>Draft only — nothing is sent from this page.</span></div>
            <div class="pitch-card-body" hidden>
              <div class="pitch-card-stamp" aria-hidden="true">DRAFT · NOT SUBMITTED</div>
              <p class="pitch-card-cat" id="card-cat">Café menu item</p>
              <h4 class="pitch-card-name" id="card-name"></h4>
              <p class="pitch-card-text" id="card-text"></p>
              <p class="pitch-card-credit" id="card-credit"></p>
              <p class="pitch-card-foot">Saved in this browser only · <span id="card-when"></span></p>
            </div>
          </article>
          <button type="button" class="btn btn-ghost small" id="pitch-clear" hidden>Clear saved draft</button>
        </div>
      </div>

      <aside class="howto" aria-labelledby="howto-heading">
        <p class="howto-flag">Honest note</p>
        <h3 id="howto-heading">How to send it — opening with the book launch</h3>
        <p>This is a static preview page: there is no form server behind it, and <strong>nothing you type here is sent anywhere</strong>. Pitch submissions open on launch day, <strong>December 27, 2026</strong>, when the Hearthline Reader Club submission address is posted in this box.</p>
        <ol class="howto-steps">
          <li>Build your pitch above and press <em>Copy my pitch</em>. Your draft is kept in this browser so you can come back to it.</li>
          <li>On launch day, email it to the address posted here with the subject line below.</li>
          <li>One idea, one or two sentences, 280 characters at most. One pitch per reader is plenty.</li>
        </ol>
        <div class="subject-line">
          <span class="subject-label">Subject line</span>
          <code id="subject-text">Hearthline #2 pitch — Café menu item</code>
          <button type="button" class="btn btn-ghost small" id="subject-copy">Copy subject</button>
        </div>
        <p class="howto-terms">Free to enter · No purchase necessary · Open worldwide · One pitch per reader · Closing date will be posted with the inbox address · Winners will be contacted at the email they wrote from.</p>
      </aside>
    </div>
  </section>

</main>

<footer class="site-footer">
  <div class="wrap footer-inner">
    <div class="footer-brand">
      <span class="brand-mark" aria-hidden="true">B</span>
      <div>
        <p class="footer-title">A Bakery Called Spring</p>
        <p class="footer-sub">A Hearthline Novel · Book One · by Vivienne Seo</p>
      </div>
    </div>
    <nav class="footer-nav" aria-label="Footer">
      <a href="#book">The Book</a>
      <a href="#editions">Editions</a>
      <a href="#prologue">Prologue</a>
      <a href="#characters">Characters</a>
      <a href="#lookbook">Lookbook</a>
      <a href="#postcards">Postcards</a>
      <a href="#radio">Radio</a>
      <a href="#event">Event</a>
    </nav>
    <p class="footer-bridge">Enjoyed the Korean warmth &amp; late-night soundtrack mood? <a href="{BRIDGE_URL}" rel="noopener">Explore K-POP INC. DAILY →</a></p>
    <p class="footer-legal">© 2026 Vivienne Seo · Hearthline · All rights reserved. Available now: Kindle eBook ($4.99) · Special Illustrated Edition paperback ($16.99) · Japanese edition 春という名のベーカリー (¥580).</p>
  </div>
</footer>

<!-- Shared lightbox for photocards & PDF previews -->
<div class="lightbox" id="lightbox" hidden>
  <div class="lightbox-backdrop" data-lb-close></div>
  <div class="lightbox-dialog" role="dialog" aria-modal="true" aria-labelledby="lightbox-title">
    <button type="button" class="lightbox-close" id="lightbox-close" aria-label="Close viewer">×</button>
    <button type="button" class="lightbox-nav lightbox-prev" id="lightbox-prev" aria-label="Previous image">‹</button>
    <figure class="lightbox-figure">
      <img id="lightbox-img" src="assets/photocards/mira-01-winter-editorial.webp" alt="">
      <figcaption>
        <span class="lightbox-count" id="lightbox-count"></span>
        <strong id="lightbox-title"></strong>
        <span id="lightbox-sub"></span>
      </figcaption>
    </figure>
    <button type="button" class="lightbox-nav lightbox-next" id="lightbox-next" aria-label="Next image">›</button>
  </div>
</div>

<script src="assets/site.js" defer></script>
{ANALYTICS}
</body>
</html>
"""
    (ROOT / "index.html").write_text(html_doc, encoding="utf-8")

    # ---------------- 404 ----------------
    not_found = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found — A Bakery Called Spring</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0a1c22">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="not-found-page">
<main class="not-found">
  <div class="not-found-bg" aria-hidden="true"></div>
  <div class="not-found-card">
    <p class="eyebrow gold">88.7 The Hearth · Lost &amp; found</p>
    <h1>This page is snowed in.</h1>
    <p>We looked down every aisle of the hardware store and couldn't find that page. The night line is still open, though — head back to the book.</p>
    <a class="btn btn-primary" href="/">Back to A Bakery Called Spring</a>
  </div>
</main>
{ANALYTICS}
</body>
</html>
"""
    (ROOT / "404.html").write_text(not_found, encoding="utf-8")

    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{SITE_URL}</loc><lastmod>2026-12-27</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>\n"
        f"</urlset>\n",
        encoding="utf-8",
    )
    print(f"built index.html ({len(html_doc):,} chars) · prologue {PROLOGUE_WORDS} words · 404 · robots · sitemap")


if __name__ == "__main__":
    build_index()
