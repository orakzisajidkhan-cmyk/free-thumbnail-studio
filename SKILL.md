---
name: free-thumbnail-studio
description: Build a YouTube thumbnail or Shorts cover from one photo and a short headline. Use when the user wants a thumbnail, cover frame or title card made locally with big readable text. No AI image generation, no API keys, no credits; Python and Pillow only.
license: MIT
---

# Free Thumbnail Studio

Turn one photo plus a short headline into a thumbnail with big, readable text, entirely on the local machine.

## What it does

- Cover-crops the photo to the canvas (1280x720 for YouTube, 1080x1920 for Shorts covers)
- Adds a dark gradient behind the text so white letters stay readable on any photo
- Auto-fits the headline to the largest size that fits, with a black outline
- Colours chosen accent words yellow
- Text can sit on the left, right or bottom
- Prints a JSON summary with the real output size

## Usage

```bash
python3 scripts/thumbnail.py photo.jpg --text "HE FOUND|THE LETTER" --accent LETTER
python3 scripts/thumbnail.py photo.jpg --text "5 MISTAKES" --size 1080x1920 --position bottom --out cover.png
```

Use `|` in `--text` for a line break. Keep the headline to 2-4 big words; thumbnails are read at small size.

## Requirements

- Python 3.10 or newer with Pillow (`pip install Pillow`)
- A bold TTF font (DejaVu Sans Bold is auto-detected; pass `--font` for another)

## Honest limits

- This composes text over a photo you supply. It does not generate or edit imagery, remove backgrounds, or add faces.
- Text is baked into the image; changing a word means re-running the builder.
- Keep the headline short. Long headlines shrink the font and stop reading at thumbnail size.
- Check the result at small size before publishing; if a word disappears, shorten the headline or move the text side.

## Example

`examples/hello/make_sample.py` generates a sample photo, then:

```bash
python3 ../../scripts/thumbnail.py photo.png --text "THE LAST|LIGHTHOUSE" --accent LIGHTHOUSE
```
