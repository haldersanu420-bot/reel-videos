#!/usr/bin/env python3
"""Copyright watermark for every reel (owner's rule, 2 Dec 2026).

Two burned-in layers:
  1. Corner badge, very top-left (x24, y6, 80% size), 75% opacity: dark terracotta pill with a
     cream border, the round "বাঁকুড়ার ঘোড়া" logo + "© শুভ্রনীল হালদার".
  2. Moving mark: faint white "© শুভ্রনীল হালদার" that jumps every 6 s between
     5 spots (y = 30/48/62/40/22 % of height) so it can't be cropped or blurred out.
     Never in the bottom caption zone, never on the right-edge buttons.

Usage:
  python3 tools/watermark.py make                 # builds assets/watermark_badge.png + watermark_moving.png
  python3 tools/watermark.py apply in.mp4 out.mp4 # burns both layers in (audio copied)
  python3 tools/watermark.py check out.mp4 sheet.png  # frames at 1 s, 7 s, 13 s, 19 s, 25 s for a visual check

Run `apply` as the LAST step after render, before upload. Never let the badge cover the
hook text or dialogue bubbles — move the scene layout down, not the badge.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, features

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
FONT = os.path.join(ROOT, "fonts", "HindSiliguri-Bold.ttf")
LOGO_SVG = os.path.join(ASSETS, "logo_horse.svg")
BADGE = os.path.join(ASSETS, "watermark_badge.png")
MOVING = os.path.join(ASSETS, "watermark_moving.png")
TEXT = "© শুভ্রনীল হালদার"
BADGE_XY = (24, 6)    # top strip above the "রায়বাড়ি • পর্ব N" pill — (36,150) covered the headline
BADGE_SCALE = 0.8
SPOTS_Y = [0.30, 0.48, 0.62, 0.40, 0.22]   # fraction of video height
SPOTS_X = [0.10, 0.22, 0.08, 0.18, 0.14]   # fraction of width (left side, away from right buttons)
STEP = 6                                   # seconds per spot


def _font(size):
    kw = {"layout_engine": ImageFont.Layout.RAQM} if features.check("raqm") else {}
    if not kw:
        print("WARNING: PIL has no RAQM — Bengali may render wrong. pip install --break-system-packages pillow (with libraqm)")
    return ImageFont.truetype(FONT, size, **kw)


def _logo(size):
    tmp = "/tmp/_wm_logo.png"
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), LOGO_SVG, "-o", tmp], check=True)
    logo = Image.open(tmp).convert("RGBA")
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    logo.putalpha(Image.composite(logo.getchannel("A"), mask, mask))
    return logo


def make():
    os.makedirs(ASSETS, exist_ok=True)
    # 1. badge
    f = _font(40)
    tb = ImageDraw.Draw(Image.new("RGBA", (10, 10))).textbbox((0, 0), TEXT, font=f)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    pad, logo_s, gap = 10, 64, 14
    h = logo_s + 2 * pad
    w = pad + logo_s + gap + tw + 26
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=(110, 40, 18, 225), outline=(246, 221, 184, 255), width=3)
    img.alpha_composite(_logo(logo_s), (pad, pad))
    d.text((pad + logo_s + gap, h / 2 - th / 2 - tb[1]), TEXT, font=f, fill=(255, 255, 255, 255))
    a = img.getchannel("A").point(lambda v: int(v * 0.75))
    img.putalpha(a)
    img = img.resize((int(w * BADGE_SCALE), int(h * BADGE_SCALE)), Image.LANCZOS)
    img.save(BADGE)
    # 2. moving mark
    f2 = _font(44)
    tb = ImageDraw.Draw(Image.new("RGBA", (10, 10))).textbbox((0, 0), TEXT, font=f2, stroke_width=2)
    m = Image.new("RGBA", (tb[2] - tb[0] + 8, tb[3] - tb[1] + 8), (0, 0, 0, 0))
    ImageDraw.Draw(m).text((4 - tb[0], 4 - tb[1]), TEXT, font=f2, fill=(255, 255, 255, 255),
                           stroke_width=2, stroke_fill=(0, 0, 0, 255))
    m.putalpha(m.getchannel("A").point(lambda v: int(v * 0.22)))
    m.save(MOVING)
    print("made", BADGE, MOVING)


def _pick(vals, scale):
    k = f"mod(floor(t/{STEP}),{len(vals)})"
    expr = f"{vals[-1]}*{scale}"
    for i in range(len(vals) - 2, -1, -1):
        expr = f"if(eq({k},{i}),{vals[i]}*{scale},{expr})"
    return expr


def apply(src, dst):
    if not (os.path.exists(BADGE) and os.path.exists(MOVING)):
        make()
    fc = (f"[0:v][1:v]overlay={BADGE_XY[0]}:{BADGE_XY[1]}[b];"
          f"[b][2:v]overlay=x='{_pick(SPOTS_X, 'W')}':y='{_pick(SPOTS_Y, 'H')}':eval=frame,format=yuv420p[v]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", BADGE, "-i", MOVING,
           "-filter_complex", fc, "-map", "[v]", "-map", "0:a?",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "copy",
           "-movflags", "+faststart", dst]
    subprocess.run(cmd, check=True)
    print("watermarked", dst)


def check(video, sheet):
    tiles = []
    for i, t in enumerate([1, 7, 13, 19, 25]):
        p = f"/tmp/_wm_{i}.png"
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", video,
                            "-frames:v", "1", "-vf", "scale=360:-1", p])
        if r.returncode == 0 and os.path.exists(p):
            tiles.append(Image.open(p))
    if not tiles:
        sys.exit("no frames")
    out = Image.new("RGB", (sum(t.width for t in tiles), max(t.height for t in tiles)), "black")
    x = 0
    for t in tiles:
        out.paste(t, (x, 0)); x += t.width
    out.save(sheet)
    print("sheet", sheet)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["make"]:
        make()
    elif a[:1] == ["apply"] and len(a) == 3:
        apply(a[1], a[2])
    elif a[:1] == ["check"] and len(a) == 3:
        check(a[1], a[2])
    else:
        sys.exit(__doc__)
