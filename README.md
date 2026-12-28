# A Bakery Called Spring — official keepsake site (v2)

Static one-page site for ***A Bakery Called Spring*** (Hearthline #1, Book One) by **Vivienne Seo** — a closed-door small-town winter second chance romance.

- **Live:** https://a-bakery-called-spring.vercel.app/
- **v3.2 (2026-12-28):** **all three editions AVAILABLE NOW** (Coming Soon badges removed everywhere). `#editions` is now a 3-column grid of edition cards, each with its own Amazon button:
  - Standard Edition — Kindle eBook `https://www.amazon.com/dp/B0HXXV5MGC` (`$4.99` · Kindle Unlimited · KDP Select)
  - Limited Special Illustrated Edition paperback `https://www.amazon.com/dp/B0HXYR3YKT` (`$16.99` · ISBN `979-8-157-19521-2` · 24 B&W manhwa illustrations · 196 pages · 5 × 8 in)
  - Japanese illustrated edition 『春という名のベーカリー』 `https://www.amazon.co.jp/dp/B0HY12TXMY` (`¥580` · Kindle Unlimited · 全24章 モノクロ漫画カット収録)
  Hero also gets a `Buy now` row with all three links, and the launch pill reads `3 Editions · Available Now`. New CSS: `.hero-editions`, `.edition-ja` (Japanese serif title), 3-col `.edition-grid` → 1-col at ≤1020px.
- **v3 (2026-12-27):** **Kindle eBook LIVE** — Amazon `https://www.amazon.com/dp/B0HXXV5MGC` (`$4.99` · Kindle Unlimited · KDP Select) — plus a **Limited Special Illustrated Edition** section: front cover + 2 sample interior pages from the 1990s Korean sunjeong manhwa ink-and-screentone paperback (24 full-chapter B&W illustrations · 196 pages · 5 × 8 in). Copy: originally written as a text-only novel — Kindle & standard paperback are pure prose; the limited Special Illustrated Edition adds the manhwa illustrations. New `#editions` section after the hero, `Editions` nav link, `assets/illustrated/*.webp`.
- **Launch:** all three editions live December 27, 2026 (Kindle · Special Illustrated Edition paperback · Japanese edition)
- **v2 redesign (2026-12-24):** "warm winter magazine" — less text, more visuals, deep teal · amber · cream matching the Option A cover.

## What is on the page

1. **Sticky header + scroll bar** — `The Book · Editions · Prologue · Characters · Lookbook · Postcards · Radio · Event` with smooth anchor scrolling, scroll-spy highlight, and a mobile hamburger menu.
2. **The Book (hero)** — Option A cover, title, hook, chips, `Buy on Amazon Kindle · $4.99`, `Read the Prologue` / `Pitch Hearthline #2 Idea`, **3 Editions · Available Now** pill (`Kindle · Illustrated Paperback · 日本語版`), the `Buy now` row with all three Amazon links (`Kindle · $4.99`, `Illustrated Paperback · $16.99`, `日本語版 · ¥580`), `compare them →` note, snow canvas.
3. **Editions (`#editions`, v3.2)** — three edition cards, all `Available Now`: Standard Edition (`$4.99` → `B0HXXV5MGC`), Limited Special Illustrated Edition paperback (`$16.99` → `B0HXYR3YKT`, ISBN 979-8-157-19521-2), Japanese illustrated edition 『春という名のベーカリー』 (`¥580` → `B0HY12TXMY` on amazon.co.jp), illustrated gallery (cover, ch09 p067, ch22 p167 — lightbox group `illustrated`), the spec line `1990s Korean sunjeong manhwa ink-and-screentone style · 24 full-chapter black & white illustrations · 196 pages · 5 × 8 in paperback`, and an About the Book synopsis with the `Hearthline · Vivienne Seo` imprint line.
4. **Prologue — Before the Second Snow** — warm book-mood background (`art-b`: frosted bakery window, cocoa, snow buns, radio) with a cream paper card. Collapsible: the opening is shown, `Read the full prologue` reveals all 610 words. The text is aligned to the final 24-chapter manuscript: longest night, call at **11:52**, tape line *"The oven. I'd carry out the oven. It's not even mine anymore. It's called Bom."*, 41 seconds, *WINTER CALLER — DEC 21* in Grady's handwriting, and it is **not** aired for five years (the first airing is `ch08` — *Voices We Kept*).
4. **Characters** — faint Main Street illustration wash + five cast cards (Mira, Grady, Halmoni, Josie, Wend), each reduced to role + one-line hook.
5. **Lookbook** — six fashion photocards (`mira-01..03`, `grady-01..03`, WebP) with filter tabs `All / Mira / Grady / Winter / Seoul / Summer` and a click-to-enlarge lightbox (prev/next, keyboard, Esc, backdrop close).
6. **Postcards & Bookmarks** — the real pages of the free keepsake PDF (`assets/previews/pdf-p1..3.webp`) shown as three photo-print cards with a lightbox and the download button (`downloads/hearthline-winter-bookmark-and-recipe-cards.pdf`).
7. **The Long Night — 88.7 The Hearth** — radio card (weather, lost dog), the night-line question, imagined cassette (Side A / Side B, fictional tracks), bonus epilogue teaser (Dec 27, 2026).
8. **Event — Pitch an Idea for Hearthline #2** — gold-bordered deep-teal invitation ticket with a numbered stub, 3 numbered steps (choose → one-line pitch → submit on launch day), 3 reward cards, four pitch categories, examples, the pitch-card builder (`localStorage` + copy, no network calls), and an honest note that the page has no form server and submissions open December 27, 2026.
9. **Footer** — one-line bridge to K-POP INC. DAILY (`utm_source=hearthline_site&utm_medium=footer&utm_campaign=bakery_called_spring`).

Vercel Web Analytics (free Hobby, cookie-free) snippet is included in `index.html` and `404.html`.

## Brand rules kept

- `Levenspiel ESP`, `Eunseok Park` and any previous-book mention: **0** (only the single `K-POP INC. DAILY` footer bridge line).
- `Vivienne Seo` only. Deep teal · amber · cream palette from the Option A cover. Free Vercel Hobby static deploy.

## Files

```
index.html            generated by build.py
404.html · robots.txt · sitemap.xml
build.py              rebuilds index.html + 404 + robots + sitemap from content/prologue.md
prepare_assets.py     converts art / photocards / PDF pages to WebP (reads ../romance-seoul-2026/hybrid-book1/)
prepare_illustrated_assets.py  crops the Special Illustrated front cover + WebP sample pages → assets/illustrated/
build_pdf.py          rebuilds downloads/hearthline-winter-bookmark-and-recipe-cards.pdf (reportlab)
content/prologue.md   prologue source (Markdown-lite: # title, *dateline*, *italic*)
assets/style.css      all styles (deep teal · amber · cream; 390px / 1280px responsive)
assets/site.js        snowfall · header/scroll-spy · prologue toggle · lookbook filter · lightbox · pitch builder
assets/cover.jpg      900×1440 web cover from the Option A cover art
assets/illustrated/   cover-special.webp (front cover) · sample-ch09-p067.webp · sample-ch22-p167.webp
assets/art/           main-street.webp (characters wash) · window-night.webp (prologue scene)
assets/photocards/    6 photocards (WebP, 1080×1350, alpha kept)
assets/previews/      pdf-p1..3.webp (rendered pages of the keepsake PDF)
assets/favicon.svg
fonts/                woff2 subsets (Playfair Display, Cormorant Garamond, Pinyon Script, Montserrat — OFL)
downloads/            the printable bookmark + recipe card PDF
verify/verify_v3.py   Playwright QA for v3 (1280×900 + 390×844, local or live)
verify/verify_v2.py   v2 QA (kept for history)
```

## Rebuild

```bash
python3 prepare_assets.py   # optional: re-encode WebP assets from the book repo
python3 prepare_illustrated_assets.py  # optional: re-encode assets/illustrated/ from special-illustrated/preview/
python3 build.py            # index.html, 404.html, robots.txt, sitemap.xml
python3 build_pdf.py        # downloads/hearthline-winter-bookmark-and-recipe-cards.pdf (unchanged in v2)

# QA (local server on 127.0.0.1:8792 → /workspace/verification/hearthline-site-v3-20261227)
LD_LIBRARY_PATH=/workspace/.local/sysroot/usr/lib/x86_64-linux-gnu python3 verify/verify_v3.py local
# QA against the deployed site
LD_LIBRARY_PATH=/workspace/.local/sysroot/usr/lib/x86_64-linux-gnu python3 verify/verify_v3.py live
```

`prepare_assets.py` reads source images from `../romance-seoul-2026/hybrid-book1/` on the author's machine; the generated WebP files are committed, so nothing else is needed to deploy.

## Deploy

Static site on Vercel (Hobby, free): repository root is the site root, no build step. Push to `main` → automatic production deploy.
