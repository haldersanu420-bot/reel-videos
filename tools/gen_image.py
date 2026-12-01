#!/usr/bin/env python3
"""Free AI scene image via Pollinations (needs image.pollinations.ai allowed).

Usage: python3 tools/gen_image.py "<English scene prompt>" out.png [seed]
- Adds a consistent style + "no text" to the prompt.
- Retries when the free API is busy (HTTP 503/429), up to ~6 tries.
- Crops off the bottom watermark strip and resizes to 1080x1920.
Exit code 1 if it fails: then draw the scene yourself as SVG instead.
"""
import os, ssl, sys, time, urllib.parse, urllib.request, io
from PIL import Image

STYLE = ("flat 2D storybook illustration, Bengali Indian setting, warm rich colours, "
         "clean shapes, cinematic lighting, vertical composition, no text, no letters, no words, no watermark")
CA = "/root/.ccr/ca-bundle.crt"


def fetch(prompt, seed):
    q = urllib.parse.quote(f"{prompt}, {STYLE}")
    url = f"https://image.pollinations.ai/prompt/{q}?width=768&height=1344&nologo=true&seed={seed}"
    ctx = ssl.create_default_context(cafile=CA) if os.path.exists(CA) else None
    with urllib.request.urlopen(url, timeout=150, context=ctx) as r:
        return r.read()


def main(prompt, out, seed="1"):
    for i in range(6):
        try:
            data = fetch(prompt, seed)
            img = Image.open(io.BytesIO(data)).convert("RGB")
            w, h = img.size
            img = img.crop((0, 0, w, int(h * 0.93)))           # drop watermark strip
            w, h = img.size
            tw = int(h * 9 / 16)
            if tw <= w:
                img = img.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
            else:
                th = int(w * 16 / 9)
                img = img.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
            img.resize((1080, 1920), Image.LANCZOS).save(out)
            print("OK", out)
            return
        except Exception as e:  # busy / network
            print(f"try {i+1} failed: {e}", file=sys.stderr)
            time.sleep(15 + i * 10)
    sys.exit(1)


if __name__ == "__main__":
    main(*sys.argv[1:4])
