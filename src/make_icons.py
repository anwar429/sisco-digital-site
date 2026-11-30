#!/usr/bin/env python3
"""Draws the PNG and ICO favicons from the logo shape. Run: python3 src/make_icons.py"""
import os
from PIL import Image, ImageDraw
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def logo(px):
    k = 8 * px / 32  # 8x supersample
    im = Image.new("RGBA", (px * 8, px * 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, px * 8 - 1, px * 8 - 1], radius=9 * k, fill="#17A673")
    d.line([19 * k, 19 * k, 24.5 * k, 24.5 * k], fill="#F5B700", width=round(3.4 * k))
    for x, y in ((19, 19), (24.5, 24.5)):
        d.ellipse([(x - 1.7) * k, (y - 1.7) * k, (x + 1.7) * k, (y + 1.7) * k], fill="#F5B700")
    d.ellipse([7 * k, 7 * k, 22 * k, 22 * k], outline="#ffffff", width=round(3 * k))
    return im.resize((px, px), Image.LANCZOS)
logo(48).save(os.path.join(OUT, "favicon-48.png"))
logo(180).save(os.path.join(OUT, "apple-touch-icon.png"))
logo(48).save(os.path.join(OUT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
