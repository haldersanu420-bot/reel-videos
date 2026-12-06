#!/usr/bin/env python3
"""Remotion motion layer on top of a finished cartoon reel (owner, 6 Dec 2026).

Usage:  python3 tools/motion_layer.py motion.json videos/<date>-<slug>-cartoon.mp4 videos/<date>-<slug>-motion.mp4
        python3 tools/motion_layer.py motion.json base.mp4 out.mp4 --stills 2.5,13,29   # PNG stills only, no video

The characters, bubbles, headline and captions come from tools/cartoon_reel.py exactly as before.
This adds what Remotion does well: pop-ups, tape labels, callouts, stamps, counting numbers,
zoom punches, shakes, flashes, particles, and extra sound effects from music/sfx/.
Then run tools/watermark.py on the result as usual (rules/shorts-make.md step 8b).

motion.json (times in seconds of the cartoon reel, positions in pixels on 1080x1920):
{
  "lang": "bn",                       # "hi" for the Instagram Hindi version (Devanagari text)
  "events": [
    {"type": "tape",     "at": 0.6,  "dur": 2.0, "x": 540, "y": 640, "text": "সাবধান!", "color": "red", "sfx": "swoosh"},
    {"type": "pop",      "at": 29.0, "x": 540, "y": 640, "emoji": "😱", "text": "আসল মোড়!"},
    {"type": "callout",  "at": 37.0, "x": 540, "y": 1280, "text": "মনে রাখো!", "arrow": "up"},
    {"type": "stamp",    "at": 13.5, "x": 760, "y": 1150, "text": "ফাঁদ!"},
    {"type": "counter",  "at": 46.0, "x": 540, "y": 1250, "to": 1930},
    {"type": "zoom",     "at": 28.2, "dur": 1.2, "scale": 1.08},
    {"type": "shake",    "at": 24.0, "dur": 0.5, "strength": 16},
    {"type": "flash",    "at": 24.0},
    {"type": "particles","at": 57.6, "dur": 2.5, "kind": "sparkle"}
  ],
  "sfx": [{"at": 46.0, "name": "magic_up", "volume": 0.5}]
}
Types: pop, tape (yellow|red|green|blue), callout (arrow down|up|left|right), stamp, counter,
counter (plain digits; "group": true for 1,00,000 style), zoom (max 1.08), shake, flash, particles (sparkle|confetti|hearts|rain|question).
"sfx" names are files in music/sfx/ without ".ogg". Positions are kept inside the safe box
(Shorts: x 110..870, y 540..1360; long 16:9: x 170..1750, y 230..800) so overlays never cover the headline, captions or YouTube's buttons.

Needs Node 20+, `npm ci` in remotion/ (done automatically when node_modules is missing) and the
pre-installed headless Chrome (/opt/pw-browsers). Exit code 1 on failure: then post the cartoon
reel without the motion layer and say so in the log (never hold the reel back for it).
"""
import glob, json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RM = os.path.join(ROOT, "remotion")
JOB = os.path.join(RM, "public", "_job")
SFX_DIR = os.path.join(ROOT, "music", "sfx")
TYPES = {"pop", "tape", "callout", "stamp", "counter", "zoom", "shake", "flash", "particles"}
TEXT_TYPES = {"tape", "callout", "stamp"}


def fail(msg):
    raise SystemExit(f"motion_layer: {msg}")


def run(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write((r.stdout + r.stderr)[-4000:])
        fail(f"command failed: {' '.join(cmd[:3])}")
    return r.stdout


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(out.strip())


def size(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", path])
    w, h = out.strip().split(",")[:2]
    return int(w), int(h)


def check(plan, dur):
    """Catch mistakes before a render: unknown types, missing text or sfx, times past the end."""
    names = set()
    for i, e in enumerate(plan.get("events", [])):
        t = e.get("type")
        if t not in TYPES:
            fail(f"event {i + 1}: unknown type {t!r} (use one of {sorted(TYPES)})")
        if not isinstance(e.get("at"), (int, float)) or not 0 <= e["at"] < dur:
            fail(f"event {i + 1}: 'at' must be a time inside the reel (0..{dur:.1f}s)")
        if t in TEXT_TYPES and not e.get("text"):
            fail(f"event {i + 1}: {t} needs 'text'")
        if t == "pop" and not (e.get("emoji") or e.get("text")):
            fail(f"event {i + 1}: pop needs 'emoji' or 'text'")
        if t == "counter" and not isinstance(e.get("to"), (int, float)):
            fail(f"event {i + 1}: counter needs a number 'to'")
        if t == "zoom" and e.get("scale", 1.08) > 1.08:
            print(f"motion_layer: note: event {i + 1} zoom {e['scale']} is capped at 1.08 (captions must stay on screen)")
        if e.get("sfx"):
            names.add(e["sfx"])
    for s in plan.get("sfx", []):
        names.add(s.get("name"))
    for n in names:
        if not n or not os.path.exists(os.path.join(SFX_DIR, f"{n}.ogg")):
            fail(f"sound {n!r} is not in music/sfx/ (only the repo's credited sounds are allowed)")
    return names


def browser():
    found = sorted(glob.glob("/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"))
    return found[-1] if found else None


def main():
    args = [a for a in sys.argv[1:]]
    stills = None
    if "--stills" in args:
        i = args.index("--stills")
        stills = [float(x) for x in args[i + 1].split(",")]
        del args[i:i + 2]
    if len(args) != 3:
        fail("usage: motion_layer.py motion.json base.mp4 out.mp4 [--stills 2.5,13]")
    plan_path, base, out = (os.path.abspath(a) for a in args)
    plan = json.load(open(plan_path, encoding="utf-8"))
    dur = duration(base)
    sounds = check(plan, dur)

    if not os.path.isdir(os.path.join(RM, "node_modules")):
        print("motion_layer: installing Remotion (npm ci) ...")
        run(["npm", "ci", "--no-audit", "--no-fund"], cwd=RM)

    shutil.rmtree(JOB, ignore_errors=True)
    os.makedirs(os.path.join(JOB, "sfx"))
    shutil.copy(base, os.path.join(JOB, "base.mp4"))
    shutil.copy(os.path.join(ROOT, "fonts", "HindSiliguri-Bold.ttf"), JOB)  # one copy of the font in the repo
    for n in sounds:
        shutil.copy(os.path.join(SFX_DIR, f"{n}.ogg"), os.path.join(JOB, "sfx", f"{n}.ogg"))
    w, h = size(base)
    props = {"video": "_job/base.mp4", "durationSec": round(dur, 3), "width": w, "height": h, "lang": plan.get("lang", "bn"),
             "events": plan.get("events", []), "sfx": plan.get("sfx", [])}
    props_path = os.path.join(JOB, "props.json")
    json.dump(props, open(props_path, "w", encoding="utf-8"), ensure_ascii=False)

    common = [f"--props={props_path}", "--log=error"]
    b = browser()
    if b:
        common.append(f"--browser-executable={b}")
    try:
        if stills is not None:
            os.makedirs(out, exist_ok=True)
            for t in stills:
                png = os.path.join(out, f"still_{t:06.2f}.png")
                run(["npx", "remotion", "still", "MotionLayer", png, f"--frame={int(round(t * 30))}"] + common, cwd=RM)
                print(png)
        else:
            os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
            run(["npx", "remotion", "render", "MotionLayer", out, "--crf=20"] + common, cwd=RM)
            got = duration(out)
            if abs(got - dur) > 0.5:
                fail(f"output is {got:.1f}s but the cartoon reel is {dur:.1f}s")
            print(f"OK {out}  {got:.2f}s")
    finally:
        shutil.rmtree(JOB, ignore_errors=True)


if __name__ == "__main__":
    main()
