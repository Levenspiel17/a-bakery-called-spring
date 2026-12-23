#!/usr/bin/env python3
"""Build the v2 visual assets for the A Bakery Called Spring site.

Source files live outside the site repo (author's workspace):
  ../romance-seoul-2026/hybrid-book1/covers/art/art-a.png            → assets/art/main-street.webp
  ../romance-seoul-2026/hybrid-book1/covers/art/art-b.png            → assets/art/window-night.webp
  ../romance-seoul-2026/hybrid-book1/character-photocards/*.png      → assets/photocards/*.webp
  downloads/hearthline-winter-bookmark-and-recipe-cards.pdf          → assets/previews/pdf-p1..3.webp

The generated WebP files are committed, so the deploy needs nothing else.
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
BOOK = ROOT.parent / "romance-seoul-2026" / "hybrid-book1"

ART = {
    "main-street.webp": BOOK / "covers" / "art" / "art-a.png",
    "window-night.webp": BOOK / "covers" / "art" / "art-b.png",
}
PHOTOCARDS = [
    "mira-01-winter-editorial",
    "grady-01-winter-editorial",
    "mira-02-seoul-hip",
    "grady-02-seoul-hip",
    "mira-03-summer-breeze",
    "grady-03-summer-breeze",
]


def to_webp(src: Path, dst: Path, quality: int = 82, alpha_quality: int = 90, max_w: int | None = None):
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src)
    if max_w and im.width > max_w:
        h = round(im.height * max_w / im.width)
        im = im.resize((max_w, h), Image.LANCZOS)
    if im.mode == "RGBA":
        im.save(dst, "WEBP", quality=quality, alpha_quality=alpha_quality, method=6)
    else:
        im.convert("RGB").save(dst, "WEBP", quality=quality, method=6)
    print(f"  {dst.relative_to(ROOT)}  {im.width}x{im.height}  {dst.stat().st_size/1024:.0f} KB")


def pdf_previews():
    import pymupdf

    pdf = ROOT / "downloads" / "hearthline-winter-bookmark-and-recipe-cards.pdf"
    doc = pymupdf.open(pdf)
    out = ROOT / "assets" / "previews"
    out.mkdir(parents=True, exist_ok=True)
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6), alpha=False)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        if im.width > 1100:
            im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        dst = out / f"pdf-p{i}.webp"
        im.save(dst, "WEBP", quality=82, method=6)
        print(f"  {dst.relative_to(ROOT)}  {im.width}x{im.height}  {dst.stat().st_size/1024:.0f} KB")


def main():
    print("art:")
    for name, src in ART.items():
        to_webp(src, ROOT / "assets" / "art" / name, quality=80)
    print("photocards:")
    for key in PHOTOCARDS:
        to_webp(BOOK / "character-photocards" / f"{key}.png",
                ROOT / "assets" / "photocards" / f"{key}.webp", quality=82, alpha_quality=90)
    print("previews:")
    pdf_previews()


if __name__ == "__main__":
    main()
