#!/usr/bin/env python3
"""Generate a sample photo so the hello example runs without any downloads."""
from PIL import Image, ImageDraw

W, H = 1600, 1200
img = Image.new("RGB", (W, H))
draw = ImageDraw.Draw(img)
for y in range(H):  # sky gradient, deep blue to warm orange
    t = y / H
    draw.line([(0, y), (W, y)], fill=(int(20 + 200 * t), int(40 + 90 * t), int(120 - 60 * t)))
draw.ellipse([W * 0.62, H * 0.18, W * 0.62 + 260, H * 0.18 + 260], fill=(255, 214, 90))  # sun
draw.polygon([(0, H), (W * 0.45, H * 0.55), (W * 0.8, H)], fill=(30, 40, 70))  # mountains
draw.polygon([(W * 0.35, H), (W * 0.75, H * 0.62), (W, H)], fill=(20, 30, 55))
img.save("photo.png")
print("photo.png written (1600x1200)")
