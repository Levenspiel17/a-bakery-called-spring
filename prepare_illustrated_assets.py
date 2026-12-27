#!/usr/bin/env python3
"""Build the v3 Special Illustrated Edition visuals for the A Bakery Called Spring site.

Source files live outside the site repo (author's workspace):
  ../romance-seoul-2026/hybrid-book1/special-illustrated/preview/cover-fullwrap-preview.png
      → assets/illustrated/cover-special.webp (front-cover trim crop)
  ../romance-seoul-2026/hybrid-book1/special-illustrated/preview/sample-render-ch09-p067.png
      → assets/illustrated/sample-ch09-p067.webp
  ../romance-seoul-2026/hybrid-book1/special-illustrated/preview/sample-render-ch22-p167.png
      → assets/illustrated/sample-ch22-p167.webp

The generated WebP files are committed, so the deploy needs nothing else.
"""
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
BOOK = ROOT.parent / "romance-seoul-2026" / "hybrid-book1"
PREVIEW = BOOK / "special-illustrated" / "preview"
OUT = ROOT / "assets" / "illustrated"

PAGES = [
    ("sample-render-ch09-p067.png", "sample-ch09-p067.webp"),
    ("sample-render-ch22-p167.png", "sample-ch22-p167.webp"),
]


def cover_front_crop(max_w: int = 640, quality: int = 84):
    """Crop the front-cover trim box out of the full-wrap preview using cover-meta.json."""
    src = PREVIEW / "cover-fullwrap-preview.png"
    im = Image.open(src).convert("RGB")
    meta = json.loads((PREVIEW / "cover-meta.json").read_text(encoding="utf-8"))
    page_w, page_h = meta["page_px"]
    x0, y0, x1, y1 = meta["zones_px"]["front_trim_px"]
    sx, sy = im.width / page_w, im.height / page_h
    box = (round(x0 * sx), round(y0 * sy), round(x1 * sx), round(y1 * sy))
    crop = im.crop(box)
    if crop.width > max_w:
        crop = crop.resize((max_w, round(crop.height * max_w / crop.width)), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    dst = OUT / "cover-special.webp"
    crop.save(dst, "WEBP", quality=quality, method=6)
    print(f"  {dst.relative_to(ROOT)}  {crop.width}x{crop.height}  {dst.stat().st_size/1024:.0f} KB  (crop box {box})")


def sample_pages(max_w: int = 600, quality: int = 82):
    OUT.mkdir(parents=True, exist_ok=True)
    for src_name, dst_name in PAGES:
        im = Image.open(PREVIEW / src_name).convert("RGB")
        if im.width > max_w:
            im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
        dst = OUT / dst_name
        im.save(dst, "WEBP", quality=quality, method=6)
        print(f"  {dst.relative_to(ROOT)}  {im.width}x{im.height}  {dst.stat().st_size/1024:.0f} KB")


def main():
    print("illustrated:")
    cover_front_crop()
    sample_pages()


if __name__ == "__main__":
    main()
