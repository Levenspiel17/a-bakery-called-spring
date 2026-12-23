#!/usr/bin/env python3
"""Build downloads/hearthline-winter-bookmark-and-recipe-cards.pdf

3 pages, US Letter (612 x 792 pt); fits A4 when printed "fit to page" or 100% with crop.
  Page 1 — two winter bookmarks to cut out
  Page 2 — recipe card: Grandmother's Snow Buns
  Page 3 — recipe card: Warm Yuja Cream Brioche
No QR codes anywhere. Text and vector art only (no raster images).
"""
from pathlib import Path
import random
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import Color, HexColor
from reportlab.lib.utils import simpleSplit

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "downloads" / "hearthline-winter-bookmark-and-recipe-cards.pdf"
FONTS = ROOT.parent / "romance-seoul-2026" / "hybrid-book1" / "covers" / "fonts"

W, H = 612, 792  # US Letter

TEAL = HexColor("#0a2029")
TEAL2 = HexColor("#12404b")
TEAL3 = HexColor("#173c48")
GOLD = HexColor("#f6c77a")
AMBER = HexColor("#e09a4e")
AMBER_DEEP = HexColor("#a45f1f")
AMBER_INK = HexColor("#b86f2e")
CREAM = HexColor("#f7eedc")
PAPER = HexColor("#fdf8ee")
INK = HexColor("#12262c")
INK_SOFT = HexColor("#33484c")
MUTED = HexColor("#6d624c")
LINE = HexColor("#d9c7a2")
PAGE_GREY = HexColor("#7c7466")

FONT_FILES = [
    ("Playfair-SemiBold", "PlayfairDisplay-SemiBold.ttf"),
    ("Playfair-Bold", "PlayfairDisplay-Bold.ttf"),
    ("Playfair-Italic", "PlayfairDisplay-MediumItalic.ttf"),
    ("Cormorant", "CormorantGaramond-Medium.ttf"),
    ("Cormorant-Semi", "CormorantGaramond-SemiBold.ttf"),
    ("Cormorant-Italic", "CormorantGaramond-MediumItalic.ttf"),
    ("Pinyon", "PinyonScript-Regular.ttf"),
    ("Montserrat", "Montserrat-Medium.ttf"),
    ("Montserrat-Semi", "Montserrat-SemiBold.ttf"),
]
for name, fn in FONT_FILES:
    pdfmetrics.registerFont(TTFont(name, str(FONTS / fn)))


def tracked(c, x, y, text, font, size, track, color, align="left"):
    widths = [pdfmetrics.stringWidth(ch, font, size) + track for ch in text]
    total = sum(widths) - track if widths else 0
    if align == "center":
        x -= total / 2.0
    elif align == "right":
        x -= total
    c.setFillColor(color)
    c.setFont(font, size)
    for ch, wd in zip(text, widths):
        c.drawString(x, y, ch)
        x += wd
    return total


def rounded_path(c, x, y, w, h, r):
    p = c.beginPath()
    p.roundRect(x, y, w, h, r)
    return p


def dashed_cut(c, x, y, w, h, pad=4, color=HexColor("#b9b0a0")):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(0.6)
    c.setDash(2.2, 2.6)
    c.rect(x - pad, y - pad, w + pad * 2, h + pad * 2, stroke=1, fill=0)
    c.restoreState()


def snow_dots(c, x, y, w, h, n, seed, color=CREAM, max_alpha=0.5):
    rnd = random.Random(seed)
    c.saveState()
    for _ in range(n):
        px = x + rnd.random() * w
        py = y + rnd.random() * h
        r = 0.5 + rnd.random() * 1.3
        c.setFillColor(color)
        c.setFillAlpha(0.12 + rnd.random() * max_alpha)
        c.circle(px, py, r, stroke=0, fill=1)
    c.restoreState()


def fit_size(text, font, size, maxw):
    wdt = pdfmetrics.stringWidth(text, font, size)
    return size if wdt <= maxw else size * maxw / wdt


def ornament_rule(c, cx, y, half, color=GOLD, alpha=0.7):
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(color)
    c.setStrokeAlpha(alpha)
    c.setFillAlpha(alpha)
    c.setLineWidth(0.6)
    c.line(cx - half, y, cx - 6, y)
    c.line(cx + 6, y, cx + half, y)
    p = c.beginPath()
    p.moveTo(cx, y + 2.4)
    p.lineTo(cx + 2.4, y)
    p.lineTo(cx, y - 2.4)
    p.lineTo(cx - 2.4, y)
    p.close()
    c.drawPath(p, stroke=0, fill=1)
    c.restoreState()


def snowflake(c, cx, cy, r, color=AMBER_INK, lw=0.9):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(lw)
    c.setLineCap(1)
    import math
    for i in range(6):
        a = math.radians(i * 60)
        x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
        c.line(cx, cy, x1, y1)
        for s in (0.55, 0.8):
            bx, by = cx + r * s * math.cos(a), cy + r * s * math.sin(a)
            for da in (-0.55, 0.55):
                c.line(bx, by, bx + r * 0.22 * math.cos(a + da), by + r * 0.22 * math.sin(a + da))
    c.restoreState()


def lantern(c, cx, cy, s=1.0):
    """Warm paper lantern line-and-glow icon, centred on (cx, cy)."""
    c.saveState()
    # glow
    c.setFillColor(AMBER)
    c.setFillAlpha(0.16)
    c.circle(cx, cy, 34 * s, stroke=0, fill=1)
    c.setFillAlpha(0.14)
    c.circle(cx, cy, 22 * s, stroke=0, fill=1)
    c.setFillAlpha(1)
    # handle
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.1)
    c.setLineCap(1)
    p = c.beginPath()
    p.moveTo(cx - 8 * s, cy + 20 * s)
    p.curveTo(cx - 8 * s, cy + 34 * s, cx + 8 * s, cy + 34 * s, cx + 8 * s, cy + 20 * s)
    c.drawPath(p, stroke=1, fill=0)
    # top cap
    c.setFillColor(GOLD)
    c.roundRect(cx - 11 * s, cy + 16 * s, 22 * s, 5 * s, 1.2 * s, stroke=0, fill=1)
    # body (warm amber)
    c.setFillColor(AMBER)
    c.roundRect(cx - 13 * s, cy - 20 * s, 26 * s, 36 * s, 6 * s, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.setFillAlpha(0.55)
    c.roundRect(cx - 8 * s, cy - 16 * s, 16 * s, 28 * s, 5 * s, stroke=0, fill=1)
    c.setFillAlpha(1)
    # flame
    c.setFillColor(HexColor("#fff6dc"))
    c.ellipse(cx - 3.2 * s, cy - 7 * s, cx + 3.2 * s, cy + 3 * s, stroke=0, fill=1)
    # base
    c.setFillColor(GOLD)
    c.roundRect(cx - 11 * s, cy - 25 * s, 22 * s, 5 * s, 1.2 * s, stroke=0, fill=1)
    # bars
    c.setStrokeColor(TEAL)
    c.setLineWidth(0.7)
    c.line(cx - 4 * s, cy + 14 * s, cx - 4 * s, cy - 18 * s)
    c.line(cx + 4 * s, cy + 14 * s, cx + 4 * s, cy - 18 * s)
    # base sparkle (gives it a snowy ground)
    c.restoreState()


def page_header(c, page_no):
    tracked(c, W / 2, 758, "A BAKERY CALLED SPRING  ·  A HEARTHLINE NOVEL  ·  VIVIENNE SEO", "Montserrat-Semi", 6.2, 1.3, AMBER_DEEP, "center")
    c.setStrokeColor(LINE)
    c.setLineWidth(0.6)
    c.line(72, 748, W - 72, 748)


def page_footer(c):
    c.setStrokeColor(LINE)
    c.setLineWidth(0.6)
    c.line(72, 58, W - 72, 58)
    tracked(c, W / 2, 44, "FREE KEEPSAKE PACK  ·  A-BAKERY-CALLED-SPRING.VERCEL.APP  ·  © 2026 VIVIENNE SEO", "Montserrat", 5.6, 1.0, PAGE_GREY, "center")


# ------------------------------------------------------------------ page 1 ----
def bookmark_one(c, x, y, w=144, h=432):
    c.saveState()
    p = rounded_path(c, x, y, w, h, 7)
    c.setFillColor(TEAL)
    c.drawPath(p, stroke=0, fill=1)
    # glow clipped to bookmark
    c.saveState()
    c.clipPath(p, stroke=0, fill=0)
    for r, a in ((110, 0.07), (70, 0.07), (40, 0.09)):
        c.setFillColor(HexColor("#ffb85c"))
        c.setFillAlpha(a)
        c.circle(x + w / 2, y + h - 70, r, stroke=0, fill=1)
    c.setFillAlpha(1)
    # snow
    snow_dots(c, x + 4, y + 4, w - 8, h - 8, 46, seed=11)
    c.restoreState()
    # inner frame
    c.setStrokeColor(GOLD)
    c.setStrokeAlpha(0.55)
    c.setLineWidth(0.7)
    c.roundRect(x + 6, y + 6, w - 12, h - 12, 4, stroke=1, fill=0)
    c.setStrokeAlpha(1)

    cx = x + w / 2
    lantern(c, cx, y + h - 70, 1.15)

    tracked(c, cx, y + h - 128, "88.7 FM  ·  THE HEARTH", "Montserrat-Semi", 5.8, 1.1, GOLD, "center")
    c.setFillColor(GOLD)
    sz = fit_size("The Long Night", "Pinyon", 25, w - 30)
    c.setFont("Pinyon", sz)
    c.drawCentredString(cx, y + h - 166, "The Long Night")

    ornament_rule(c, cx, y + h - 180, 44, GOLD, 0.75)

    c.setFillColor(CREAM)
    c.setFont("Cormorant-Italic", 10.2)
    q = simpleSplit("“Tell me what you'd carry out of a fire.”", "Cormorant-Italic", 10.2, w - 28)
    qy = y + h - 206
    for ln in q:
        c.drawCentredString(cx, qy, ln)
        qy -= 12.5

    c.setFillColor(HexColor("#d8c59c"))
    c.setFont("Cormorant-Italic", 9)
    c.drawCentredString(cx, qy - 4, "One thing. Good night.")

    # small tower mark
    ty = y + 92
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.9)
    c.line(cx - 8, ty, cx, ty + 22)
    c.line(cx + 8, ty, cx, ty + 22)
    c.line(cx - 5, ty + 7, cx + 5, ty + 7)
    c.line(cx - 2.4, ty + 14, cx + 2.4, ty + 14)
    c.setFillColor(HexColor("#ff9a6b"))
    c.circle(cx, ty + 24, 1.8, stroke=0, fill=1)
    # waves
    c.setStrokeColor(GOLD)
    c.setStrokeAlpha(0.6)
    c.arc(cx - 9, ty + 19, cx + 9, ty + 37, 30, 60)
    c.arc(cx - 9, ty + 19, cx + 9, ty + 37, 100, 60)
    c.setStrokeAlpha(1)

    c.setFillColor(GOLD)
    c.setFont("Playfair-SemiBold", 6.4)
    c.drawCentredString(cx, y + 52, "A Bakery Called Spring")
    tracked(c, cx, y + 38, "KHTH  ·  HEARTHLINE, WASHINGTON", "Montserrat", 4.9, 0.85, HexColor("#9fb2b2"), "center")
    tracked(c, cx, y + 26, "TUE & FRI  ·  10 P.M. – MIDNIGHT", "Montserrat", 4.9, 0.85, HexColor("#9fb2b2"), "center")
    c.restoreState()


def bookmark_two(c, x, y, w=144, h=432):
    c.saveState()
    p = rounded_path(c, x, y, w, h, 7)
    c.setFillColor(CREAM)
    c.drawPath(p, stroke=0, fill=1)
    c.setStrokeColor(AMBER_DEEP)
    c.setStrokeAlpha(0.55)
    c.setLineWidth(0.9)
    c.drawPath(p, stroke=1, fill=0)
    c.setStrokeAlpha(1)
    # inner frame
    c.setStrokeColor(TEAL)
    c.setStrokeAlpha(0.28)
    c.setLineWidth(0.6)
    c.roundRect(x + 6, y + 6, w - 12, h - 12, 4, stroke=1, fill=0)
    c.setStrokeAlpha(1)

    cx = x + w / 2
    # monogram stamp
    c.setStrokeColor(AMBER_DEEP)
    c.setLineWidth(1.1)
    c.circle(cx, y + h - 52, 19, stroke=1, fill=0)
    c.setStrokeColor(AMBER_DEEP)
    c.setStrokeAlpha(0.4)
    c.circle(cx, y + h - 52, 15.5, stroke=1, fill=0)
    c.setStrokeAlpha(1)
    c.setFillColor(TEAL)
    c.setFont("Playfair-Bold", 17)
    c.drawCentredString(cx, y + h - 58, "B")

    tracked(c, cx, y + h - 92, "A HEARTHLINE NOVEL", "Montserrat-Semi", 5.4, 1.15, AMBER_DEEP, "center")

    c.setFillColor(TEAL)
    c.setFont("Playfair-SemiBold", 12.5)
    c.drawCentredString(cx, y + h - 116, "A Bakery Called")
    c.setFillColor(AMBER_INK)
    c.setFont("Pinyon", 27)
    c.drawCentredString(cx, y + h - 150, "Spring")

    ornament_rule(c, cx, y + h - 166, 40, AMBER_DEEP, 0.55)

    snowflake(c, cx, y + h - 204, 15, AMBER_INK, 0.8)

    c.setFillColor(INK)
    c.setFont("Cormorant-Italic", 10.4)
    quote = "“The first snow falls on what's left. The second falls on what you choose.”"
    lines = simpleSplit(quote, "Cormorant-Italic", 10.4, w - 30)
    qy = y + h - 238
    for ln in lines:
        c.drawCentredString(cx, qy, ln)
        qy -= 12.6

    c.setFillColor(MUTED)
    c.setFont("Cormorant-Italic", 8.8)
    c.drawCentredString(cx, qy - 6, "Hearthline, Washington")
    c.setFillColor(INK)
    c.setFont("Cormorant-Italic", 9.4)
    c.drawCentredString(cx, qy - 22, "Bom. Like home, with a B.")

    # little snow bun line icon
    by = y + 112
    c.setStrokeColor(AMBER_INK)
    c.setLineWidth(0.9)
    pth = c.beginPath()
    pth.moveTo(cx - 13, by)
    pth.curveTo(cx - 15, by + 14, cx + 15, by + 14, cx + 13, by)
    pth.close()
    c.drawPath(pth, stroke=1, fill=0)
    c.line(cx - 15, by, cx + 15, by)
    for dx, dy in ((-6, 6), (0, 9), (6, 5), (-2, 3), (4, 2)):
        c.setFillColor(AMBER_INK)
        c.circle(cx + dx, by + dy, 0.9, stroke=0, fill=1)

    c.setFillColor(TEAL)
    c.setFont("Playfair-SemiBold", 6.4)
    c.drawCentredString(cx, y + 52, "Vivienne Seo")
    tracked(c, cx, y + 38, "BOM BAKERY  ·  14 MAIN STREET", "Montserrat", 4.9, 0.85, AMBER_DEEP, "center")
    tracked(c, cx, y + 26, "EST. 1987  ·  OPEN LATE", "Montserrat", 4.9, 0.85, AMBER_DEEP, "center")
    c.restoreState()


def page_bookmarks(c):
    page_header(c, 1)
    c.setFillColor(TEAL)
    c.setFont("Playfair-SemiBold", 15)
    c.drawCentredString(W / 2, 716, "Hearthline Winter Bookmarks")
    c.setFillColor(MUTED)
    c.setFont("Cormorant-Italic", 10.2)
    c.drawCentredString(W / 2, 700, "Two bookmarks to cut out — print at 100% on US Letter or A4, then cut along the dashed lines.")

    bw, bh = 144, 432
    gap = 44
    x1 = (W - (bw * 2 + gap)) / 2
    y = 186
    x2 = x1 + bw + gap
    dashed_cut(c, x1, y, bw, bh, 5)
    dashed_cut(c, x2, y, bw, bh, 5)
    bookmark_one(c, x1, y, bw, bh)
    bookmark_two(c, x2, y, bw, bh)

    # scissors hint
    c.setFillColor(PAGE_GREY)
    c.setFont("Cormorant-Italic", 9)
    c.drawCentredString(W / 2, y - 26, "Straight cuts only. Keep one; give the other to a friend on the longest night.")
    page_footer(c)
    c.showPage()


# ------------------------------------------------------------ recipe cards ----
def draw_paragraph(c, text, font, size, leading, x, y, maxw, color):
    c.setFillColor(color)
    c.setFont(font, size)
    for ln in simpleSplit(text, font, size, maxw):
        c.drawString(x, y, ln)
        y -= leading
    return y


def recipe_card_page(c, r, page_no):
    page_header(c, page_no)
    c.setFillColor(TEAL)
    c.setFont("Playfair-SemiBold", 15)
    c.drawCentredString(W / 2, 716, f"Bom Bakery Recipe Card {r['no']}")
    c.setFillColor(MUTED)
    c.setFont("Cormorant-Italic", 10.2)
    c.drawCentredString(W / 2, 700, "Print at 100% on US Letter or A4 and cut along the dashed line. A keepsake from A Bakery Called Spring.")

    cw, ch = 300, 448
    x = (W - cw) / 2
    y = 176
    dashed_cut(c, x, y, cw, ch, 6)

    card = rounded_path(c, x, y, cw, ch, 9)
    c.setFillColor(PAPER)
    c.drawPath(card, stroke=0, fill=1)

    # header band clipped to the card
    band_h = 96
    c.saveState()
    c.clipPath(card, stroke=0, fill=0)
    c.setFillColor(TEAL)
    c.rect(x, y + ch - band_h, cw, band_h, stroke=0, fill=1)
    c.restoreState()
    c.saveState()
    band_clip = c.beginPath()
    band_clip.rect(x, y + ch - band_h, cw, band_h)
    c.clipPath(band_clip, stroke=0, fill=0)
    for rad, a in ((120, 0.07), (70, 0.07)):
        c.setFillColor(HexColor("#ffb85c"))
        c.setFillAlpha(a)
        c.circle(x + cw - 34, y + ch - 16, rad, stroke=0, fill=1)
    c.setFillAlpha(1)
    snow_dots(c, x + 2, y + ch - band_h, cw - 4, band_h, 26, seed=40 + r["no"], max_alpha=0.4)
    c.restoreState()

    pad = 18
    tracked(c, x + pad, y + ch - 20, f"BOM BAKERY  ·  RECIPE CARD {r['no']:02d}", "Montserrat-Semi", 5.8, 1.15, GOLD, "left")
    c.setFillColor(CREAM)
    c.setFont("Playfair-SemiBold", 17.5)
    c.drawString(x + pad, y + ch - 43, r["title"])
    c.setFillColor(HexColor("#c9d3cf"))
    c.setFont("Cormorant-Italic", 9.2)
    c.drawString(x + pad, y + ch - 58, r["korean"])
    c.setFillColor(HexColor("#e6dcc4"))
    c.setFont("Cormorant", 8.8)
    c.drawString(x + pad, y + ch - 75, r["short"])

    # meta row
    my = y + ch - 112
    mx = x + pad
    c.setFont("Montserrat-Semi", 5.6)
    for m in r["meta"]:
        wdt = pdfmetrics.stringWidth(m.upper(), "Montserrat-Semi", 5.6) + 1.0 * len(m)
        c.setFillColor(HexColor("#efe2c6"))
        c.roundRect(mx - 5, my - 4.5, wdt + 12, 13, 6, stroke=0, fill=1)
        tracked(c, mx + 1, my, m.upper(), "Montserrat-Semi", 5.6, 1.0, HexColor("#5d4d33"), "left")
        mx += wdt + 18

    colw = cw - pad * 2
    yy = my - 24

    # ingredients — two columns of groups
    col_gap = 14
    if len(r["groups"]) == 2:
        gcol = (colw - col_gap) / 2
        for gi, (gname, items) in enumerate(r["groups"]):
            gx = x + pad + gi * (gcol + col_gap)
            gy = yy
            tracked(c, gx, gy, gname.upper(), "Montserrat-Semi", 5.6, 1.0, TEAL2, "left")
            gy -= 10.5
            c.setStrokeColor(LINE)
            c.setLineWidth(0.5)
            c.line(gx, gy + 5, gx + gcol, gy + 5)
            gy -= 4
            for it in items:
                c.setFillColor(AMBER_DEEP)
                c.circle(gx + 2, gy + 2.6, 1.0, stroke=0, fill=1)
                gy = draw_paragraph(c, it, "Cormorant", 8.0, 9.5, gx + 8, gy, gcol - 8, INK_SOFT)
                gy -= 1.5
        # compute lowest y of both columns
        low = []
        for gi, (gname, items) in enumerate(r["groups"]):
            ln_count = sum(len(simpleSplit(it, "Cormorant", 8.0, gcol - 8)) for it in items)
            low.append(yy - 14.5 - ln_count * 9.5 - len(items) * 1.5)
        yy = min(low) - 8
    else:
        for gname, items in r["groups"]:
            tracked(c, x + pad, yy, gname.upper(), "Montserrat-Semi", 5.6, 1.0, TEAL2, "left")
            yy -= 13
            for it in items:
                yy = draw_paragraph(c, it, "Cormorant", 7.4, 8.9, x + pad + 8, yy, colw - 8, INK_SOFT)
            yy -= 5

    # method
    tracked(c, x + pad, yy, "METHOD", "Montserrat-Semi", 5.6, 1.0, TEAL2, "left")
    c.setStrokeColor(LINE)
    c.setLineWidth(0.5)
    c.line(x + pad, yy - 5.5, x + cw - pad, yy - 5.5)
    yy -= 16
    for i, step in enumerate(r["steps"], start=1):
        c.setFillColor(TEAL)
        c.circle(x + pad + 5.2, yy + 2.8, 6.0, stroke=0, fill=1)
        c.setFillColor(GOLD)
        c.setFont("Montserrat-Semi", 6.0)
        c.drawCentredString(x + pad + 5.2, yy + 0.8, str(i))
        yy = draw_paragraph(c, step, "Cormorant", 8.0, 9.6, x + pad + 15, yy, colw - 15, INK_SOFT)
        yy -= 3.0

    # note pinned at bottom inside card
    c.setStrokeColor(HexColor("#d79a4e"))
    c.setLineWidth(1.8)
    c.line(x + pad, y + 18, x + pad, y + 62)
    c.setFillColor(MUTED)
    c.setFont("Cormorant-Italic", 8.2)
    nl = simpleSplit(r["note"], "Cormorant-Italic", 8.2, colw - 12)
    ny = y + 56
    for ln in nl:
        c.drawString(x + pad + 8, ny, ln)
        ny -= 10.0
    print(f"card {r['no']}: method ends at y={yy:.1f}; note block starts y={y + 16:.1f}..{y + 62:.1f}; last note y={ny + 10:.1f}")

    # card border
    c.setStrokeColor(LINE)
    c.setLineWidth(0.8)
    c.roundRect(x, y, cw, ch, 9, stroke=1, fill=0)

    c.setFillColor(PAGE_GREY)
    c.setFont("Cormorant-Italic", 9)
    c.drawCentredString(W / 2, y - 26, "Baker's note: " + r["bakers"])
    page_footer(c)
    c.showPage()


RECIPES = [
    {
        "no": 1,
        "title": "Grandmother's Snow Buns",
        "korean": "Soft steamed buns with red bean and a dusting of rice-flour snow",
        "short": "Makes 12  ·  2 hr 30 min  ·  Steamed (or baked at 350 °F / 180 °C, 18–20 min)",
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
                "2 tbsp toasted rice flour, for dusting",
            ]),
        ],
        "steps": [
            "Warm the milk to about 110 °F / 43 °C. Stir in the yeast and sugar; stand 8 minutes until foamy.",
            "Whisk flour and salt. Add the milk, egg and butter; mix to a shaggy dough.",
            "Knead 8–10 minutes until smooth and elastic. Cover; rise 60–75 minutes until doubled.",
            "Divide into 12; flatten each to a 3-inch round. Set 1 tbsp red bean paste in the centre; pinch the seam closed.",
            "Set seam-side down on parchment; proof 30 minutes.",
            "Steam over gently boiling water 15 minutes — don't lift the lid early.",
            "Rest 2 minutes; dust with toasted rice flour while warm. Serve hot with barley tea.",
        ],
        "note": "“Don't be greedy at the seam,” Halmoni wrote on the back of the card. “A snow bun should sit heavy in the hand, not burst in the steam.”",
        "bakers": "No steamer? Bake at 350 °F / 180 °C for 18–20 minutes. They'll be snow bread, not snow buns — still worth it.",
    },
    {
        "no": 2,
        "title": "Warm Yuja Cream Brioche",
        "korean": "Pillowy brioche split and filled with whipped yuja (citron) cream",
        "short": "Makes 8  ·  3 hr 30 min incl. rises  ·  Baked at 350 °F / 180 °C",
        "meta": ["Makes 8", "3 hr 30 min", "350 °F / 180 °C"],
        "groups": [
            ("Brioche", [
                "2½ cups (315 g) bread flour",
                "2¼ tsp (7 g) instant yeast",
                "3 tbsp sugar",
                "½ tsp fine salt",
                "3 eggs",
                "¼ cup (60 ml) warm whole milk",
                "½ cup (113 g) cold butter, cubed",
            ]),
            ("Yuja cream", [
                "4 oz (113 g) cream cheese, softened",
                "1/3 cup (40 g) powdered sugar",
                "3 tbsp yuja marmalade, plus extra",
                "½ tsp vanilla extract",
                "½ cup (120 ml) cold heavy cream",
            ]),
        ],
        "steps": [
            "Mix flour, yeast, sugar and salt in a stand mixer. Add the eggs and milk; knead 5 minutes.",
            "Add the cold butter a cube at a time; knead 10–12 minutes until the dough pulls clean from the bowl.",
            "Cover; rise 90 minutes until doubled. Chill 30 minutes.",
            "Divide into 8 smooth rolls; set in a buttered pan. Prove 45 minutes.",
            "Bake at 350 °F / 180 °C for 22–25 minutes until deep gold. Cool completely.",
            "Beat cream cheese, sugar, yuja marmalade and vanilla until smooth. Add cold cream; whip to soft peaks.",
            "Split each bun; spoon or pipe in the cream; finish with a little warm marmalade. Serve slightly warm.",
        ],
        "note": "“Yuja peel is bitter,” Halmoni said. “So should the cream taste like a window opened in the middle of winter.”",
        "bakers": "Unfilled buns freeze up to a month. Thaw, warm 4 minutes in a low oven, and fill just before serving.",
    },
]


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(OUT), pagesize=(W, H))
    c.setTitle("Hearthline Winter Bookmarks & Recipe Cards — A Bakery Called Spring by Vivienne Seo")
    c.setAuthor("Vivienne Seo")
    c.setSubject("Printable keepsakes: two winter bookmarks and two Bom Bakery recipe cards")
    c.setCreator("A Bakery Called Spring (Hearthline #1)")
    page_bookmarks(c)
    for r in RECIPES:
        recipe_card_page(c, r, r["no"] + 1)
    c.save()
    print("wrote", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
