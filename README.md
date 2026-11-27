# Free Thumbnail Studio

Build a YouTube thumbnail or Shorts cover from one photo and a short headline. No AI image generation, no API keys, no credits. Local Python and Pillow only.

## What it does

- Cover-crops your photo to 1280x720 (YouTube) or 1080x1920 (Shorts covers)
- Dark gradient behind the text so white letters stay readable on any photo
- Headline auto-fits to the largest readable size, with a black outline
- Accent words in yellow, text on the left, right or bottom
- Prints a JSON summary with the real output size

## Quick start

```bash
cd examples/hello
python3 make_sample.py
python3 ../../scripts/thumbnail.py photo.png --text "THE LAST|LIGHTHOUSE" --accent LIGHTHOUSE
```

That writes `thumbnail.png` at 1280x720.

## Usage

```bash
python3 scripts/thumbnail.py photo.jpg --text "HE FOUND|THE LETTER" --accent LETTER
python3 scripts/thumbnail.py photo.jpg --text "5 MISTAKES" --size 1080x1920 --position bottom --out cover.png
```

Use `|` in `--text` for a line break. Keep the headline to 2-4 big words.

## Requirements

- Python 3.10 or newer with Pillow (`pip install Pillow`)
- A bold TTF font (DejaVu Sans Bold auto-detected, or pass `--font`)

## Honest limits

This composes text over a photo you supply. It does not generate imagery, remove backgrounds or add faces. Text is baked in, so changing a word means re-running the builder. Check the result at small size before publishing.

## Licence

MIT. Free to use, copy and modify.
