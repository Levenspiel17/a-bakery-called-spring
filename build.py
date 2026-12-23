#!/usr/bin/env python3
"""Build the static site for 《A Bakery Called Spring》 (Hearthline #1) by Vivienne Seo.

Reads:
  content/prologue.md  — the original free prologue
Generates:
  index.html · 404.html · robots.txt · sitemap.xml
CSS and JS live in assets/style.css and assets/site.js (hand written).
"""
from pathlib import Path
import html
import re

ROOT = Path(__file__).resolve().parent
SITE_URL = "https://a-bakery-called-spring.vercel.app/"
BRIDGE_URL = "https://kpop-inc-daily.vercel.app/?utm_source=hearthline_site&utm_medium=footer&utm_campaign=bakery_called_spring"
PDF_PATH = "downloads/hearthline-winter-bookmark-and-recipe-cards.pdf"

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


# ---------------------------------------------------------------- recipes ----
RECIPES = [
    {
        "id": "snow-buns",
        "tag": "Recipe card 01 · Bom Bakery",
        "title": "Grandmother's Snow Buns",
        "korean": "Snow buns — the winter bread of Main Street",
        "sub": "Soft steamed buns filled with sweet red bean and dusted, still warm, with toasted rice flour — snow on a bun.",
        "meta": ["Makes 12", "2 hr 30 min", "Steamed"],
        "groups": [
            ("Dough", [
                "3 cups (375 g) all-purpose flour",
                "2¼ tsp (7 g) instant yeast",
                "2 tbsp sugar",
                "1 tsp fine salt",
                "1 cup (240 ml) warm whole milk",
                "2 tbsp unsalted butter, softened",
                "1 egg, lightly beaten",
            ]),
            ("Filling & snow", [
                "1 cup (220 g) sweet red bean paste",
                "2 tbsp toasted rice flour, for dusting (or fine rice flour)",
            ]),
        ],
        "steps": [
            "Warm the milk to just above body temperature (about 110 °F / 43 °C). Stir in the yeast and sugar and let it stand 8 minutes, until foamy.",
            "Whisk the flour and salt in a wide bowl. Pour in the milk, add the egg and butter, and mix until a shaggy dough forms.",
            "Knead on a floured bench 8–10 minutes, until smooth and elastic. Cover and rest in a warm place 60–75 minutes, until doubled.",
            "Punch down. Divide into 12 pieces and flatten each into a 3-inch round. Set 1 tbsp of red bean paste in the centre and pinch the seam tightly closed.",
            "Set seam-side down on squares of parchment, cover loosely, and proof 30 minutes.",
            "Arrange the buns in a steamer over gently boiling water. Steam 15 minutes — don't lift the lid early.",
            "Rest on a rack for 2 minutes, then dust generously with toasted rice flour while warm. Serve hot, with barley tea if you have it.",
        ],
        "note": "“Don't be greedy at the seam,” Halmoni wrote on the back of the card. “A snow bun should sit heavy in the hand, not burst in the steam.”",
        "bakers": "No steamer? Bake at 350 °F / 180 °C for 18–20 minutes. They will be snow bread, not snow buns — still worth it.",
    },
    {
        "id": "yuja-cream-brioche",
        "tag": "Recipe card 02 · Bom Bakery",
        "title": "Warm Yuja Cream Brioche",
        "korean": "A sunny bun for the morning after the longest night",
        "sub": "Pillowy brioche split and filled with whipped yuja cream — sharp, bright, and best eaten standing at the window.",
        "meta": ["Makes 8", "3 hr 30 min incl. rises", "Baked at 350 °F / 180 °C"],
        "groups": [
            ("Brioche", [
                "2½ cups (315 g) bread flour",
                "2¼ tsp (7 g) instant yeast",
                "3 tbsp sugar",
                "½ tsp fine salt",
                "3 eggs",
                "¼ cup (60 ml) warm whole milk",
                "½ cup (113 g) cold unsalted butter, cubed",
            ]),
            ("Yuja cream", [
                "4 oz (113 g) cream cheese, softened",
                "1/3 cup (40 g) powdered sugar",
                "3 tbsp yuja (citron) marmalade, plus extra for finishing",
                "½ tsp vanilla extract",
                "½ cup (120 ml) cold heavy cream",
            ]),
        ],
        "steps": [
            "Mix the flour, yeast, sugar and salt in a stand mixer with a dough hook. Add the eggs and milk and knead 5 minutes.",
            "Add the cold butter one cube at a time, kneading 10–12 minutes more, until the dough pulls clean from the bowl.",
            "Cover and rise 90 minutes, until doubled. Chill 30 minutes for easier shaping.",
            "Divide into 8 smooth rolls and set them in a buttered pan. Prove 45 minutes.",
            "Bake at 350 °F / 180 °C for 22–25 minutes, until deep gold. Cool completely.",
            "For the cream: beat the cream cheese, powdered sugar, yuja marmalade and vanilla until smooth. Add the cold cream and whip to soft peaks.",
            "Split each bun across the top, spoon or pipe in the cream, and finish with a little marmalade loosened with warm water. Serve slightly warm.",
        ],
        "note": "“Yuja peel is bitter,” Halmoni said. “So should the cream taste like a window opened in the middle of winter.”",
        "bakers": "The buns freeze well, unfilled, for up to a month. Thaw, warm 4 minutes in a low oven, and fill just before serving.",
    },
]


# ------------------------------------------------------------------- cast ----
ICONS = {
    "whisk": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M24 4v11"/><path d="M18.5 15c0 11 2.2 19 5.5 19s5.5-8 5.5-19"/><path d="M21 15c0 9 1.2 16 3 19"/><path d="M27 15c0 9-1.2 16-3 19"/><path d="M17 15h14"/></svg>',
    "key": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="15" cy="24" r="7.5"/><path d="M22.5 24H43"/><path d="M36 24v8"/><path d="M42 24v5"/></svg>',
    "jar": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 19h20v18a5 5 0 0 1-5 5H19a5 5 0 0 1-5-5z"/><rect x="12" y="13" width="24" height="6" rx="2"/><circle cx="21" cy="28" r="2"/><circle cx="28" cy="34" r="1.5"/><circle cx="26" cy="25" r="1"/></svg>',
    "cassette": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="13" width="38" height="24" rx="3"/><circle cx="16" cy="25" r="4.5"/><circle cx="32" cy="25" r="4.5"/><path d="M14 37l3 5h14l3-5"/><path d="M20 25h8"/></svg>',
    "mic": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="17" y="5" width="14" height="23" rx="7"/><path d="M11 23c0 8 6 13 13 13s13-5 13-13"/><path d="M24 36v7"/><path d="M17 43h14"/><path d="M21 12h6"/><path d="M21 17h6"/></svg>',
}

CAST = [
    {
        "id": "mira",
        "monogram": "MC",
        "name": "Mira Cho",
        "role": "29 · Pastry chef · Born in Hearthline, made in Seattle",
        "tag": "The one who left",
        "line": "Grumpy on the outside, exact on the inside — she shows love by feeding people, and “I'm fine” is one of her five most-used sentences.",
        "likes": "Red bean, yuja peel, and a kitchen at five in the morning",
        "habit": "Makes a list before she has finished waking up",
        "episode": "At nineteen she left Hearthline with a culinary scholarship, a duffel bag, and a notebook her halmoni had filled in two languages. In Seattle she built the seasonal pastry program at Alder &amp; Vine — and when the group was sold and her menu was cut to one line on a cost sheet, she did not argue. She went home, preheated the oven, and baked until two in the morning.",
        "icon": "whisk",
    },
    {
        "id": "grady",
        "monogram": "GH",
        "name": "Grady Hale",
        "role": "31 · Hardware store owner · Host of The Long Night, 88.7 The Hearth",
        "tag": "The one who stayed",
        "line": "Sunshine with a toolbox — he makes a favor sound like a natural law and jokes his way out of the hard questions.",
        "likes": "A repair that outlasts the week; knowing everyone's coffee order",
        "habit": "Says “That'll hold till spring” — and means it till spring",
        "episode": "He was accepted to an audio engineering school at nineteen and gave it up when his father had a first heart attack; the letter is still in a drawer at Hale Hardware. By day he copies keys and coaxes old lamps back to life, and on Tuesday and Friday nights he drives up to the studio at the old Grange school annex. He can tell what's wrong with an engine by listening to it for five seconds.",
        "icon": "key",
    },
    {
        "id": "halmoni",
        "monogram": "YH",
        "name": "Young-hee Cho — “Halmoni”",
        "role": "Founder of Bom Bakery · 14 Main Street, since 1987",
        "tag": "The one who started it",
        "line": "Square-handed, unsentimental, and the reason an entire town knows how to say the word for spring.",
        "likes": "A starter jar older than her granddaughter; feeding the whole street on the darkest day of the year",
        "habit": "Leaves notes on the counter in a mix of Hangul and English — and keeps every order on a pink pencil slip",
        "episode": "She came to Hearthline from Busan in 1982 with two suitcases and a recipe notebook tied shut with string. Five years later she opened a bakery at 14 Main Street and named it Bom — spring — and the town learned to say the word slowly, in her honour. She never trusted a phone to hold a promise; every order went onto a pencil slip, and she claimed she had never lost one.",
        "icon": "jar",
    },
    {
        "id": "josie",
        "monogram": "JH",
        "name": "Josie Hale",
        "role": "8 · Second grader · Grady's daughter and the town's youngest broadcaster",
        "tag": "The one who tells the truth",
        "line": "Eight years old and more accurate than most adults — she says the thing everyone else is circling, in one clean sentence.",
        "likes": "Snow buns; her toy tape recorder, which has its own show",
        "habit": "Records “broadcasts” on the kitchen counter after bath time — theme song, weather, one question for her stuffed animals",
        "episode": "She calls her father's radio voice “the voice with the snow on it,” which is, as far as anyone can tell, a compliment. On Sundays she takes the phone into her room to talk to her mother in Denver, and she always dials it herself. She has never once been fooled by a joke told to keep her calm.",
        "icon": "cassette",
    },
    {
        "id": "wend",
        "monogram": "WP",
        "name": "Wendell “Wend” Pike",
        "role": "71 · Station operator and engineer · KHTH 88.7 The Hearth since 1980",
        "tag": "The one who keeps the line open",
        "line": "The voice that answers “The line is open” — and refuses, to this day, to replace the old tape answering machine.",
        "likes": "Vacuum tubes, a good silence before a record ends, cue cards in pencil",
        "habit": "Answers the studio phone with the same two words, whatever the hour",
        "episode": "Wend built the station's first studio out of a supply closet and a microphone he had already repaired twice before breakfast. He still drives up Lantern Hill in bad weather to check the transmitter light, and he still writes the weather log by hand. He has kept every cue card since 1980 in a filing cabinet that no longer closes.",
        "icon": "mic",
    },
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


# ------------------------------------------------------------------ HTML ----
def recipe_html(r):
    groups = []
    for gname, items in r["groups"]:
        lis = "".join(f"<li>{html.escape(i)}</li>" for i in items)
        groups.append(f'<div class="ing-group"><h4>{html.escape(gname)}</h4><ul class="ing-list">{lis}</ul></div>')
    steps = "".join(f"<li>{html.escape(s)}</li>" for s in r["steps"])
    meta = "".join(f'<span class="recipe-meta-item">{html.escape(m)}</span>' for m in r["meta"])
    return f"""
          <article class="recipe" id="recipe-{r['id']}">
            <header class="recipe-head">
              <p class="recipe-tag">{html.escape(r['tag'])}</p>
              <h3 class="recipe-title">{html.escape(r['title'])}</h3>
              <p class="recipe-korean">{html.escape(r['korean'])}</p>
              <p class="recipe-sub">{html.escape(r['sub'])}</p>
              <p class="recipe-meta">{meta}</p>
            </header>
            <div class="recipe-body">
              <div class="recipe-ing">{''.join(groups)}</div>
              <div class="recipe-steps-wrap"><h4>Method</h4><ol class="recipe-steps">{steps}</ol></div>
            </div>
            <blockquote class="recipe-note">{r['note']}</blockquote>
            <p class="recipe-bakers"><strong>Baker's note:</strong> {html.escape(r['bakers'])}</p>
          </article>"""


def person_html(p):
    return f"""
          <article class="person" id="person-{p['id']}">
            <div class="person-top">
              <div class="person-stamp" aria-hidden="true"><span class="monogram">{p['monogram']}</span></div>
              <div class="person-icon" aria-hidden="true">{ICONS[p['icon']]}</div>
            </div>
            <p class="person-tag">{html.escape(p['tag'])}</p>
            <h3 class="person-name">{p['name']}</h3>
            <p class="person-role">{html.escape(p['role'])}</p>
            <p class="person-line">{html.escape(p['line'])}</p>
            <dl class="person-facts">
              <div><dt>Likes</dt><dd>{html.escape(p['likes'])}</dd></div>
              <div><dt>Habit</dt><dd>{html.escape(p['habit'])}</dd></div>
            </dl>
            <div class="person-episode">
              <p class="episode-label">Before the story</p>
              <p>{p['episode']}</p>
            </div>
          </article>"""


def build_index():
    prologue_html = []
    for i, p in enumerate(PROLOGUE_PARAS):
        cls = ' class="first-para"' if i == 0 else ""
        prologue_html.append(f"<p{cls}>{inline_md(p)}</p>")
    prologue_body = "\n        ".join(prologue_html)
    read_min = max(1, round(PROLOGUE_WORDS / 230))

    recipes_html = "".join(recipe_html(r) for r in RECIPES)
    cast_html = "".join(person_html(p) for p in CAST)

    html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>A Bakery Called Spring — A Hearthline Novel by Vivienne Seo</title>
<meta name="description" content="A Bakery Called Spring: a closed-door small-town winter second chance romance by Vivienne Seo (Hearthline #1). Read the free prologue, bake Halmoni's snow buns, meet the people of Hearthline, and pitch an idea for Hearthline #2. Coming soon on Amazon Kindle & Paperback.">
<meta name="author" content="Vivienne Seo">
<meta name="theme-color" content="#0a2029">
<link rel="canonical" href="{SITE_URL}">
<meta property="og:type" content="book">
<meta property="og:site_name" content="Hearthline">
<meta property="og:title" content="A Bakery Called Spring — A Hearthline Novel by Vivienne Seo">
<meta property="og:description" content="She came home to sell her grandmother's bakery before the New Year. He's the small-town radio host who's been waiting for the second snow — and he's already in love with her voice.">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:image" content="{SITE_URL}assets/cover.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="A Bakery Called Spring — A Hearthline Novel by Vivienne Seo">
<meta name="twitter:description" content="A small-town winter second chance romance. Read the free prologue and meet the people of Hearthline.">
<meta name="twitter:image" content="{SITE_URL}assets/cover.jpg">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/playfair-display-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/cormorant-garamond-500.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip-link" href="#book">Skip to content</a>

<header class="site-header" id="top">
  <div class="header-inner">
    <a class="brand" href="#book" aria-label="A Bakery Called Spring — back to top">
      <span class="brand-mark" aria-hidden="true">B</span>
      <span class="brand-text">A Bakery Called Spring</span>
    </a>
    <nav class="site-nav" aria-label="Sections of this page">
      <a href="#book">The Book</a>
      <a href="#prologue">Prologue</a>
      <a href="#people">The People</a>
      <a href="#keepsakes">Keepsakes</a>
      <a href="#hearth">88.7 The Hearth</a>
      <a href="#contest">Pitch #2</a>
    </nav>
  </div>
</header>

<main>

  <!-- 1 · HERO -->
  <section class="hero" id="book" aria-labelledby="hero-title">
    <canvas id="snow" class="snow" aria-hidden="true"></canvas>
    <div class="hero-glow" aria-hidden="true"></div>
    <div class="hero-inner">
      <figure class="hero-cover">
        <div class="cover-frame">
          <img src="assets/cover.jpg" width="900" height="1440" alt="Cover of A Bakery Called Spring by Vivienne Seo: a snowy Main Street at blue hour, warm bakery windows, a figure carrying a lantern toward the red light of a hilltop radio tower." fetchpriority="high">
        </div>
        <figcaption>A Hearthline Novel · Book One · Cover</figcaption>
      </figure>
      <div class="hero-copy">
        <p class="eyebrow">A Hearthline Novel · Book One</p>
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
          <a class="btn btn-primary" href="#prologue">Read the Prologue</a>
          <a class="btn btn-secondary" href="#contest">Pitch Hearthline #2 Idea</a>
        </div>
        <p class="launch-pill"><span class="pulse-dot" aria-hidden="true"></span><span>Coming Soon on Amazon Kindle &amp; Paperback</span><span class="pill-sep" aria-hidden="true">·</span><span>Launch day, December 27, 2026</span></p>
      </div>
    </div>
    <div class="hero-foot" aria-hidden="true">
      <span>88.7 FM · The Long Night</span><span>Tuesday &amp; Friday</span><span>10 p.m. – midnight</span>
    </div>
  </section>

  <!-- 2 · FREE PROLOGUE -->
  <section class="section prologue" id="prologue" aria-labelledby="prologue-heading">
    <div class="wrap">
      <header class="section-head">
        <p class="eyebrow dark">Free Prologue · Read it right here</p>
        <h2 id="prologue-heading">Prologue — Before the Second Snow</h2>
        <p class="section-sub">Five winters before Mira comes home, the town's night radio host takes a call he can't forget. No sign-up, no email — the full prologue is below.</p>
      </header>
      <article class="prologue-card" aria-label="Prologue of A Bakery Called Spring">
        <div class="paper-head">
          <span class="paper-series">Hearthline #1 · Prologue</span>
          <span class="paper-meta">5 winters before · {PROLOGUE_WORDS:,} words · {read_min} min</span>
        </div>
        <h3 class="prologue-title">{html.escape(PROLOGUE_TITLE)}</h3>
        <p class="dateline">{html.escape(PROLOGUE_DATELINE)}</p>
        <div class="prose">
        {prologue_body}
        </div>
        <div class="paper-end" aria-hidden="true"><span></span><b>❄</b><span></span></div>
        <p class="prologue-foot">End of prologue — Chapter One begins on launch day.<br><a class="text-link" href="#contest">Now pitch an idea for Hearthline #2 →</a></p>
      </article>
    </div>
  </section>

  <!-- 2b · MEET THE PEOPLE OF HEARTHLINE -->
  <section class="section people" id="people" aria-labelledby="people-heading">
    <div class="wrap">
      <header class="section-head">
        <p class="eyebrow dark">The People of Hearthline</p>
        <h2 id="people-heading">Meet the People of Hearthline</h2>
        <p class="section-sub">Five faces from the town that raised Mira — spoiler-free. No plot turns, no endings: just the people, and a small story from before their story starts.</p>
      </header>
      <div class="people-grid">{cast_html}
      </div>
      <p class="people-note">Spoiler-free introductions drawn from <em>A Bakery Called Spring</em>. The rest of them you'll have to meet in the book.</p>
    </div>
  </section>

  <!-- 3 · BOM BAKERY KEEPSAKES -->
  <section class="section keepsakes" id="keepsakes" aria-labelledby="keepsakes-heading">
    <div class="wrap">
      <header class="section-head">
        <p class="eyebrow dark">Bom Bakery Keepsakes</p>
        <h2 id="keepsakes-heading">Two recipes from Halmoni's index card box</h2>
        <p class="section-sub">Snow buns for the shortest day of the year, and a yuja cream brioche for the morning after. Both are free to make — and the whole pack prints as a keepsake PDF you can cut out and keep.</p>
      </header>
      <div class="recipes">{recipes_html}
      </div>

      <aside class="keepsake-pack" aria-labelledby="pack-heading">
        <div class="pack-copy">
          <p class="eyebrow gold">Printable freebie · PDF</p>
          <h3 id="pack-heading">Hearthline Winter Bookmark &amp; Recipe Cards</h3>
          <p>One PDF to print at home on US Letter or A4: <strong>two winter bookmarks</strong> to cut out, plus <strong>both Bom Bakery recipe cards</strong> ready for the kitchen wall or a recipe box. Print at 100%, cut along the dotted lines.</p>
          <ul class="pack-list">
            <li>Bookmark I — <em>The Long Night</em>, 88.7 The Hearth</li>
            <li>Bookmark II — <em>The second snow falls on what you choose</em></li>
            <li>Recipe card — Grandmother's Snow Buns</li>
            <li>Recipe card — Warm Yuja Cream Brioche</li>
          </ul>
          <div class="pack-actions">
            <a class="btn btn-primary" href="{PDF_PATH}" download>Download the free PDF</a>
            <span class="pack-meta">3 pages · no sign-up · no QR codes</span>
          </div>
        </div>
        <div class="pack-art" aria-hidden="true">
          <div class="mini-bookmark bm-1"><span>88.7</span><em>The Long Night</em></div>
          <div class="mini-bookmark bm-2"><span>Bom</span><em>Spring</em></div>
        </div>
      </aside>
    </div>
  </section>

  <!-- 4 · 88.7 THE HEARTH MOODBOARD -->
  <section class="section hearth" id="hearth" aria-labelledby="hearth-heading">
    <div class="wrap">
      <header class="section-head light">
        <p class="eyebrow gold">88.7 FM · The Hearth</p>
        <h2 id="hearth-heading">The Long Night — an after-midnight moodboard</h2>
        <p class="section-sub">Tuesdays and Fridays, ten p.m. to midnight, from the old Grange school annex. Weather, lost dogs, one last song — and then the night line.</p>
      </header>

      <div class="hearth-grid">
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
        <div class="epilogue-badge" aria-hidden="true">Bonus</div>
        <div class="epilogue-copy">
          <p class="eyebrow gold">Bonus Epilogue: One Year Later</p>
          <h3 id="epilogue-heading">A second Longest Night — coming with the book launch</h3>
          <p>One year on, the lanterns go up on Main Street again. The bonus epilogue closes the story, and it ships with the launch-day edition on <strong>December 27, 2026</strong>.</p>
        </div>
        <div class="epilogue-date" aria-hidden="true"><span>DEC</span><b>27</b><span>2026</span></div>
      </aside>
    </div>
  </section>

  <!-- 5 · READER CONTEST -->
  <section class="section contest" id="contest" aria-labelledby="contest-heading">
    <div class="wrap">
      <header class="section-head">
        <p class="eyebrow dark">Reader Contest · Free to enter</p>
        <h2 id="contest-heading">Pitch an Idea for <em>Hearthline #2</em></h2>
        <p class="section-sub">Hearthline #2 is next winter's book, and most of it is still blank snow. One detail in it could come from you: a café menu item, a prop, a character's name, or a whole trope.</p>
      </header>

      <div class="rewards">
        <div class="reward">
          <span class="reward-no" aria-hidden="true">01</span>
          <h3>Name in <em>Hearthline #2</em> Acknowledgments</h3>
          <p>If your pitch makes it into the book, your name — or your initials — gets printed in the Acknowledgments.</p>
        </div>
        <div class="reward">
          <span class="reward-no" aria-hidden="true">02</span>
          <h3>Early ARC Reader Access</h3>
          <p>Winners receive an advance reader copy of <em>Hearthline #2</em> before anyone else reads it.</p>
        </div>
        <div class="reward">
          <span class="reward-no" aria-hidden="true">03</span>
          <h3>Printable Winter Bookmark PDF</h3>
          <p>Every reader can download the winter bookmark and recipe card pack right now — free, no entry needed.</p>
          <a class="text-link" href="{PDF_PATH}" download>Get the bookmark PDF →</a>
        </div>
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
      <a href="#prologue">Prologue</a>
      <a href="#people">The People</a>
      <a href="#keepsakes">Keepsakes</a>
      <a href="#hearth">88.7 The Hearth</a>
      <a href="#contest">Pitch #2</a>
    </nav>
    <p class="footer-bridge">Enjoyed the Korean warmth &amp; late-night soundtrack mood? <a href="{BRIDGE_URL}" rel="noopener">Explore K-POP INC. DAILY →</a></p>
    <p class="footer-legal">© 2026 Vivienne Seo · Hearthline · All rights reserved. Kindle &amp; paperback editions arrive December 27, 2026.</p>
  </div>
</footer>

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
<meta name="theme-color" content="#0a2029">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
</head>
<body class="not-found-page">
<main class="not-found">
  <p class="eyebrow gold">88.7 The Hearth · Lost &amp; found</p>
  <h1>This page is snowed in.</h1>
  <p>We looked down every aisle of the hardware store and couldn't find that page. The night line is still open, though — head back to the book.</p>
  <a class="btn btn-primary" href="/">Back to A Bakery Called Spring</a>
</main>
{ANALYTICS}
</body>
</html>
"""
    (ROOT / "404.html").write_text(not_found, encoding="utf-8")

    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{SITE_URL}</loc><lastmod>2026-12-24</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>\n"
        f"</urlset>\n",
        encoding="utf-8",
    )
    print(f"built index.html ({len(html_doc):,} chars) · prologue {PROLOGUE_WORDS} words · 404 · robots · sitemap")


if __name__ == "__main__":
    build_index()
