#!/usr/bin/env python3
"""Build a YouTube thumbnail from one photo and a headline. Local only, no API keys.

Usage:
  python3 thumbnail.py photo.jpg --text "HE FOUND|THE LETTER" --accent LETTER
  python3 thumbnail.py photo.jpg --text "5 MISTAKES" --size 1080x1920 --out cover.png

Options:
  --text      Headline. Use | for a line break. Keep it to 2-4 big words.
  --accent    Word(s) to colour yellow (comma-separated, case-insensitive).
  --size      Canvas size, default 1280x720 (YouTube). 1080x1920 for Shorts covers.
  --position  Text side: left (default), right or bottom.
  --out       Output file (default thumbnail.png).
  --font      Path to a bold TTF font (default: DejaVu Sans Bold if found).

Prints a JSON summary with the real output size.
"""
import argparse
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
]


def find_font(explicit):
    if explicit:
        return explicit
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return path
    return None


def cover_crop(img, w, h):
    scale = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    x = (img.width - w) // 2
    y = (img.height - h) // 2
    return img.crop((x, y, x + w, y + h))


def darken_side(img, position):
    """Dark gradient behind the text so white letters stay readable."""
    w, h = img.size
    overlay = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(overlay)
    steps = 60
    if position == "left":
        span = int(w * 0.62)
        for i in range(steps):
            x0 = span * i // steps
            x1 = span * (i + 1) // steps
            d.rectangle([x0, 0, x1, h], fill=int(190 * (1 - i / steps)))
    elif position == "right":
        span = int(w * 0.62)
        for i in range(steps):
            x1 = w - span * i // steps
            x0 = w - span * (i + 1) // steps
            d.rectangle([x0, 0, x1, h], fill=int(190 * (1 - i / steps)))
    else:  # bottom
        span = int(h * 0.5)
        for i in range(steps):
            y1 = h - span * i // steps
            y0 = h - span * (i + 1) // steps
            d.rectangle([0, y0, w, y1], fill=int(190 * (1 - i / steps)))
    black = Image.new("RGB", (w, h), (0, 0, 0))
    return Image.composite(black, img, overlay)


def fit_font(draw, lines, font_path, max_w, max_h):
    size = 400
    while size > 20:
        font = ImageFont.truetype(font_path, size)
        widths = [draw.textlength(line, font=font) for line in lines]
        total_h = size * 1.12 * len(lines)
        if max(widths) <= max_w and total_h <= max_h:
            return font, size
        size -= 8
    return ImageFont.truetype(font_path, 20), 20


def draw_line(draw, x, y, line, font, accent_words):
    """Draw one line word by word; accent words in yellow, rest white, black outline."""
    cx = x
    space = draw.textlength(" ", font=font)
    for word in line.split(" "):
        color = (255, 210, 40) if word.strip(".,!?").upper() in accent_words else (255, 255, 255)
        draw.text((cx, y), word, font=font, fill=color, stroke_width=max(3, font.size // 14),
                  stroke_fill=(0, 0, 0))
        cx += draw.textlength(word, font=font) + space


def main():
    p = argparse.ArgumentParser(description="Build a thumbnail from a photo and a headline.")
    p.add_argument("photo")
    p.add_argument("--text", required=True, help="Headline; use | for line breaks")
    p.add_argument("--accent", default="", help="Comma-separated words to colour yellow")
    p.add_argument("--size", default="1280x720")
    p.add_argument("--position", choices=["left", "right", "bottom"], default="left")
    p.add_argument("--out", default="thumbnail.png")
    p.add_argument("--font", default=None)
    args = p.parse_args()

    font_path = find_font(args.font)
    if not font_path:
        sys.exit("No bold font found. Pass --font /path/to/font.ttf")

    w, h = (int(v) for v in args.size.lower().split("x"))
    img = Image.open(args.photo).convert("RGB")
    img = cover_crop(img, w, h)
    img = darken_side(img, args.position)

    lines = [ln.strip().upper() for ln in args.text.split("|") if ln.strip()]
    accent_words = {a.strip().upper() for a in args.accent.split(",") if a.strip()}

    draw = ImageDraw.Draw(img)
    margin = int(w * 0.05)
    if args.position == "bottom":
        max_w, max_h = w - 2 * margin, int(h * 0.42)
    else:
        max_w, max_h = int(w * 0.56), int(h * 0.8)
    font, size = fit_font(draw, lines, font_path, max_w, max_h)
    line_h = size * 1.12
    block_h = line_h * len(lines)

    if args.position == "left":
        x, y = margin, (h - block_h) / 2
    elif args.position == "right":
        x, y = w - margin - max_w, (h - block_h) / 2
    else:
        x, y = margin, h - margin - block_h

    for line in lines:
        draw_line(draw, x, y, line, font, accent_words)
        y += line_h

    img.save(args.out)
    print(json.dumps({"output": os.path.abspath(args.out), "width": w, "height": h,
                      "font_size": size, "lines": lines}))


if __name__ == "__main__":
    main()
