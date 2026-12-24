#!/usr/bin/env python3
"""Flat 2D cartoon "story-lesson" reel renderer — 100% free (Python + rsvg-convert + ffmpeg + edge-tts).

Usage:  python3 tools/cartoon_reel.py cartoon.json videos/<date>-<slug>.mp4 [--frames 0,50,120 sheet.png]

The owner's chosen house style (2 Dec 2026): bold outlined flat vector characters in a warm Bengali
home, character name tags, dialogue bubbles with red key words, big headline at the top,
word-by-word yellow captions, lip-synced mouths, pop-in props, slow camera push-in.
Our own original characters only (never copy another channel's mascots).

See examples/cartoon_project.json for a full example and references/cartoon-style.md for the spec.
"""
import hashlib, json, math, os, re, subprocess, sys, shutil, asyncio, ssl
from multiprocessing import Pool
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, FPS, SR = 1080, 1920, 24, 24000
FLOOR = 1300
OL, SW = "#2B2B2B", 8
CACHE = "/tmp/cartoon_tts_cache"

# ------------------------------------------------------------------ fonts
def install_fonts():
    d = os.path.expanduser("~/.fonts"); os.makedirs(d, exist_ok=True)
    changed = False
    for f in os.listdir(os.path.join(ROOT, "fonts")):
        if f.endswith(".ttf") and not os.path.exists(os.path.join(d, f)):
            shutil.copy(os.path.join(ROOT, "fonts", f), d); changed = True
    if changed:
        subprocess.run(["fc-cache", "-f"], capture_output=True)

# ------------------------------------------------------------------ TTS
def _tts(text, voice, rate, pitch, out):
    ca = "/root/.ccr/ca-bundle.crt"
    if os.path.exists(ca):
        orig = ssl.create_default_context
        def ctx(*a, **k):
            c = orig(*a, **k); c.load_verify_locations(ca); return c
        ssl.create_default_context = ctx
    import edge_tts
    async def go():
        words = []
        com = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary",
                                  proxy=os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy"))  # cloud sessions reach the TTS host only via the proxy
        with open(out, "wb") as f:
            async for ch in com.stream():
                if ch["type"] == "audio":
                    f.write(ch["data"])
                elif ch["type"] == "WordBoundary":
                    s = ch["offset"] / 1e7
                    words.append({"start": s, "end": s + ch["duration"] / 1e7, "text": ch["text"]})
        json.dump(words, open(out + ".json", "w"), ensure_ascii=False)
    for attempt in range(3):
        try:
            asyncio.run(go()); return
        except Exception as e:  # network hiccup
            err = e
    raise SystemExit(f"TTS failed: {err}")

def pcm(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"])
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def sentence_split(text):
    return [s.strip() for s in re.split(r"(?<=[।!?])\s+", text.strip()) if s.strip()]

def fetch_premade(spec):
    """Download ElevenLabs (or any) pre-made line audio given as line["audio"] = {"url", "words"}.
    All-or-nothing: if any line can't be fetched, every line falls back to the free edge-tts voice
    (mixing two voice engines in one reel sounds wrong). Returns {(si, li): (pcm, words)} or {}."""
    out = {}
    for si, sc in enumerate(spec["scenes"]):
        for li, ln in enumerate(sc.get("lines", [])):
            au = ln.get("audio")
            if not au:
                continue
            if not isinstance(au, dict) or not au.get("url") or not au.get("words"):
                print("WARN premade audio missing url/words -> free voice for whole reel"); return {}
            f = os.path.join(CACHE, "el_" + hashlib.md5(au["url"].split("?")[0].encode()).hexdigest() + ".mp3")
            if not os.path.exists(f) or os.path.getsize(f) < 1000:
                r = subprocess.run(["curl", "-sSfL", "--max-time", "60", "-o", f, au["url"]], capture_output=True, text=True)
                if r.returncode or not os.path.exists(f) or os.path.getsize(f) < 1000:
                    print(f"WARN cannot download premade audio ({r.stderr.strip()[:120]}) -> free voice for whole reel")
                    return {}
            out[(si, li)] = (pcm(f), [w for w in au["words"] if w.get("type", "word") == "word"])
    return out

def line_rhythm(spec, sc, ln, li):
    """Owner 3 Dec: talk with chhondo (rhythm) - not one flat speed. Returns (tempo multiplier, pause_before s, pause_after s).
    Spec can override per line: "pace": "fast"|"normal"|"slow"|<number>, "pause_before", "pause_after"; per scene "twist": true."""
    txt = ln.get("text", ""); who = ln.get("who", "narrator")
    moods = {c.get("mood") for c in ln.get("set", {}).values()} | ({c.get("mood") for c in sc.get("chars", [])} if li == 0 else set())
    lines = sc.get("lines", [])
    tl = next((i for i, l in enumerate(lines) if "মোড়" in l.get("text", "")), 0)   # the twist line
    is_twist = bool(sc.get("twist")) and li == tl
    pace = ln.get("pace")
    if pace is None:
        nw = len(txt.split()); first = txt.split()[0] if nw else ""
        if "[whisper" in txt or "…" in txt[:4]:
            pace = "slow"
        elif is_twist:
            pace = "slow"                                   # let the twist land
        elif "[shout" in txt or moods & {"shock", "angry"} or (who != "narrator" and txt.rstrip().endswith("!") and nw <= 8):
            pace = "fast"                                   # panic / excitement: quicker
        elif first.strip(",") in ("কিন্তু", "অথচ", "হঠাৎ", "তারপর…", "তখনই"):
            pace = "slow"                                   # suspense turn
        elif "মনে রেখো" in txt or "আসল" in first:
            pace = 0.93                                     # the lesson: calm, clear
        elif any(k in txt for k in ("কমেন্ট", "ফলো", "পাঠাও", "শেয়ার")):
            pace = 1.03                                     # CTA: light and quick
        elif who == "narrator" and nw > 10:
            pace = 0.96                                     # explaining: a touch slower
        else:
            pace = "normal"
    mult = {"fast": 1.08, "normal": 1.0, "slow": 0.9}.get(pace, pace) if not isinstance(pace, (int, float)) else float(pace)
    pb = ln.get("pause_before", 0.7 if is_twist else (0.4 if pace == "slow" else 0.0))
    end = txt.rstrip()[-1:] if txt.strip() else ""
    pa = ln.get("pause_after", 0.5 if end == "?" else (0.15 if (pace == "fast" and end == "!") else None))
    return float(mult), float(pb), pa

def build_audio(spec):
    """Returns (audio float32 array, scene_ranges, sentences) with global timings."""
    os.makedirs(CACHE, exist_ok=True)
    cast = spec["cast"]
    # owner 3 Dec: earlier reels were rushed -> tell it like a story: natural speed, real breathing pauses
    rate = spec.get("rate", "+8%")
    speed = float(spec.get("premade_speed", 1.0))   # ElevenLabs tempo; keep 1.0-1.05 (never above 1.08)
    pace = float(spec.get("pause_scale", 1.0))      # >1 = longer pauses
    gap_s, gap_l, gap_sc = 0.28 * pace, 0.5 * pace, 0.75 * pace   # sentence / speaker change / scene change
    premade = fetch_premade(spec)
    spec["_voice_engine"] = "elevenlabs" if premade else "edge-tts"
    pieces, t = [], 0.2
    pieces.append(np.zeros(int(SR * t), np.float32))
    scenes, sents = [], []

    def add_clip(clip, words, who, si, li):
        nonlocal t
        ws = [{"s": t + w["start"], "e": t + w["end"], "t": w["text"]} for w in words]
        sents.append({"who": who, "scene": si, "line": li, "s": t, "e": t + len(clip) / SR, "words": ws})
        pieces.append(clip); t += len(clip) / SR
        pieces.append(np.zeros(int(SR * gap_s), np.float32)); t += gap_s

    for si, sc in enumerate(spec["scenes"]):
        s_start = t
        for li, ln in enumerate(sc.get("lines", [])):
            who = ln.get("who", "narrator")
            v = cast.get(who, {})
            mult, pb, pa = line_rhythm(spec, sc, ln, li)
            if pb:
                pieces.append(np.zeros(int(SR * pb), np.float32)); t += pb
            lspeed = speed * mult
            if (si, li) in premade:
                a, words = premade[(si, li)]
                a0 = max(0, int((words[0]["start"] - 0.04) * SR)); a1 = min(len(a), int((words[-1]["end"] + 0.12) * SR))
                off = words[0]["start"] - 0.04
                clip = a[a0:a1]
                if abs(lspeed - 1) > 0.01:
                    tmp = os.path.join(CACHE, "sp.wav"); tmp2 = os.path.join(CACHE, "sp2.wav")
                    import wave
                    with wave.open(tmp, "wb") as w:
                        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
                        w.writeframes((np.clip(clip, -1, 1) * 32767).astype(np.int16).tobytes())
                    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-filter:a", f"atempo={lspeed:.3f}", tmp2], check=True)
                    clip = pcm(tmp2)
                ws = [{"start": (w["start"] - off) / lspeed, "end": (w["end"] - off) / lspeed, "text": w["text"]} for w in words]
                # split captions into sentences at ।!? but keep the audio as one piece
                chunk, c0 = [], 0.0
                groups = []
                for w in ws:
                    chunk.append(w)
                    if w["text"][-1:] in "।!?":
                        groups.append(chunk); chunk = []
                if chunk:
                    groups.append(chunk)
                for gi, g in enumerate(groups):
                    gs = max(0, g[0]["start"] - 0.02)
                    ge = groups[gi + 1][0]["start"] - 0.02 if gi + 1 < len(groups) else len(clip) / SR
                    part = clip[int(gs * SR):int(ge * SR)]
                    add_clip(part, [{"start": w["start"] - gs, "end": w["end"] - gs, "text": w["text"]} for w in g], who, si, li)
                    if gi + 1 == len(groups):
                        t -= gap_s; pieces.pop()       # line gap added below
                pieces.append(np.zeros(int(SR * gap_s), np.float32)); t += gap_s
            else:
                voice = v.get("voice", spec.get("voice", "bn-IN-BashkarNeural"))
                pitch = v.get("pitch", "+0Hz")
                try:
                    base = int(str(rate).replace("%", ""))
                except ValueError:
                    base = 8
                lrate = f"{round((1 + base / 100) * mult * 100 - 100):+d}%"
                for s in sentence_split(ln["text"]):
                    key = hashlib.md5(f"{s}|{voice}|{lrate}|{pitch}".encode()).hexdigest()
                    f = os.path.join(CACHE, key + ".mp3")
                    if not os.path.exists(f + ".json"):
                        _tts(s, voice, lrate, pitch, f)
                    words = json.load(open(f + ".json"))
                    a = pcm(f)
                    if words:
                        a0 = max(0, int((words[0]["start"] - 0.04) * SR)); a1 = min(len(a), int((words[-1]["end"] + 0.12) * SR))
                        off = words[0]["start"] - 0.04
                    else:
                        a0, a1, off = 0, len(a), 0
                    toks = s.split()
                    disp = toks if len(toks) == len(words) else [w["text"] for w in words]
                    if disp and len(toks) != len(words):
                        disp[-1] += s[-1] if s[-1] in "।!?" else ""
                    add_clip(a[a0:a1], [{"start": w["start"] - off, "end": w["end"] - off, "text": d} for w, d in zip(words, disp)], who, si, li)
            extra = (pa if pa is not None else gap_l) - gap_s
            if extra > 0:
                pieces.append(np.zeros(int(SR * extra), np.float32)); t += extra
            elif extra < 0:
                cut = min(int(SR * -extra), len(pieces[-1])); pieces[-1] = pieces[-1][:len(pieces[-1]) - cut]; t -= cut / SR
        hold = float(sc.get("hold", 0))
        if hold:
            pieces.append(np.zeros(int(SR * hold), np.float32)); t += hold
        pieces.append(np.zeros(int(SR * gap_sc), np.float32)); t += gap_sc
        scenes.append((s_start if si else 0.0, t))
    pieces.append(np.zeros(int(SR * 0.5), np.float32)); t += 0.5
    scenes[-1] = (scenes[-1][0], t)
    print(f"voice engine: {spec['_voice_engine']}")
    return np.concatenate(pieces), scenes, sents

# ------------------------------------------------------------------ helpers
def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease_out(x):
    x = clamp(x); return 1 - (1 - x) ** 3

def ease_io(x):
    x = clamp(x); return x * x * (3 - 2 * x)

def back(x):
    x = clamp(x); c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def txt(x, y, s, size, fill="#fff", stroke=OL, sw=12, anchor="middle", font="Hind Siliguri", extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke"' if stroke else ""
    return (f'<text xml:space="preserve" x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-weight="700" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}"{st} {extra}>{esc(s)}</text>')

def pop(cx, cy, k, inner):
    return f'<g transform="translate({cx:.1f},{cy:.1f}) scale({k:.3f}) translate({-cx:.1f},{-cy:.1f})">{inner}</g>'

# ------------------------------------------------------------------ character styles
TYPES = {
    "dad":     dict(skin="#E9B98F", hair="bald_grey", glasses=True, moustache="#9E9E9E", top="sweater", top_c="#9C5B2E", bottom="dhoti", bottom_c="#F3EBD3"),
    "son":     dict(skin="#E0A878", hair="short_black", top="tshirt", top_c="#2E86DE", bottom="jeans", bottom_c="#34558B"),
    "mom":     dict(skin="#E8AE84", hair="bun_black", bindi=True, female=True, top="saree", top_c="#E8505B", border_c="#FFC93C", bottom="saree", bottom_c="#E8505B"),
    "daughter":dict(skin="#E6AC80", hair="long_black", female=True, bindi=False, top="kurti", top_c="#8E5BD0", bottom="pants", bottom_c="#F2E6FF"),
    "uncle":   dict(skin="#D79E72", hair="short_grey", moustache="#3A3A3A", top="shirt", top_c="#3BAA6E", bottom="pants", bottom_c="#5A5A5A"),
    "grandpa": dict(skin="#E2AE85", hair="bald_grey", glasses=True, moustache="#F2F2F2", top="shirt", top_c="#F5F1E6", bottom="dhoti", bottom_c="#F5F1E6"),
    "grandma": dict(skin="#E4B48E", hair="bun_grey", glasses=True, female=True, bindi=False, top="saree", top_c="#F5F1E6", border_c="#C62828", bottom="saree", bottom_c="#F5F1E6"),
    "man":     dict(skin="#D9A273", hair="short_black", moustache="#2B2B2B", top="shirt", top_c="#F39C12", bottom="pants", bottom_c="#4A4A6A"),
    "woman":   dict(skin="#E2A87C", hair="long_black", female=True, bindi=True, top="kurti", top_c="#16A085", bottom="pants", bottom_c="#F7F1E3"),
}

def style_of(c):
    st = dict(TYPES.get(c.get("type", "man"), TYPES["man"]))
    st.update({k: v for k, v in c.items() if k in ("skin", "hair", "glasses", "moustache", "top", "top_c", "bottom", "bottom_c", "border_c", "bindi", "wear")})
    return st

def hair_back(st):
    h = st["hair"]
    col = "#9E9E9E" if "grey" in h else "#1F1F1F"
    if h.startswith("bun"):
        return f'<circle cx="0" cy="-112" r="46" fill="{col}" stroke="{OL}" stroke-width="6"/>'
    if h == "long_black":
        # two side locks with a gap under the chin (one wide shape under the face looked like a BEARD — checker 18 Dec)
        return (f'<path d="M-118,-20 Q-134,150 -96,200 L-58,200 Q-76,120 -84,40 Z" fill="{col}" stroke="{OL}" stroke-width="6"/>'
                f'<path d="M118,-20 Q134,150 96,200 L58,200 Q76,120 84,40 Z" fill="{col}" stroke="{OL}" stroke-width="6"/>')
    return ""

def hair_front(st):
    h = st["hair"]
    if h == "bald_grey":
        return ('<path d="M-112,-20 Q-118,-95 -60,-100 Q-95,-60 -96,-5 Z" fill="#B0B0B0" stroke="#2B2B2B" stroke-width="5"/>'
                '<path d="M112,-20 Q118,-95 60,-100 Q95,-60 96,-5 Z" fill="#B0B0B0" stroke="#2B2B2B" stroke-width="5"/>')
    col = "#9E9E9E" if "grey" in h else "#1F1F1F"
    if h.startswith("short"):
        return (f'<path d="M-108,5 Q-118,-120 0,-118 Q118,-120 108,5 Q90,-50 40,-62 Q10,-40 -30,-60 Q-80,-55 -108,5 Z" '
                f'fill="{col}" stroke="{OL}" stroke-width="6"/>')
    # bun / long: smooth cap with middle parting
    return (f'<path d="M-110,10 Q-120,-118 0,-112 Q120,-118 110,10 Q100,-58 6,-66 L0,-50 L-6,-66 Q-100,-58 -110,10 Z" '
            f'fill="{col}" stroke="{OL}" stroke-width="6"/>')

BROWS = {
    "smile": ((-62, -42, -40, -50, -18, -42), (18, -42, 40, -50, 62, -42)),
    "neutral": ((-62, -44, -40, -48, -18, -44), (18, -44, 40, -48, 62, -44)),
    "worry": ((-64, -36, -42, -44, -18, -54), (18, -54, 42, -44, 64, -36)),
    "sad": ((-64, -34, -42, -42, -18, -52), (18, -52, 42, -42, 64, -34)),
    "angry": ((-64, -56, -42, -48, -18, -36), (18, -36, 42, -48, 64, -56)),
    "shock": ((-64, -58, -42, -72, -18, -60), (18, -60, 42, -72, 64, -58)),
    "happy": ((-62, -46, -40, -56, -18, -46), (18, -46, 40, -56, 62, -46)),
}

def mouth(o, mood, w=46):
    if o >= 0.08:
        ry = 8 + o * 24
        return (f'<ellipse cx="0" cy="{ry*0.5:.1f}" rx="{w*0.5}" ry="{ry:.1f}" fill="#7A1F2B" stroke="{OL}" stroke-width="6"/>'
                f'<ellipse cx="0" cy="{ry*1.02:.1f}" rx="{w*0.3}" ry="{ry*0.4:.1f}" fill="#E8707A"/>')
    if mood in ("smile", "happy"):
        if mood == "happy":
            return f'<path d="M{-w/2},-4 Q0,34 {w/2},-4 Z" fill="#7A1F2B" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
        return f'<path d="M{-w/2},0 Q0,22 {w/2},0" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
    if mood in ("worry", "sad"):
        return f'<path d="M{-w/2},10 Q0,-8 {w/2},10" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
    if mood == "shock":
        return f'<ellipse cx="0" cy="8" rx="15" ry="20" fill="#7A1F2B" stroke="{OL}" stroke-width="6"/>'
    if mood == "angry":
        return f'<path d="M{-w/2},6 Q0,-4 {w/2},6" fill="none" stroke="{OL}" stroke-width="8" stroke-linecap="round"/>'
    return f'<path d="M{-w/2},2 L{w/2},2" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'

def cap_svg(c="#8E2430", c2="#F2C14E"):
    """Bengali winter monkey cap: covers head, ears and chin, face stays open."""
    return (f'<path fill-rule="evenodd" d="M-126,20 Q-136,-132 0,-134 Q136,-132 126,20 Q122,128 0,138 Q-122,128 -126,20 Z '
            f'M-84,14 Q-84,-66 0,-68 Q84,-66 84,14 Q80,96 0,98 Q-80,96 -84,14 Z" fill="{c}" stroke="{OL}" stroke-width="{SW}"/>'
            f'<path d="M-114,-58 Q0,-116 114,-58" fill="none" stroke="{c2}" stroke-width="16"/>'
            f'<circle cx="0" cy="-142" r="30" fill="{c2}" stroke="{OL}" stroke-width="7"/>')

def santa_hat():
    return (f'<path d="M-112,-44 Q-96,-196 44,-206 Q136,-196 168,-92 Q116,-140 84,-126 Q112,-92 112,-44 Z" fill="#D32F2F" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<rect x="-130" y="-78" width="260" height="52" rx="26" fill="#FFFFFF" stroke="{OL}" stroke-width="{SW}"/><circle cx="170" cy="-84" r="32" fill="#FFFFFF" stroke="{OL}" stroke-width="{SW}"/>')

BEARD = (f'<path fill-rule="evenodd" d="M-112,6 Q-128,120 -84,150 Q-72,196 -30,182 Q0,218 34,182 Q78,194 88,148 Q128,118 112,6 Q86,44 60,34 Q0,18 -60,34 Q-86,44 -112,6 Z" fill="#FFFFFF" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')

def head(st, mood="smile", talk=0.0, look=(0, 0), blink=False, sleep=False, t=0.0):
    """Head centred at (0,0), radius 105."""
    skin = st["skin"]
    fx, fy = look[0] * 12, look[1] * 8   # turn the face toward what they look at
    g = [hair_back(st),
         f'<circle cx="-104" cy="8" r="25" fill="{skin}" stroke="{OL}" stroke-width="6"/>',
         f'<circle cx="104" cy="8" r="25" fill="{skin}" stroke="{OL}" stroke-width="6"/>']
    if st.get("female"):
        g.append('<circle cx="-104" cy="40" r="9" fill="#F2C14E" stroke="#2B2B2B" stroke-width="3"/>'
                 '<circle cx="104" cy="40" r="9" fill="#F2C14E" stroke="#2B2B2B" stroke-width="3"/>')
    g.append(f'<circle cx="0" cy="0" r="108" fill="{skin}" stroke="{OL}" stroke-width="{SW}"/>')
    g.append(hair_front(st))
    if "beard" in (st.get("wear") or []):
        g.append(BEARD)
    g.append(f'<g transform="translate({fx:.1f},{fy:.1f})">')
    if sleep:
        for d in (-1, 1):
            g.append(f'<path d="M{d*40-14},0 Q{d*40},10 {d*40+14},0" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>')
    elif mood == "shock" and not blink:
        for d in (-1, 1):
            g.append(f'<ellipse cx="{d*40}" cy="-4" rx="20" ry="24" fill="#fff" stroke="{OL}" stroke-width="5"/>'
                     f'<circle cx="{d*40 + look[0]*4:.1f}" cy="{-2 + look[1]*4:.1f}" r="9" fill="{OL}"/>')
    else:
        ry = 2 if blink else 16
        for d in (-1, 1):
            g.append(f'<ellipse cx="{d*40 + look[0]*5:.1f}" cy="{-4 + look[1]*5:.1f}" rx="12.5" ry="{ry}" fill="{OL}"/>')
            if not blink:
                g.append(f'<circle cx="{d*40 + look[0]*5 + 4:.1f}" cy="{-9 + look[1]*5:.1f}" r="4" fill="#fff"/>')
    if st.get("glasses"):
        g.append(f'<circle cx="-40" cy="-4" r="33" fill="none" stroke="{OL}" stroke-width="6"/>'
                 f'<circle cx="40" cy="-4" r="33" fill="none" stroke="{OL}" stroke-width="6"/>'
                 f'<line x1="-8" y1="-8" x2="8" y2="-8" stroke="{OL}" stroke-width="6"/>')
    bcol = "#8F8F8F" if "grey" in st["hair"] else OL
    for b in BROWS.get("neutral" if sleep else mood, BROWS["neutral"]):
        g.append(f'<path d="M{b[0]},{b[1]} Q{b[2]},{b[3]} {b[4]},{b[5]}" fill="none" stroke="{bcol}" stroke-width="9" stroke-linecap="round"/>')
    if st.get("bindi"):
        g.append('<circle cx="0" cy="-62" r="8" fill="#D32F2F"/>')
    g.append('<circle cx="-70" cy="40" r="16" fill="#F28B82" opacity="0.55"/><circle cx="70" cy="40" r="16" fill="#F28B82" opacity="0.55"/>')
    g.append(f'<path d="M0,10 Q10,28 0,34" fill="none" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    g.append(f'<g transform="translate(0,60)">{mouth(0 if sleep else talk, mood)}</g>')
    if st.get("moustache"):
        m = st["moustache"]
        g.append(f'<path d="M-56,50 Q-30,28 0,42 Q30,28 56,50 Q30,58 0,50 Q-30,58 -56,50 Z" fill="{m}" stroke="{OL}" stroke-width="5"/>')
    if mood in ("worry", "shock") and not sleep:
        g.append('<path d="M86,-50 Q100,-26 86,-18 Q72,-26 86,-50 Z" fill="#7FD3F7" stroke="#2B2B2B" stroke-width="4"/>')
    if mood == "sad" and not sleep:
        yy = 20 + (t * 60) % 60
        g.append(f'<path d="M-40,{yy-14:.1f} Q-30,{yy+4:.1f} -40,{yy+10:.1f} Q-50,{yy+4:.1f} -40,{yy-14:.1f} Z" fill="#7FD3F7" stroke="#2B2B2B" stroke-width="3"/>')
    g.append("</g>")
    if "cap" in (st.get("wear") or []):
        g.append(cap_svg())
    if "santa" in (st.get("wear") or []):
        g.append(santa_hat())
    return "".join(g)

def arm(x0, y0, ang, color, skin, length=230):
    return (f'<g transform="rotate({ang:.1f},{x0},{y0})"><rect x="{x0-26}" y="{y0-10}" width="52" height="{length}" rx="26" '
            f'fill="{color}" stroke="{OL}" stroke-width="{SW}"/>'
            f'<circle cx="{x0}" cy="{y0+length-10}" r="28" fill="{skin}" stroke="{OL}" stroke-width="6"/></g>')

def body_parts(st, pose, armmode, t, run, hold_phone_glow):
    """Returns (behind, legs, torso, front_arms) svg in local coords (feet at y=0)."""
    skin, top, topc, bot, botc = st["skin"], st["top"], st["top_c"], st["bottom"], st["bottom_c"]
    behind, legs, torso, front = [], [], [], []
    dy = 60 if pose == "sit" else 0
    if pose == "sit":
        behind.append(f'<rect x="-165" y="-560" width="330" height="360" rx="22" fill="#9A6234" stroke="{OL}" stroke-width="{SW}"/>'
                      f'<rect x="-120" y="-520" width="240" height="270" rx="14" fill="#B5773F"/>'
                      f'<rect x="-175" y="-250" width="30" height="250" fill="#8A5A34" stroke="{OL}" stroke-width="6"/>'
                      f'<rect x="145" y="-250" width="30" height="250" fill="#8A5A34" stroke="{OL}" stroke-width="6"/>'
                      f'<rect x="-190" y="-270" width="380" height="50" rx="12" fill="#A86B37" stroke="{OL}" stroke-width="{SW}"/>')
        legs.append(f'<rect x="-110" y="-290" width="220" height="90" rx="40" fill="{botc}" stroke="{OL}" stroke-width="{SW}"/>')
        for lx in (-95, 20):
            legs.append(f'<rect x="{lx}" y="-230" width="75" height="215" rx="30" fill="{botc}" stroke="{OL}" stroke-width="{SW}"/>')
        for fx in (-62, 62):
            legs.append(f'<ellipse cx="{fx}" cy="-10" rx="55" ry="22" fill="#6B3E1F" stroke="{OL}" stroke-width="6"/>')
    else:
        sw = math.sin(t * 14) * 25 * run
        if bot == "saree":
            legs.append(f'<path d="M-100,-300 L100,-300 L150,-12 L-150,-12 Z" fill="{botc}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                        f'<path d="M-146,-40 L146,-40 L150,-12 L-150,-12 Z" fill="{st.get("border_c", "#FFC93C")}" stroke="{OL}" stroke-width="5"/>'
                        f'<ellipse cx="-50" cy="-6" rx="40" ry="16" fill="#8D5524" stroke="{OL}" stroke-width="5"/>'
                        f'<ellipse cx="50" cy="-6" rx="40" ry="16" fill="#8D5524" stroke="{OL}" stroke-width="5"/>')
        else:
            shoe = "#FFFFFF" if bot == "jeans" else "#6B3E1F"
            for d, s in ((-1, sw), (1, -sw)):
                lx = -62 if d < 0 else 4
                legs.append(f'<g transform="rotate({s:.1f},{d*30},-280)"><rect x="{lx}" y="-290" width="58" height="270" rx="26" fill="{botc}" stroke="{OL}" stroke-width="{SW}"/>'
                            f'<ellipse cx="{d*38}" cy="-15" rx="48" ry="22" fill="{shoe}" stroke="{OL}" stroke-width="6"/></g>')
    # torso
    breath = 1 + 0.012 * math.sin(t * 2.4)
    torso.append(f'<g transform="translate(0,{-270+dy}) scale(1,{breath:.4f}) translate(0,{270-dy})">')
    torso.append(f'<rect x="-120" y="{-590+dy}" width="240" height="{320}" rx="62" fill="{topc}" stroke="{OL}" stroke-width="{SW}"/>')
    if top == "sweater":
        torso.append(f'<path d="M-45,{-588+dy} L0,{-520+dy} L45,{-588+dy} Z" fill="#FFFFFF" stroke="{OL}" stroke-width="6"/>')
        for yy in (-440, -380, -320):
            torso.append(f'<line x1="-100" y1="{yy+dy}" x2="100" y2="{yy+dy}" stroke="#000" stroke-opacity="0.15" stroke-width="7"/>')
    elif top == "tshirt":
        torso.append(f'<path d="M-40,{-588+dy} Q0,{-548+dy} 40,{-588+dy}" fill="none" stroke="{OL}" stroke-width="6"/>'
                     f'<rect x="-70" y="{-470+dy}" width="140" height="18" rx="9" fill="#FFFFFF" opacity="0.8"/>')
    elif top == "shirt":
        torso.append(f'<path d="M-50,{-590+dy} L0,{-540+dy} L50,{-590+dy} L30,{-600+dy} L0,{-570+dy} L-30,{-600+dy} Z" fill="#FFFFFF" stroke="{OL}" stroke-width="5"/>'
                     f'<line x1="0" y1="{-545+dy}" x2="0" y2="{-280+dy}" stroke="{OL}" stroke-width="5"/>'
                     + "".join(f'<circle cx="12" cy="{yy+dy}" r="6" fill="#fff" stroke="{OL}" stroke-width="3"/>' for yy in (-500, -440, -380, -320)))
    elif top == "kurti":
        torso.append(f'<path d="M-30,{-588+dy} L0,{-540+dy} L30,{-588+dy}" fill="none" stroke="{OL}" stroke-width="6"/>'
                     f'<path d="M-118,{-330+dy} Q0,{-300+dy} 118,{-330+dy}" fill="none" stroke="#FFFFFF" stroke-width="10" opacity="0.7"/>')
    elif top == "saree":
        torso.append(f'<path d="M-120,{-560+dy} L60,{-580+dy} L120,{-300+dy} L60,{-280+dy} Z" fill="{st.get("border_c","#FFC93C")}" opacity="0.95" stroke="{OL}" stroke-width="5"/>'
                     f'<path d="M-105,{-560+dy} L50,{-578+dy} L105,{-305+dy} L65,{-292+dy} Z" fill="{topc}"/>')
    torso.append("</g>")
    # neck
    torso.append(f'<rect x="-28" y="{-650+dy}" width="56" height="70" fill="{skin}" stroke="{OL}" stroke-width="6"/>')
    # arms
    sx, sy = 95, -545 + dy
    armc = topc if top != "tshirt" else topc
    if armmode == "phone":
        py = -430 + dy
        for d in (-1, 1):
            p = f"M{d*120},{-540+dy} Q{d*175},{-430+dy} {d*55},{py+10}"
            front.append(f'<path d="{p}" fill="none" stroke="{OL}" stroke-width="64" stroke-linecap="round"/>'
                         f'<path d="{p}" fill="none" stroke="{armc}" stroke-width="48" stroke-linecap="round"/>')
        front.append(f'<rect x="-42" y="{py-95}" width="84" height="140" rx="14" fill="#263238" stroke="{OL}" stroke-width="6"/>'
                     f'<rect x="-32" y="{py-84}" width="64" height="112" rx="6" fill="{"#B9F6CA" if hold_phone_glow else "#80DEEA"}"/>'
                     f'<circle cx="-50" cy="{py+15}" r="26" fill="{skin}" stroke="{OL}" stroke-width="6"/>'
                     f'<circle cx="50" cy="{py+15}" r="26" fill="{skin}" stroke="{OL}" stroke-width="6"/>'
                     f'<circle cx="{18 - 8*hold_phone_glow}" cy="{py-30 + 6*hold_phone_glow}" r="15" fill="{skin}" stroke="{OL}" stroke-width="5"/>')
    else:
        sw = math.sin(t * 14) * 25 * run
        if armmode == "point":       # viewer-left arm reaches out
            left, right = 112 + math.sin(t * 6) * 4, -15 - sw * 0.6
        elif armmode == "up":
            left, right = 150 + math.sin(t * 9) * 6, -150 - math.sin(t * 9) * 6
        elif armmode == "wave":
            left, right = 150 + math.sin(t * 10) * 18, -15
        elif armmode == "explain":
            left, right = 60 + math.sin(t * 4) * 12, -15
        else:
            left, right = 15 + sw * 0.6, -15 - sw * 0.6
        if isinstance(armmode, (list, tuple)):      # exact angles: [viewer-left arm, viewer-right arm]
            left, right = armmode[0] + math.sin(t * 5) * 3, armmode[1]
        torso.insert(0, arm(sx, sy, right, armc, skin))
        front.append(arm(-sx, sy, left, armc, skin))
        if st.get("hold"):                          # anything in the hand: svg drawn upright around (0,0)
            a = math.radians(left)
            front.append(f'<g transform="translate({-sx - 222 * math.sin(a):.1f},{sy + 222 * math.cos(a):.1f})">{st["hold"]}</g>')
    if "coat" in (st.get("wear") or []):        # santa coat: white front strip, black belt with a gold buckle
        front.insert(0, f'<rect x="-22" y="{-560+dy}" width="44" height="280" fill="#fff" stroke="{OL}" stroke-width="5"/><rect x="-119" y="{-372+dy}" width="238" height="42" fill="#2B2B2B"/>'
                        f'<rect x="-34" y="{-382+dy}" width="68" height="62" rx="10" fill="#FFD23F" stroke="{OL}" stroke-width="7"/><rect x="-114" y="{-304+dy}" width="228" height="34" rx="17" fill="#fff" stroke="{OL}" stroke-width="6"/>')
    if "muffler" in (st.get("wear") or []):
        front.append(f'<path d="M-92,{-612+dy} Q0,{-560+dy} 92,{-612+dy} L88,{-560+dy} Q0,{-506+dy} -88,{-560+dy} Z" fill="#E08E2B" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                     f'<path d="M20,{-548+dy} L76,{-556+dy} L92,{-400+dy} L38,{-392+dy} Z" fill="#E08E2B" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    return behind, legs, torso, front

def person(c, st, t, x, sc, pose, mood, armmode, talk, look, face, run, hop, glow, tilt):
    flip = -1 if face == "right" else 1
    lx = look[0] * flip
    behind, legs, torso, front = body_parts(st, pose, armmode, t, run, glow)
    dy = 60 if pose == "sit" else 0
    bob = abs(math.sin(t * 14)) * 18 * run + hop
    blink = ((t + (sum(map(ord, c.get("id", ""))) % 7) * 0.37) % 3.4) < 0.12
    hd = head(st, mood, talk, (lx, look[1]), blink, t=t)
    hy = -735 + dy
    return (f'<g transform="translate({x:.1f},{FLOOR}) scale({sc * flip:.3f},{sc:.3f})">'
            f'<ellipse cx="0" cy="8" rx="{200 if pose == "sit" else 130}" ry="20" fill="#000" opacity="0.15"/>'
            f'<g transform="translate(0,{-bob:.1f}) rotate({-8 * run:.1f})">'
            + "".join(behind) + "".join(legs) + "".join(torso)
            + f'<g transform="translate(0,{hy}) rotate({tilt:.2f})">{hd}</g>'
            + "".join(front) + "</g></g>")

def sleeper(c, st, t, x, sc):
    """Person asleep in bed under a quilt."""
    zz = "".join(txt(-150 + i * 55, -470 - ((t * 40 + i * 30) % 90), "z", 60 + i * 12, "#FFFFFF", OL, 8, font="DejaVu Sans")
                 for i in range(3))
    return (f'<g transform="translate({x:.1f},{FLOOR}) scale({sc:.3f})">'
            f'<rect x="-360" y="-330" width="40" height="330" rx="10" fill="#7A4A26" stroke="{OL}" stroke-width="{SW}"/>'
            f'<rect x="-340" y="-200" width="680" height="120" rx="16" fill="#8A5A34" stroke="{OL}" stroke-width="{SW}"/>'
            f'<rect x="-330" y="-80" width="30" height="80" fill="#6B3E1F"/><rect x="300" y="-80" width="30" height="80" fill="#6B3E1F"/>'
            f'<rect x="-320" y="-240" width="640" height="60" rx="20" fill="#FFFFFF" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="-220" cy="-260" rx="100" ry="45" fill="#FFF8E7" stroke="{OL}" stroke-width="6"/>'
            f'<g transform="translate(-200,-330) rotate(-12) scale(0.8)">{head(st, "neutral", 0, (0, 0), False, True, t)}</g>'
            f'<path d="M-130,-{300 + 6*math.sin(t*2):.1f} Q120,-{360 + 6*math.sin(t*2):.1f} 330,-300 L330,-200 L-130,-200 Z" fill="#5C6BC0" stroke="{OL}" stroke-width="{SW}"/>'
            + "".join(f'<circle cx="{-60 + i*90}" cy="-245" r="14" fill="#FFFFFF" opacity="0.5"/>' for i in range(5))
            + zz + "</g>")

# ------------------------------------------------------------------ backgrounds
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")

def burst(c1, c2, t, cx=540, cy=860):
    """Turning sun-ray background (motion-graphic shots and close-ups): bg "burst:#c1:#c2"."""
    s = [f'<rect width="{W}" height="{H}" fill="{c1}"/>']
    for i in range(12):
        a = math.radians(i * 30 + t * 14)
        b = a + math.radians(15)
        s.append(f'<path d="M{cx},{cy} L{cx+1900*math.cos(a):.0f},{cy+1900*math.sin(a):.0f} L{cx+1900*math.cos(b):.0f},{cy+1900*math.sin(b):.0f} Z" fill="{c2}"/>')
    return "".join(s)

def mg_svg(p, t, at):
    """FULL-SCREEN animated motion graphic = a cutaway that covers the characters while the voice goes on
    (owner 23 Dec 2026: rules/torko-series.md "এডিটিং v2"). Prop: {"type": "mg", "k": ..., "at": word|line:n, "until": word,
    "bg": ["#c1", "#c2"], "title": "..."} plus
      count  {"from", "to", "suffix", "sub", "icon": svg, "bar": true}   big number rolls, bar shrinks/grows
      flow   {"left", "right", "icons": [svg...], "big": "৯০%", "sub"}     goods fly along an arrow from left to right
      list   {"items": [["text", true|false], ...], "step": 0.5}          rows slide in one by one with a tick / cross
      zero   {"icons": [svg, svg], "stamp": "শুল্ক ০%"}                     icons bounce in, stamp slams down
      cta    {"items": ["কমেন্ট", "লাইক", "ফলো"]}                             buttons pop and get pressed one after another"""
    q = t - at
    c1, c2 = p.get("bg", ["#1E3A8A", "#2749A8"])
    o = [burst(c1, c2, t)]
    T = lambda x, y, s_, z, f="#fff", sw=18: txt(x, y, s_, z, f, OL if sw else None, sw)
    if p.get("title"):
        o.append(pop(540, 400, back(q / 0.3), T(540, 420, p["title"], p.get("title_size", 92))))
    k = p["k"]
    if k == "scene":            # cutaway with its own bg + props + people: {"scene_bg", "chars": [...], "items": [props], "sepia": true}
        o = [bg(p.get("scene_bg", "room"), 0, t)]
        for c in p.get("chars", []):
            o.append(person(c, style_of(c), t, c.get("x", 540), c.get("scale", .8), c.get("pose", "stand"), c.get("mood", "smile"), c.get("arm", "down"), 0, (0, 0), c.get("face", "left"), 0, 0, 0, 0))
        o += [prop_svg(q2, t, at + q2.get("at", 0), None) for q2 in p.get("items", []) if q >= q2.get("at", 0)]
        if p.get("sepia"): o.append(f'<rect width="{W}" height="{H}" fill="#7A4B12" opacity=".18"/>')
        if p.get("title"): o.append(pop(540, 400, back(q / 0.3), T(540, 420, p["title"], p.get("title_size", 92))))
    elif k == "slip":           # somebody slips on the bank and falls into the pond: {"who": cast style, "hit": s until the splash}
        hit = p.get("hit", 1.0); u = clamp(q / hit); st_ = style_of(p["who"]); o = [bg("pond", 0, t)]
        if q < hit:
            x = 230 + 520 * ease_io(u); y = -130 + (-230 * math.sin(math.pi * min(1, u * 1.15)) if u > .3 else 0) + 330 * max(0, u - .55) / .45
            o.append(f'<g transform="translate({x - 540:.0f},{y:.0f}) rotate({110 * ease_io(max(0, (u - .2) / .8)):.0f},540,900)">' + person({"id": "x"}, st_, t, 540, .9, "stand", "shock", "up", .8, (0, 0), "left", 0, 0, 0, 0) + "</g>")
        else:
            v = q - hit
            for i in range(18):
                a = math.radians(-165 + i * 8.8); r = (900 + 260 * (i % 3)) * v
                o.append(f'<circle cx="{560 + r*math.cos(a):.0f}" cy="{1270 + r*math.sin(a) + 1500*v*v:.0f}" r="{max(8, 40 - 26*v - 5*(i%3)):.0f}" fill="#BFE6F5" stroke="{OL}" stroke-width="6"/>')
            up = ease_out((v - .25) / .3)       # the head pops up, very wet
            o.append(f'<g transform="translate(560,{1560 - 430*up:.0f}) scale(1.75)">' + head(st_, "sad", 0, (0, 0), False, t=t)
                     + f'<path d="M-70,-118 Q-10,-176 78,-124 L20,-128 Z" fill="#43A047" stroke="{OL}" stroke-width="6"/><circle cx="-14" cy="-150" r="22" fill="#F06292" stroke="{OL}" stroke-width="5"/></g>')
            o.append(f'<rect y="1270" width="{W}" height="{H-1270}" fill="#3F8FB8"/><ellipse cx="560" cy="1276" rx="{270 + 60*math.sin(t*5):.0f}" ry="34" fill="none" stroke="#BFE6F5" stroke-width="12"/>')
            if v < 1.6 and p.get("bang", "ঝপাং!"): o.append(f'<g transform="rotate(-8,540,620)">' + pop(540, 600, back(v / .18), T(540, 640, p.get("bang", "ঝপাং!"), 230, "#FFD23F", 34)) + "</g>")
        if p.get("title"): o.append(pop(540, 400, back(q / 0.3), T(540, 420, p["title"], p.get("title_size", 92))))
    elif k == "count":
        u = ease_io(clamp((q - 0.15) / p.get("dur", 1.1)))
        v = p["from"] + (p["to"] - p["from"]) * u
        col = p.get("color", "#FFD23F")
        if p.get("icon"):
            o.append(f'<g transform="translate({540 + (1 - ease_out(q / 0.45)) * 900:.0f},{640 + 8 * math.sin(t * 16):.0f}) scale(1.5)">{p["icon"]}</g>')
        o.append(pop(540, 980, back(q / 0.25) * (1 + 0.16 * max(0, 1 - abs(q - 0.15 - p.get("dur", 1.1)) / 0.18)),
                     T(540, 1060, str(int(round(v))).translate(BN) + p.get("suffix", "%"), 330, col, 34)))
        if p.get("bar", True):
            m = max(p["from"], p["to"])
            o.append(f'<rect x="130" y="1150" width="820" height="64" rx="32" fill="#000" opacity=".35"/>'
                     f'<rect x="130" y="1150" width="{max(64, 820 * v / m):.0f}" height="64" rx="32" fill="{col}" stroke="{OL}" stroke-width="7"/>')
        if p.get("sub"):
            o.append(T(540, 1300, p["sub"], 62, "#fff", 14))
    elif k == "flow":
        for x, lab, c in ((210, p["left"], "#FF9933"), (870, p["right"], "#3B8FD9")):
            o.append(pop(x, 720, back((q - (0.25 if x > 540 else 0)) / 0.3),
                         f'<circle cx="{x}" cy="720" r="150" fill="{c}" stroke="{OL}" stroke-width="10"/>' + T(x, 742, lab, 62, "#fff", 12)))
        o.append(f'<path d="M370,720 L700,720" stroke="#fff" stroke-width="16" stroke-dasharray="36 26" stroke-dashoffset="{-t * 190:.0f}"/>')
        ic = p.get("icons", [])
        for i in range(5):
            u = (q * 0.75 - i * 0.24)
            if ic and u > 0:
                u %= 1.25
                if u < 1:
                    o.append(f'<g transform="translate({250 + 580 * u:.0f},{690 - 130 * math.sin(math.pi * u):.0f}) rotate({-14 + 28 * u:.0f}) scale(.85)">{ic[i % len(ic)]}</g>')
        if p.get("big"):
            o.append(pop(540, 1060, back((q - 0.5) / 0.3), T(540, 1130, p["big"], 270, "#FFD23F", 30)))
        if p.get("sub"):
            o.append(pop(540, 1240, back((q - 0.8) / 0.3), T(540, 1270, p["sub"], 74, "#fff", 16)))
    elif k == "list":
        st = float(p.get("step", 0.5))
        n = len(p["items"]); y0 = 860 - (n - 1) * 95
        for i, (lab, ok) in enumerate(p["items"]):
            u = back((q - 0.1 - i * st) / 0.3)
            if u <= 0:
                continue
            y = y0 + i * 190
            o.append(f'<g transform="translate({(1 - min(u, 1)) * (-900 if i % 2 else 900):.0f},0)"><rect x="120" y="{y-78}" width="840" height="156" rx="40" fill="#FFF8E7" stroke="{OL}" stroke-width="9"/>'
                     + txt(480, y + 32, lab, 90, OL, None) + "</g>")
            m = back((q - 0.32 - i * st) / 0.22)
            if m > 0:
                mark = "M-34,2 L-10,28 L38,-30" if ok else "M-30,-30 L30,30 M30,-30 L-30,30"
                o.append(f'<g transform="translate(860,{y}) scale({m:.2f})"><circle r="60" fill="{"#2E9E44" if ok else "#E53935"}" stroke="{OL}" stroke-width="8"/>'
                         f'<path d="{mark}" fill="none" stroke="#fff" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/></g>')
    elif k == "zero":
        ic = p.get("icons", [])
        for i, g in enumerate(ic):
            u = ease_out((q - i * 0.12) / 0.4)
            x = 540 + (i - (len(ic) - 1) / 2) * 420
            o.append(f'<g transform="translate({x:.0f},{-200 + 920 * u + 14 * math.sin(t * 6 + i * 2):.0f}) rotate({6 * math.sin(t * 5 + i):.1f}) scale(2.3)">{g}</g>')
        m = q - p.get("stamp_at", 0.6)
        if m > 0:
            z = 1 + 1.6 * (1 - ease_out(m / 0.16))
            o.append(f'<g transform="translate(540,1130) rotate(-7) scale({z:.2f})"><rect x="-370" y="-125" width="740" height="250" rx="36" fill="#E53935" stroke="#fff" stroke-width="14"/>'
                     + txt(0, 52, p["stamp"], 150, "#fff", None) + "</g>")
    elif k == "cta":
        for i, (lab, c) in enumerate(zip(p["items"], ("#3B8FD9", "#E53935", "#2E9E44"))):
            y = 640 + i * 250
            u = back((q - i * p.get("step", 0.45)) / 0.28)
            pr = q - i * p.get("step", 0.45) - 0.35
            z = u * (1 - 0.12 * max(0, 1 - abs(pr) / 0.1)) * (1 + 0.03 * math.sin(t * 8 + i))
            o.append(pop(540, y, z, f'<rect x="190" y="{y-95}" width="700" height="190" rx="95" fill="{c}" stroke="#fff" stroke-width="12"/>' + txt(540, y + 38, lab, 112, "#fff", None)))
    return "".join(o)

def bg(kind, dim=0.0, t=0.0):
    s = []
    if kind.startswith("burst:"):
        _, c1, c2 = kind.split(":")
        return burst(c1, c2, t)
    if kind in ("room", "night"):
        wall1, wall2 = ("#FFD9A0", "#FFCC85") if kind == "room" else ("#2C2F5B", "#262A52")
        s.append(f'<rect width="{W}" height="{H}" fill="{wall1}"/>')
        s += [f'<rect x="{x}" y="0" width="45" height="{FLOOR}" fill="{wall2}"/>' for x in range(0, W, 90)]
        sky = "#7EC8F2" if kind == "room" else "#14183A"
        s.append(f'<rect x="770" y="470" width="250" height="260" rx="10" fill="{sky}" stroke="{OL}" stroke-width="{SW}"/>')
        if kind == "room":
            s.append('<circle cx="830" cy="530" r="28" fill="#FFE04A"/>'
                     '<path d="M774,650 Q840,610 900,650 T1016,640 L1016,726 L774,726 Z" fill="#7BC96F"/>')
        else:
            s.append('<circle cx="960" cy="530" r="30" fill="#FFF3B0"/><circle cx="972" cy="522" r="26" fill="#14183A"/>'
                     + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>' for x, y in ((810, 510), (860, 560), (830, 650), (930, 640), (990, 690))))
        s.append(f'<line x1="895" y1="470" x2="895" y2="730" stroke="{OL}" stroke-width="{SW}"/>'
                 f'<line x1="770" y1="600" x2="1020" y2="600" stroke="{OL}" stroke-width="{SW}"/>')
        s.append(f'<rect x="80" y="520" width="150" height="190" rx="8" fill="#F6EEDC" stroke="{OL}" stroke-width="7"/>'
                 f'<circle cx="155" cy="595" r="40" fill="#F29E4C" stroke="{OL}" stroke-width="5"/>'
                 f'<rect x="100" y="660" width="110" height="14" rx="6" fill="#D9C9A8"/>')
        s.append(f'<rect x="0" y="{FLOOR-10}" width="{W}" height="22" fill="#8A5A34"/>'
                 f'<rect x="0" y="{FLOOR+10}" width="{W}" height="{H-FLOOR}" fill="{"#B87745" if kind == "room" else "#5B3A26"}"/>')
        s += [f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#000" stroke-opacity="0.12" stroke-width="5"/>' for y in range(FLOOR + 100, H, 115)]
        if kind == "night":
            s.append(f'<rect width="{W}" height="{H}" fill="#0B0E2A" opacity="0.25"/>')
    elif kind == "bath":        # village bathroom: tiles, tap, bucket (water = prop {"type": "water"})
        s.append(f'<rect width="{W}" height="{H}" fill="#BFE6EA"/>')
        s += [f'<rect x="{x}" y="{y}" width="126" height="126" rx="8" fill="{"#D3F0F2" if (x//135 + y//135) % 2 else "#A9DBE1"}"/>' for x in range(0, W, 135) for y in range(0, FLOOR, 135)]
        s.append(f'<rect y="{FLOOR-12}" width="{W}" height="{H-FLOOR+12}" fill="#7FA9B5"/><rect y="{FLOOR-12}" width="{W}" height="16" fill="{OL}" opacity=".6"/>')
        s.append(f'<path d="M1080,800 L900,800 Q850,800 850,850 L850,884 L896,884 L896,858 Q896,846 910,846 L1080,846 Z" fill="#B0BEC5" stroke="{OL}" stroke-width="{SW}"/>'
                 f'<rect x="930" y="760" width="26" height="44" fill="#90A4AE" stroke="{OL}" stroke-width="6"/><rect x="896" y="738" width="94" height="28" rx="14" fill="#E53935" stroke="{OL}" stroke-width="6"/>')
    elif kind == "xmas":        # evening room with fairy lights, paper stars and a small tree
        s.append(bg("room", 0, t).replace("#7EC8F2", "#1B2350").replace("#7BC96F", "#24407A").replace("#FFE04A", "#FFF3B0"))
        s.append(f'<path d="M-20,250 Q270,400 540,270 T1100,250" fill="none" stroke="{OL}" stroke-width="7"/>')
        for i in range(12):
            x = 40 + i * 92; y = 318 + 34 * math.sin(i * 1.17 + .4); on = (int(t * 3) + i) % 3
            s.append(f'<ellipse cx="{x}" cy="{y:.0f}" rx="17" ry="24" fill="{("#E53935", "#FFD23F", "#43A047")[i % 3]}" stroke="{OL}" stroke-width="5" opacity="{1 if on else .45}"/>')
        s.append(f'<rect x="952" y="1210" width="46" height="80" fill="#8A5A34" stroke="{OL}" stroke-width="6"/>'
                 + "".join(f'<path d="M975,{y} L{975-w},{y+170} L{975+w},{y+170} Z" fill="#2E8B46" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>' for y, w in ((1050, 125), (950, 100), (860, 74)))
                 + "".join(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}" stroke="{OL}" stroke-width="4"/>' for x, y, c in ((935, 1190, "#E53935"), (1015, 1170, "#FFD23F"), (975, 1090, "#3B8FD9"), (948, 1080, "#FFD23F"), (985, 980, "#E53935")))
                 + f'<path d="M975,810 l16,34 l38,4 l-28,26 l8,38 l-34,-19 l-34,19 l8,-38 l-28,-26 l38,-4 Z" fill="#FFD23F" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    elif kind == "pond":
        s.append(f'<rect width="{W}" height="{H}" fill="#A8DDF3"/><path d="M0,820 Q270,740 540,800 T1080,770 L1080,1240 L0,1240 Z" fill="#6DBB63" stroke="{OL}" stroke-width="6"/>'
                 f'<path d="M0,1100 L420,1100 L520,1290 L0,1290 Z" fill="#B98350" stroke="{OL}" stroke-width="{SW}"/>'
                 f'<rect y="1240" width="{W}" height="{H-1240}" fill="#3F8FB8"/>'
                 + "".join(f'<path d="M{(i*230 + t*40) % 1300 - 150:.0f},{1330 + i*70} q40,-18 80,0 t80,0" fill="none" stroke="#BFE6F5" stroke-width="8" stroke-linecap="round"/>' for i in range(8)))
    elif kind in ("veranda", "village"):
        s.append(f'<rect width="{W}" height="{H}" fill="#9ED8F5"/>'
                 '<circle cx="880" cy="560" r="60" fill="#FFE04A"/>'
                 '<ellipse cx="250" cy="520" rx="110" ry="40" fill="#FFFFFF"/><ellipse cx="330" cy="500" rx="80" ry="40" fill="#FFFFFF"/>'
                 f'<path d="M0,1000 Q270,900 540,980 T1080,940 L1080,{FLOOR} L0,{FLOOR} Z" fill="#7BC96F" stroke="{OL}" stroke-width="6"/>'
                 # hut
                 f'<rect x="80" y="880" width="320" height="{FLOOR-880}" fill="#E7B98A" stroke="{OL}" stroke-width="{SW}"/>'
                 f'<path d="M40,900 L240,740 L440,900 Z" fill="#C8963E" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 f'<rect x="200" y="1050" width="90" height="{FLOOR-1050}" fill="#8A5A34" stroke="{OL}" stroke-width="6"/>'
                 # palm / tree
                 f'<rect x="860" y="820" width="40" height="{FLOOR-820}" fill="#8A5A34" stroke="{OL}" stroke-width="6"/>'
                 f'<circle cx="880" cy="800" r="110" fill="#43A047" stroke="{OL}" stroke-width="{SW}"/>'
                 f'<rect x="0" y="{FLOOR}" width="{W}" height="{H-FLOOR}" fill="#C98B55"/>'
                 + "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="10" fill="#B0763F"/>' for x, y in ((120, 1450), (520, 1560), (880, 1480), (300, 1750), (800, 1800))))
    else:
        s.append(f'<rect width="{W}" height="{H}" fill="{kind if kind.startswith("#") else "#FFD9A0"}"/>')
    if dim:
        s.append(f'<rect width="{W}" height="{H}" fill="#120E26" opacity="{dim}"/>')
    return "".join(s)

# ------------------------------------------------------------------ props
def phone_frame(cx=540, cy=1000, w=620, h=1060):
    x, y = cx - w / 2, cy - h / 2
    return (f'<rect x="{x+14}" y="{y+18}" width="{w}" height="{h}" rx="70" fill="#000" opacity="0.25"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="70" fill="#263238" stroke="{OL}" stroke-width="{SW}"/>'
            f'<rect x="{x+30}" y="{y+70}" width="{w-60}" height="{h-140}" rx="24" fill="#ECEFF1"/>'
            f'<rect x="{cx-60}" y="{y+28}" width="120" height="16" rx="8" fill="#455A64"/>'), (x, y, w, h)

def finger(fx, fy):
    return (f'<g transform="translate({fx:.1f},{fy:.1f}) rotate(-25)">'
            f'<rect x="-45" y="0" width="90" height="460" rx="45" fill="#9C5B2E" stroke="{OL}" stroke-width="{SW}"/>'
            f'<rect x="-40" y="-40" width="80" height="120" rx="40" fill="#E9B98F" stroke="{OL}" stroke-width="{SW}"/>'
            f'<rect x="-24" y="-30" width="48" height="34" rx="14" fill="#F6D6BA"/></g>')

def ripple(x, y, k):
    if 0 <= k < 0.6:
        return f'<circle cx="{x}" cy="{y}" r="{30 + k*260:.1f}" fill="none" stroke="#E53935" stroke-width="10" opacity="{1-k/0.6:.2f}"/>'
    return ""

def prop_svg(p, t, at, tap):
    kind = p["type"]
    k = back((t - at) / 0.35)
    out = []
    if kind == "chat":
        x, y = p.get("x", 30), p.get("y", 520)
        tapped = tap is not None and t >= tap
        name, msg, fname = p.get("name", ""), p.get("msg", ""), p.get("file", "")
        inner = [f'<rect x="{x+10}" y="{y+14}" width="480" height="500" rx="36" fill="#000" opacity="0.18"/>',
                 f'<rect x="{x}" y="{y}" width="480" height="500" rx="36" fill="#ECE5DD" stroke="{OL}" stroke-width="{SW}"/>',
                 f'<path d="M{x},{y+36} Q{x},{y} {x+36},{y} L{x+444},{y} Q{x+480},{y} {x+480},{y+36} L{x+480},{y+110} L{x},{y+110} Z" fill="#1E8E5A" stroke="{OL}" stroke-width="{SW}"/>',
                 f'<circle cx="{x+70}" cy="{y+56}" r="34" fill="#FFCC80" stroke="{OL}" stroke-width="5"/>',
                 txt(x + 125, y + 72, name, 52, "#fff", None, anchor="start"),
                 f'<rect x="{x+30}" y="{y+150}" width="420" height="250" rx="24" fill="#DCF8C6" stroke="{OL}" stroke-width="6"/>',
                 txt(x + 60, y + 215, msg, 40, OL, None, anchor="start")]
        if fname:
            inner += [f'<rect x="{x+55}" y="{y+245}" width="370" height="110" rx="16" fill="{"#81C784" if tapped else "#C8E6C9"}" stroke="{OL}" stroke-width="5"/>',
                      f'<rect x="{x+75}" y="{y+262}" width="62" height="76" rx="8" fill="#7CB342" stroke="{OL}" stroke-width="4"/>',
                      f'<circle cx="{x+93}" cy="{y+290}" r="6" fill="#fff"/><circle cx="{x+119}" cy="{y+290}" r="6" fill="#fff"/>',
                      txt(x + 155, y + 310, fname, 25, OL, None, anchor="start", font="DejaVu Sans")]
        if tap is not None:
            inner.append(ripple(x + 240, y + 300, t - tap))
        out.append(pop(x + 240, y + 260, k, "".join(inner)))
    elif kind == "popup":
        frame, (x, y, w, h) = phone_frame()
        pk = back((t - at - 0.25) / 0.35)
        pressed = tap is not None and t >= tap
        lines = p.get("lines", [])
        red = p.get("red", "")
        body = (f'<rect x="{x+60}" y="{y+250}" width="{w-120}" height="560" rx="30" fill="#FFFFFF" stroke="{OL}" stroke-width="6"/>'
                f'<rect x="465" y="{y+300}" width="150" height="110" rx="12" fill="#FFE082" stroke="{OL}" stroke-width="6"/>'
                f'<path d="M465,{y+305} L540,{y+365} L615,{y+305}" fill="none" stroke="{OL}" stroke-width="6"/>')
        for i, ln in enumerate(lines[:3]):
            body += txt(540, y + 490 + i * 68, ln, 54 if ln == red else 48, "#E53935" if ln == red else OL, None)
        body += (f'<rect x="{x+95}" y="{y+680}" width="190" height="90" rx="45" fill="#ECEFF1" stroke="{OL}" stroke-width="5"/>'
                 + txt(x + 190, y + 740, p.get("no", "না"), 44, "#607D8B", None)
                 + f'<rect x="{x+315}" y="{y+680}" width="210" height="90" rx="45" fill="{"#1B5E20" if pressed else "#43A047"}" stroke="{OL}" stroke-width="5"/>'
                 + txt(x + 420, y + 740, p.get("yes", "হ্যাঁ"), 46, "#fff", None))
        out.append(pop(540, 1000, k, frame + pop(540, 1000, pk, body)))
        if tap is not None and t >= tap - 0.9:
            q = ease_out((t - (tap - 0.9)) / 0.85)
            out.append(finger(900 - 250 * q, 1950 - 745 * q))
    elif kind == "sms":
        frame, (x, y, w, h) = phone_frame()
        bk = back((t - at - 0.3) / 0.35)
        body = (f'<rect x="{x+55}" y="{y+200}" width="{w-110}" height="300" rx="26" fill="#FFEBEE" stroke="#E53935" stroke-width="7"/>'
                f'<circle cx="{x+120}" cy="{y+270}" r="34" fill="#E53935"/>' + txt(x + 120, y + 290, "₹", 50, "#fff", None, font="DejaVu Sans")
                + txt(x + 175, y + 285, p.get("from", "ব্যাংক"), 44, OL, None, anchor="start"))
        for i, ln in enumerate(p.get("lines", [])[:2]):
            body += txt(540, y + 375 + i * 62, ln, 46, "#C62828" if i == 1 else OL, None)
        out.append(pop(540, 1000, k, frame + pop(540, y + 350, bk, body)))
        for i in range(7):  # falling coins
            ct = t - at - 0.6 - i * 0.18
            if ct > 0:
                cy = y + 560 + ct * 380
                if cy < 1700:
                    cx = 330 + (i * 97) % 420
                    out.append(f'<g transform="translate({cx},{cy:.1f}) rotate({ct*200:.1f})"><circle r="38" fill="#FFC93C" stroke="{OL}" stroke-width="6"/>'
                               + txt(0, 16, "₹", 44, "#B7791F", None, font="DejaVu Sans") + '</g>')
    elif kind == "compare":
        good, bad = p.get("good", ".jpg / .pdf"), p.get("bad", ".apk")
        inner = ""
        for i, (lab, ok) in enumerate(((good, True), (bad, False))):
            cx = 290 + i * 500
            col = "#43A047" if ok else "#E53935"
            inner += (f'<rect x="{cx-200}" y="560" width="400" height="520" rx="36" fill="#FFFFFF" stroke="{OL}" stroke-width="{SW}"/>')
            if ok:
                inner += (f'<rect x="{cx-110}" y="620" width="220" height="200" rx="16" fill="#90CAF9" stroke="{OL}" stroke-width="6"/>'
                          f'<path d="M{cx-110},800 L{cx-40},720 L{cx+10},770 L{cx+50},730 L{cx+110},800 Z" fill="#66BB6A" stroke="{OL}" stroke-width="5"/>'
                          f'<circle cx="{cx+60}" cy="670" r="22" fill="#FFE04A"/>')
            else:
                inner += (f'<rect x="{cx-90}" y="620" width="180" height="200" rx="26" fill="#7CB342" stroke="{OL}" stroke-width="6"/>'
                          f'<circle cx="{cx-38}" cy="690" r="12" fill="#fff"/><circle cx="{cx+38}" cy="690" r="12" fill="#fff"/>'
                          f'<line x1="{cx-60}" y1="625" x2="{cx-80}" y2="595" stroke="{OL}" stroke-width="7"/><line x1="{cx+60}" y1="625" x2="{cx+80}" y2="595" stroke="{OL}" stroke-width="7"/>')
            inner += txt(cx, 910, lab, 64, col, None, font="DejaVu Sans")
            mk = back((t - at - 0.5 - i * 0.4) / 0.3)
            sym = (f'<circle cx="{cx}" cy="1010" r="52" fill="{col}" stroke="{OL}" stroke-width="6"/>'
                   + (f'<path d="M{cx-26},1010 L{cx-6},1032 L{cx+28},990" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>' if ok
                      else f'<path d="M{cx-22},988 L{cx+22},1032 M{cx+22},988 L{cx-22},1032" stroke="#fff" stroke-width="14" stroke-linecap="round"/>'))
            if t >= at + 0.5 + i * 0.4:
                inner += pop(cx, 1010, mk, sym)
        out.append(pop(540, 820, k, inner))
    elif kind == "helpline":
        num, sub = p.get("number", "1930"), p.get("sub", "")
        inner = (f'<rect x="170" y="560" width="740" height="560" rx="50" fill="#FFFFFF" stroke="{OL}" stroke-width="{SW}"/>'
                 f'<g transform="translate(540,700) rotate({math.sin(t*14)*8 if t-at<1.5 else 0:.1f})">'
                 f'<path d="M-70,-40 Q-80,-80 -40,-80 L-20,-80 L0,-30 L-25,-10 Q-10,30 25,45 L45,20 L95,40 L95,60 Q95,100 55,90 Q-50,70 -70,-40 Z" fill="#43A047" stroke="{OL}" stroke-width="6"/></g>'
                 + txt(540, 920, num, 190, "#E53935", OL, 10, font="DejaVu Sans")
                 + (txt(540, 1040, sub, 46, OL, None, font="DejaVu Sans") if sub else ""))
        out.append(pop(540, 840, k, inner))
    elif kind == "warning":
        x, y, s = p.get("x", 540), p.get("y", 760), p.get("size", 1.0)
        pulse = 1 + 0.05 * math.sin((t - at) * 10)
        inner = (f'<path d="M{x},{y-150*s} L{x+160*s},{y+120*s} L{x-160*s},{y+120*s} Z" fill="#E53935" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                 + txt(x, y + 100 * s, "!", int(190 * s), "#fff", None))
        out.append(pop(x, y, k * pulse, inner))
        if p.get("border", True):
            out.append(f'<rect width="{W}" height="{H}" fill="none" stroke="#E53935" stroke-width="{24 + 10*math.sin((t-at)*10):.1f}" opacity="0.8"/>')
    elif kind == "card":   # pill info card / big text, e.g. lesson line
        x, y = p.get("x", 540), p.get("y", 760)
        lines, size = p.get("lines", [p.get("text", "")]), p.get("size", 64)
        col = p.get("color", OL)
        wmax = max(len(l) for l in lines) * size * 0.46 + 110
        hh = len(lines) * size * 1.25 + 70
        inner = (f'<rect x="{x-wmax/2+10}" y="{y-hh/2+12}" width="{wmax}" height="{hh}" rx="40" fill="#000" opacity="0.18"/>'
                 f'<rect x="{x-wmax/2}" y="{y-hh/2}" width="{wmax}" height="{hh}" rx="40" fill="{p.get("bg", "#FFF8E7")}" stroke="{OL}" stroke-width="{SW}"/>')
        for i, l in enumerate(lines):
            inner += txt(x, y - hh / 2 + 35 + size * 1.05 + i * size * 1.25, l, size, "#E53935" if l == p.get("red") else col, None)
        out.append(pop(x, y, k, inner))
    elif kind == "water":       # falling water: {"x", "y0", "y1", "w"} + splash drops at the bottom
        x, y0, y1, w0 = p["x"], p["y0"], p["y1"], p.get("w", 30)
        y1 = min(y1, y0 + (t - at) * 1800)
        out.append(f'<path d="M{x-w0/2},{y0} L{x+w0/2},{y0} L{x+w0*.62},{y1} L{x-w0*.62},{y1} Z" fill="#6EC6F0" stroke="{OL}" stroke-width="5"/>'
                   + "".join(f'<rect x="{x-w0*.28+i*w0*.28:.0f}" y="{y0 + ((t*900 + i*170) % max(60, y1-y0-60)):.0f}" width="6" height="52" rx="3" fill="#fff" opacity=".8"/>' for i in range(3)))
        for i in range(8):
            u = (t * 2.2 + i * .37) % 1; d = (i - 3.5) * 26
            out.append(f'<circle cx="{x + d*u*1.8:.0f}" cy="{y1 - 120*math.sin(math.pi*u)*(1 - abs(i-3.5)/7):.0f}" r="{11 - 5*u:.0f}" fill="#6EC6F0" stroke="{OL}" stroke-width="4"/>')
    elif kind == "stamp":       # rubber-stamp slam: {"text", "x", "y", "size", "color", "rot"}
        z = 1 + 1.5 * (1 - ease_out((t - at) / 0.14)); sz = p.get("size", 90); ww = len(p["text"]) * sz * .47 + 90
        out.append(f'<g transform="translate({p.get("x", 540)},{p.get("y", 700)}) rotate({p.get("rot", -8)}) scale({z:.2f})"><rect x="{-ww/2:.0f}" y="{-sz*.85:.0f}" width="{ww:.0f}" height="{sz*1.7:.0f}" rx="24" fill="{p.get("color", "#E53935")}" stroke="#fff" stroke-width="12"/>'
                   + txt(0, sz * .34, p["text"], sz, "#fff", None) + "</g>")
    elif kind == "toss":        # svg drawn round (0,0) that falls/flies: {"svg","x","y","dx","dy","rot","dur","arc": px, "scale"}
        u = clamp((t - at) / p.get("dur", .6)); e = u * u if not p.get("arc") else u
        out.append(f'<g transform="translate({p["x"] + p.get("dx", 0)*u:.0f},{p["y"] + p.get("dy", 0)*e - p.get("arc", 0)*math.sin(math.pi*u):.0f}) rotate({p.get("rot", 0)*u:.0f}) scale({p.get("scale", 1)})">{BEARD if p["svg"] == "BEARD" else p["svg"]}</g>')
    elif kind == "sway":        # svg that shivers / swings: {"svg", "cx", "cy", "amp": px, "deg": degrees, "hz"}
        w = math.sin((t - at) * p.get("hz", 7) * 2 * math.pi)
        out.append(f'<g transform="translate({p.get("amp", 0)*w:.1f},0) rotate({p.get("deg", 0)*w:.2f},{p.get("cx", 540)},{p.get("cy", 700)})">' + pop(p.get("cx", 540), p.get("cy", 900), k, p["svg"]) + "</g>")
    elif kind == "svg":
        out.append(pop(p.get("cx", 540), p.get("cy", 900), k, p["svg"]))
    elif kind == "mg":
        out.append(mg_svg(p, t, at))
    elif kind == "wave":      # moving audio waveform (phone recording): {"x","y","w","h","n","color","voice": who makes it spike}
        n, w0 = int(p.get("n", 21)), p.get("w", 300); lv = p.get("_lvl", 0.0); step = w0 / n
        for i in range(n):
            a = 0.10 + 0.06 * math.sin(t * 9 + i * 1.7) + lv * (0.45 + 0.55 * abs(math.sin(t * 17 + i * 2.3))) * math.sin(math.pi * (i + 0.5) / n)
            hh = max(6, p.get("h", 200) * min(1.0, a))
            out.append(f'<rect x="{p.get("x", 540) - w0/2 + i*step + step*0.2:.1f}" y="{p.get("y", 900) - hh/2:.1f}" width="{step*0.6:.1f}" height="{hh:.1f}" rx="{step*0.3:.1f}" fill="{p.get("color", "#0B5D3B")}"/>')
    elif kind == "hearts":
        kk = t - at
        for i, dx in enumerate((-60, 40, 120)):
            if kk < 1.6:
                out.append(txt(p.get("x", 860) + dx, p.get("y", 560) - kk * 120 - i * 40, "♥", 60, "#E53935", None, font="DejaVu Sans",
                               extra=f'opacity="{max(0, 1-kk/1.6):.2f}"'))
    return "".join(out)

# ------------------------------------------------------------------ bubble, tags, header, captions
def wrap_words(words, maxc):
    lines, cur, n = [], [], 0
    for w in words:
        if n + len(w) > maxc and cur:
            lines.append(cur); cur, n = [], 0
        cur.append(w); n += len(w) + 1
    if cur:
        lines.append(cur)
    return lines

def bubble_box(text, wrap):
    lines = wrap_words(text.split(), wrap)
    maxlen = max(sum(len(w) + 1 for w in l) for l in lines)
    return lines, clamp(maxlen * 26 + 90, 280, 960), len(lines) * 72 + 52

def bubble_draw(x, y, w, h, lines, red, k, tip, side):
    """Speech bubble with its tail pointing at `tip` (the speaker's mouth/head) from the bottom, left or right edge."""
    reds = set(red.split()) if red else set()
    tpx, tpy = tip
    if side == "up":
        bx = clamp(tpx, x + 60, x + w - 60)
        tail = f'M{bx-30},{y+4} L{tpx:.1f},{tpy:.1f} L{bx+30},{y+4} Z'
        cover = f'<rect x="{bx-27}" y="{y-8}" width="58" height="22" fill="#FFF8E7"/>'
    elif side == "down":
        bx = clamp(tpx, x + 60, x + w - 60)
        tail = f'M{bx-30},{y+h-4} L{tpx:.1f},{tpy:.1f} L{bx+30},{y+h-4} Z'
        cover = f'<rect x="{bx-27}" y="{y+h-14}" width="58" height="22" fill="#FFF8E7"/>'
    else:
        ex = x + w - 4 if side == "right" else x + 4
        by = clamp(tpy, y + 40, y + h - 40)
        tail = f'M{ex},{by-26} L{tpx:.1f},{tpy:.1f} L{ex},{by+26} Z'
        cx0 = ex - 14 if side == "right" else ex - 8
        cover = f'<rect x="{cx0}" y="{by-23}" width="22" height="50" fill="#FFF8E7"/>'
    body = (f'<rect x="{x+10}" y="{y+12}" width="{w}" height="{h}" rx="34" fill="#000" opacity="0.18"/>'
            f'<path d="{tail}" fill="#FFF8E7" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="#FFF8E7" stroke="{OL}" stroke-width="{SW}"/>' + cover)
    for i, l in enumerate(lines):
        spans = "".join(f'<tspan fill="{"#E53935" if (wd in reds or wd.rstrip("!?।,") in reds) else OL}">{esc(wd)} </tspan>' for wd in l)
        body += (f'<text xml:space="preserve" x="{x + w/2:.1f}" y="{y + 74 + i*72:.1f}" font-family="Hind Siliguri" font-weight="700" '
                 f'font-size="56" text-anchor="middle">{spans}</text>')
    return pop(tpx, tpy, k, body)

def _overlap(a, b):
    return max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))

def place_bubble(text, speaker, faces, top, bottom, width=W):
    """Owner 3 Dec: bubbles/captions were landing on the characters' faces. Try above the head, then
    beside it (left/right, narrower wraps), and keep the spot that covers the least of ANY face.
    speaker/faces = (cx, cy, r) in screen pixels. Returns (x, y, w, h, lines, tip, side)."""
    fx, fy, fr = speaker
    boxes = [(cx - r * 1.3, cy - r * 1.4, cx + r * 1.3, cy + r * 1.15) for cx, cy, r in faces]
    best = None
    for pref, wrap in enumerate((20, 15, 11)):
        lines, w, h = bubble_box(text, wrap)
        cands = []
        # 1) above the head, tail down to the top of the head
        x = fx + (-140 if fx > width / 2 else 140) - w / 2
        cands.append((0, x, fy - fr * 1.3 - 55 - h, "down", (fx, fy - fr * 1.2)))
        # 2) beside the head (toward the centre first), tail sideways to the mouth
        sides = ("left", "right") if fx > width / 2 else ("right", "left")
        for si, sd in enumerate(sides):
            x = fx - fr * 1.3 - 45 - w if sd == "left" else fx + fr * 1.3 + 45
            tip = (fx - fr * 0.95, fy + fr * 0.2) if sd == "left" else (fx + fr * 0.95, fy + fr * 0.2)
            cands.append((1 + si, x, fy - h * 0.6, "right" if sd == "left" else "left", tip))
        # 3) under the chin (over the body), tail up to the mouth — never on a face
        cands.append((3, x if False else fx - w / 2, fy + fr * 1.15 + 50, "up", (fx, fy + fr * 0.85)))
        for order, x, y, side, tip in cands:
            x = clamp(x, 30, width - 30 - w); y = clamp(y, top, bottom - h)
            rect = (x, y, x + w, y + h)
            cover = sum(_overlap(rect, bx) for bx in boxes)
            score = cover * 10 + order * 400 + pref * 900
            if best is None or score < best[0]:
                best = (score, (x, y, w, h, lines, tip, side))
    return best[1]

def name_tag(x, y, label):
    w = len(label) * 21 + 60
    return (f'<rect x="{x-w/2:.1f}" y="{y-44}" width="{w:.1f}" height="62" rx="31" fill="#FFF8E7" stroke="{OL}" stroke-width="6"/>'
            + txt(x, y + 2, label, 40, OL, None))

def header(spec):
    s = ""
    if spec.get("badge"):
        b = spec["badge"]; bw = len(b) * 24 + 120
        s += f'<rect x="{540-bw/2}" y="80" width="{bw}" height="70" rx="35" fill="#E53935" stroke="{OL}" stroke-width="7"/>' + txt(540, 130, b, 46, "#fff", None)
    hl = spec.get("headline", [])
    if len(hl) >= 1:
        s += txt(540, 250, hl[0], 86, "#fff", OL, 16)
    if len(hl) >= 2:
        s += txt(540, 368, hl[1], 120, "#FFD23F", OL, 20)
    return s

def horror_grade(spec, sc, t):
    """Ghost-series look (owner 9 Dec 2026, rules/bhoot-series.md): darkens EVERYTHING incl. characters, a vignette
    and an optional flickering lamp/window glow. spec or scene "grade": {"dark": 0-0.8, "glow": [x, y], "glow_color": "#FFB347",
    "flicker": true}. Off unless "grade" is set."""
    g = sc.get("grade", spec.get("grade"))
    if not g:
        return ""
    dark = float(g.get("dark", 0.45))
    gx, gy = (g.get("glow") or [540, 700])
    col = g.get("glow_color", "#FFB347")
    fl = 1.0
    if g.get("flicker", True):
        fl = 0.85 + 0.15 * math.sin(t * 23.0) * math.sin(t * 7.3) + (0.12 if int(t * 5) % 11 == 0 else 0)
    r = 760 * fl
    return (f'<defs><radialGradient id="hg" cx="{gx}" cy="{gy}" r="{r:.0f}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="#000" stop-opacity="{max(dark - 0.35, 0):.2f}"/>'
            f'<stop offset="0.55" stop-color="#05060F" stop-opacity="{dark:.2f}"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="{min(dark + 0.4, 0.95):.2f}"/></radialGradient>'
            f'<radialGradient id="hl" cx="{gx}" cy="{gy}" r="{260 * fl:.0f}" gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{col}" stop-opacity="{0.22 * fl:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="{W}" height="{H}" fill="url(#hg)"/><rect width="{W}" height="{H}" fill="url(#hl)"/>')

def caption(sents, t, wrap=20, x=540, ybase=None, size=80, gap=96, ytop=1565, maxlines=3):
    """Word-by-word captions. Portrait: first line at `ytop` (below the floor and name tags, never on a face),
    lines go DOWN; if a sentence needs more than `maxlines` lines it gets smaller. Landscape passes `ybase`
    (last line's baseline) to keep the old bottom-up layout."""
    for c in sents:
        if c["words"] and c["words"][0]["s"] - 0.1 <= t <= c["words"][-1]["e"] + 0.3:
            ws = [w["t"] for w in c["words"]]
            lines = wrap_words(ws, wrap)
            sz, gp = size, gap
            while len(lines) > maxlines and sz > 56:
                sz -= 8; gp = int(gp * 0.9); lines = wrap_words(ws, int(wrap * size / sz))
            out, idx = [], 0
            y0 = (ybase - (len(lines) - 1) * gp) if ybase is not None else ytop
            for i, l in enumerate(lines):
                spans = ""
                for _ in l:
                    wd = c["words"][idx]; idx += 1
                    on = wd["s"] <= t < wd["e"] + 0.08
                    spans += f'<tspan fill="{"#FFD23F" if on else "#FFFFFF"}">{esc(wd["t"])} </tspan>'
                out.append(f'<text xml:space="preserve" x="{x}" y="{y0 + i*gp}" font-family="Hind Siliguri" font-weight="700" font-size="{sz}" '
                           f'text-anchor="middle" stroke="{OL}" stroke-width="16" stroke-linejoin="round" paint-order="stroke">{spans}</text>')
            return "".join(out)
    return ""


# ------------------------------------------------------------------ sound effects (synthesised, free, no licence needed)
SRF = 44100

def _t(d):
    return np.arange(int(SRF * d)) / SRF

def _dec(d, tau):
    return np.exp(-_t(d) / tau)

SFX_DIR = os.path.join(ROOT, "music", "sfx")

def sfx_file(name, max_s=None):
    """Real CC0 sound from music/sfx/<name>.ogg (see music/CREDITS.md) as mono float at SRF."""
    p = os.path.join(SFX_DIR, name + ".ogg")
    if not os.path.exists(p):
        return None
    cmd = ["ffmpeg", "-v", "error", "-nostdin", "-i", p, "-ac", "1", "-ar", str(SRF)]
    if max_s:
        cmd += ["-t", str(max_s)]
    raw = subprocess.run(cmd + ["-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    return (x / (np.abs(x).max() + 1e-9) * 0.6).astype(np.float32) if len(x) else None

def sfx(name):
    rng = np.random.default_rng(7)
    if name == "whoosh":
        d = 0.42; n = rng.standard_normal(int(SRF * d))
        n = np.convolve(n, np.ones(12) / 12, "same")
        x = n * np.sin(np.pi * _t(d) / d) ** 2
    elif name == "pop":
        d = 0.09; tt = _t(d); f = 420 + 900 * tt / d
        x = np.sin(2 * np.pi * np.cumsum(f) / SRF) * _dec(d, 0.03)
    elif name == "boom":
        d = 0.9; tt = _t(d); f = 95 - 50 * tt / d
        x = np.sin(2 * np.pi * np.cumsum(f) / SRF) * _dec(d, 0.28) + 0.5 * rng.standard_normal(len(tt)) * _dec(d, 0.025)
        x = np.tanh(2.2 * x)
    elif name == "ding":
        d = 0.7
        x = (np.sin(2 * np.pi * 1568 * _t(d)) + 0.7 * np.sin(2 * np.pi * 2093 * _t(d)) + 0.2 * np.sin(2 * np.pi * 3136 * _t(d))) * _dec(d, 0.22)
    elif name == "click":
        d = 0.05
        x = rng.standard_normal(int(SRF * d)) * _dec(d, 0.004) + 0.6 * np.sin(2 * np.pi * 2600 * _t(d)) * _dec(d, 0.01)
    elif name == "buzz":
        d = 0.55; tt = _t(d)
        x = np.sign(np.sin(2 * np.pi * 150 * tt)) * (np.sin(2 * np.pi * 9 * tt) > 0) * 0.5
        x = np.convolve(x, np.ones(6) / 6, "same") * np.minimum(1, (d - tt) * 20)
    elif name == "coin":
        d = 0.35
        x = (np.sin(2 * np.pi * 2637 * _t(d)) + 0.8 * np.sin(2 * np.pi * 3951 * _t(d))) * _dec(d, 0.07)
    elif name == "error":
        a = np.sign(np.sin(2 * np.pi * 420 * _t(0.13))) * 0.5; b = np.sign(np.sin(2 * np.pi * 300 * _t(0.2))) * 0.5
        x = np.convolve(np.concatenate([a, np.zeros(400), b]), np.ones(5) / 5, "same")
    elif name == "ring":
        d = 0.9; tt = _t(d)
        x = (np.sin(2 * np.pi * 440 * tt) + np.sin(2 * np.pi * 480 * tt)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 20 * tt))) * 0.4
        x *= np.minimum(1, (d - tt) * 15)
    elif name == "heartbeat":
        d = 0.18; th = np.sin(2 * np.pi * 52 * _t(d)) * _dec(d, 0.05)
        x = np.concatenate([th, np.zeros(int(SRF * 0.1)), 0.7 * th, np.zeros(int(SRF * 0.5))])
        x = np.tile(x, 3)
    elif name == "riser":
        d = 1.2; tt = _t(d); f = 200 + 1000 * (tt / d) ** 2
        x = (0.4 * np.sin(2 * np.pi * np.cumsum(f) / SRF) + 0.3 * np.convolve(rng.standard_normal(len(tt)), np.ones(8) / 8, "same")) * (tt / d) ** 2
    elif name == "sparkle":
        x = np.zeros(int(SRF * 0.6))
        for i, f in enumerate((2093, 2637, 3136, 4186)):
            st = int(SRF * 0.08 * i); seg = np.sin(2 * np.pi * f * _t(0.25)) * _dec(0.25, 0.05)
            x[st:st + len(seg)] += seg[:len(x) - st]
    else:
        x = sfx_file(name, 6)
        if x is None:
            print(f"WARNING: unknown sfx '{name}' (no synth, no music/sfx/{name}.ogg)")
            return np.zeros(1)
        return x
    return (x / (np.abs(x).max() + 1e-9) * 0.6).astype(np.float32)

GAIN = {"whoosh": 0.3, "pop": 0.45, "boom": 0.7, "ding": 0.5, "click": 0.6, "buzz": 0.45, "coin": 0.35,
        "error": 0.45, "ring": 0.45, "heartbeat": 0.9, "riser": 0.5, "sparkle": 0.4}

# ------------------------------------------------------------------ timeline
class Show:
    def __init__(self, spec, scenes, sents, env, total=60.0):
        self.spec, self.scenes, self.sents, self.env, self.total = spec, scenes, sents, env, total
        self.cast = spec["cast"]
        self.events = self.collect_events()

    def collect_events(self):
        ev = [(0.0, "whoosh")]
        for si, sc in enumerate(self.spec["scenes"]):
            s0 = self.scenes[si][0]
            if si:
                ev.append((max(0, s0 - 0.12), "whoosh"))
            for li, ln in enumerate(sc.get("lines", [])):
                first = next((q for q in self.sents if q["scene"] == si and q["line"] == li), None)
                if first is None:
                    continue
                if ln.get("bubble") and self.spec.get("bubble_pop", False):
                    ev.append((first["s"], "pop"))
                for cid, ch in ln.get("set", {}).items():
                    if ch.get("mood") == "shock":
                        ev.append((first["s"], "boom"))
            for p in sc.get("props", []):
                at = self.word_time(si, p.get("at", 0.15), s0 + 0.15)
                k = p["type"]
                if k == "chat":
                    ev.append((at, "ding"))
                elif k == "sms":
                    ev += [(at + 0.3, "ding"), (at + 0.9, "error")]
                elif k == "popup":
                    ev.append((at, "pop"))
                elif k == "warning":
                    ev.append((at, "buzz"))
                elif k == "compare":
                    ev.append((at, "ding"))
                elif k == "helpline":
                    ev.append((at, "ring"))
                elif k == "hearts":
                    ev.append((at, "sparkle"))
                elif k == "mg":
                    ev.append((max(0, at - 0.05), p.get("sfx", "whoosh_real"), 2))
                else:
                    ev.append((at, "pop"))
                if p.get("tap") is not None:
                    tt = self.word_time(si, p["tap"], None)
                    if tt is not None:
                        ev.append((tt, "click"))
            for c in sc.get("chars", []):
                if c.get("tap") is not None:
                    tt = self.word_time(si, c["tap"], None)
                    if tt is not None:
                        ev.append((tt, "click"))
            for x in sc.get("sfx", []):   # extra sound effects chosen in the spec
                ev.append((self.word_time(si, x.get("at", 0), s0), x["type"], 3))
        return self.thin(ev)

    def thin(self, ev):
        """Owner 3 Dec: sounds were piling on top of each other. Keep one sound at a time:
        spec-chosen > big moments > small ticks, at least `sfx_gap` s apart, max `max_sfx` per reel."""
        PRI = {"boom": 2, "buzz": 2, "ring": 2, "riser": 2, "heartbeat": 2, "ding": 1, "sparkle": 1, "error": 1,
               "whoosh": 0, "pop": 0, "click": 0, "coin": 0}
        LONG = {"riser": 1.3, "heartbeat": 2.4, "ring": 1.0, "boom": 0.9}
        gap = float(self.spec.get("sfx_gap", 1.6)); cap = int(self.spec.get("max_sfx", 12))
        cands = sorted(((e[2] if len(e) > 2 else PRI.get(e[1], 1), -e[0], e[0], e[1]) for e in ev), reverse=True)
        keep = []
        for pri, _, t, n in cands:
            if len(keep) >= cap:
                break
            if all(abs(t - kt) >= max(gap, LONG.get(kn, 0) if t > kt else LONG.get(n, 0)) for kt, kn in keep):
                keep.append((t, n))
        return sorted(keep)

    def shake(self, t):
        a = 0.0
        for e, n in self.events:
            if n in ("boom", "buzz") and 0 <= t - e < 0.3:
                a = max(a, (16 if n == "boom" else 10) * (1 - (t - e) / 0.3))
        return a

    def word_time(self, si, key, default):
        if isinstance(key, (int, float)):
            return self.scenes[si][0] + key
        if isinstance(key, str) and key.startswith("line:"):
            n = int(key[5:])
            for s in self.sents:
                if s["scene"] == si and s["line"] == n:
                    return s["s"] - 0.1
            return default
        if isinstance(key, str):
            for s in self.sents:
                if s["scene"] == si:
                    for w in s["words"]:
                        if w["t"].startswith(key) or key in w["t"]:
                            return w["s"]
        return default

    def level(self, t):
        i = int(t * FPS)
        return float(self.env[i]) if 0 <= i < len(self.env) else 0.0

    def speaking(self, t):
        for s in self.sents:
            if s["s"] <= t <= s["e"]:
                return s
        return None

    def frame_svg(self, t):
        si = next((i for i, (a, b) in enumerate(self.scenes) if a <= t < b), len(self.scenes) - 1)
        sc = self.spec["scenes"][si]
        s0, s1 = self.scenes[si]
        lt = t - s0
        sp = self.speaking(t)
        # states from line "set" overrides
        state = {c["id"]: dict(c) for c in sc.get("chars", [])}
        for s in self.sents:
            if s["scene"] == si and s["s"] <= t:
                ln = sc["lines"][s["line"]]
                for cid, ch in ln.get("set", {}).items():
                    if cid in state:
                        if ch.get("mood") and state[cid].get("mood") != ch["mood"] and ch["mood"] == "shock":
                            state[cid]["_hop_t"] = s["s"]
                        state[cid].update(ch)
        world = [bg(sc.get("bg", "room"), sc.get("dim", 0), t)]
        # props marked "behind": true (wall shadows…) go between background and characters; optional
        # "sway": degrees (rocks round "pivot" [x, y]) and "slide": [dx, dy, seconds] (glides in from that offset)
        for p in (q for q in sc.get("props", []) if q.get("behind")):
            at = self.word_time(si, p.get("at", -1), s0)
            until = self.word_time(si, p["until"], None) if p.get("until") is not None else None
            if t >= at and (until is None or t < until):
                px, py = p.get("pivot", [540, FLOOR])
                a = float(p.get("sway", 0)) * math.sin(t * 2.6 + px * 0.01)
                sdx, sdy, sd = p.get("slide", [0, 0, 1])
                k = 1 - ease_io((t - at) / max(0.05, sd))
                world.append(f'<g transform="translate({sdx*k:.1f},{sdy*k:.1f}) rotate({a:.2f},{px},{py})">{p["svg"]}</g>')
        # characters
        pos = {}
        for c in sc.get("chars", []):
            st = state[c["id"]]
            x, scl = st.get("x", 540), st.get("scale", 0.82)
            run = 0.0
            if st.get("enter") in ("left", "right"):
                p = ease_out(lt / 0.6)
                start = -250 if st["enter"] == "left" else W + 250
                x = start + (x - start) * p
                run = 1 - p
            pos[c["id"]] = (x, scl, st.get("pose", "stand"))
        for c in sc.get("chars", []):
            st = state[c["id"]]
            cs = self.cast.get(c["id"], {})
            sty = style_of({**cs, **{k: v for k, v in st.items() if k in ("top", "top_c", "wear", "glasses")}})
            sty["hold"] = st.get("hold")
            x, scl, pose = pos[c["id"]]
            if pose == "sleep":
                world.append(sleeper(c, sty, t, x, scl)); continue
            talking = sp is not None and sp["who"] == c["id"]
            talk = self.level(t) if talking else 0.0
            look = {"down": (0, 1), "left": (-1, 0), "right": (1, 0), "up": (0, -1), "front": (0, 0)}.get(st.get("look", "front"), (0, 0))
            if sp is not None and sp["who"] in pos and sp["who"] != c["id"] and st.get("look") != "down":
                look = (1 if pos[sp["who"]][0] > x else -1, 0)
            face = st.get("face", "left")
            if st.get("shiver"):
                x += st["shiver"] * math.sin(t * 46)
            hop = 0.0
            if "_hop_t" in st and 0 <= t - st["_hop_t"] < 0.35:
                hop = math.sin((t - st["_hop_t"]) / 0.35 * math.pi) * 45
            glow = 0
            tap = st.get("tap")
            if tap is not None:
                tt = self.word_time(si, tap, None)
                glow = 1 if tt is not None and tt <= t < tt + 0.3 else 0
            tilt = math.sin(t * 7) * 3 if talking else math.sin(t * 1.3 + x) * 1.2
            world.append(person(c, sty, t, x, scl, pose, st.get("mood", "smile"), st.get("arm", "down"), talk, look, face,
                                run if pose != "sit" else 0, hop, glow, tilt))
        # name tags
        for c in sc.get("chars", []):
            lab = self.cast.get(c["id"], {}).get("label")
            if lab and self.spec.get("tags", True) and state[c["id"]].get("tag", True) and pos[c["id"]][2] != "sleep":
                x = pos[c["id"]][0]
                if not state[c["id"]].get("enter") or lt > 0.6:
                    world.append(name_tag(x, FLOOR + 110, lab))
        # props ("mg" = full-screen cutaway, drawn over everything except the captions, not moved by the camera)
        full = []
        for p in (q for q in sc.get("props", []) if not q.get("behind")):
            at = self.word_time(si, p.get("at", 0.15), s0 + 0.15)
            until = self.word_time(si, p["until"], None) if p.get("until") is not None else None
            if t >= at and (until is None or t < until):
                tap = self.word_time(si, p["tap"], None) if p.get("tap") is not None else None
                if p["type"] == "wave":
                    p = {**p, "_lvl": self.level(t) if sp is not None and sp["who"] == p.get("voice") else 0.0}
                (full if p["type"] == "mg" else world).append(prop_svg(p, t, at, tap))
        # bubble for current spoken line (placed after the camera is known, in screen space)
        bub = None
        for s_ in self.sents:
            if s_["scene"] != si:
                continue
            ln = sc["lines"][s_["line"]]
            if not ln.get("bubble") or s_["who"] not in pos:
                continue
            same = [q for q in self.sents if q["scene"] == si and q["line"] == s_["line"]]
            if same[0] is not s_:
                continue
            a, b = same[0]["s"], same[-1]["e"] + 0.5
            if a - 0.05 <= t <= b:
                bub = (s_["who"], ln, a)
        # camera push-in
        z0, z1 = sc.get("zoom", [1.0, 1.06]) if isinstance(sc.get("zoom"), list) else (1.0, sc.get("zoom", 1.06))
        z = z0 + (z1 - z0) * ease_io(lt / max(0.1, s1 - s0))
        if sc.get("punch"):                     # hard punch-in on the cut: "punch": 0.15
            z += float(sc["punch"]) * (1 - ease_out(lt / 0.28))
        sh = self.shake(t)
        z += sh * 0.003
        dx, dy = sh * math.sin(t * 93), sh * math.cos(t * 71)
        fy = sc.get("focus_y", 1000)
        if bub is not None:
            land = self.spec.get("aspect") == "16:9"
            def scr(px, py):
                return 540 + (px - 540) * z, fy + (py - fy) * z
            faces, spk = [], None
            for cid, (px, pscl, ppose) in pos.items():
                if ppose == "sleep":
                    hx, hy, r = px - 200 * pscl, FLOOR - 330 * pscl, 110 * pscl
                else:
                    hx, hy, r = px, FLOOR + pscl * (-735 + (60 if ppose == "sit" else 0)), 112 * pscl
                sx, sy = scr(hx, hy)
                faces.append((sx, sy, r * z))
                if cid == bub[0]:
                    spk = faces[-1]
            # portrait: below the headline, above the captions; 16:9: inside the visible band
            top, bottom = (445, 1420) if not land else (175, 1330)
            x, y, w, h, lines, tip, side = place_bubble(bub[1].get("bubble_text", bub[1]["text"]), spk, faces, top, bottom)
            inv = f'translate(540,{fy}) scale({1/z:.4f}) translate(-540,{-fy})'
            world.append(f'<g transform="{inv}">' + bubble_draw(x, y, w, h, lines, bub[1].get("red", ""),
                                                               back((t - bub[2]) / 0.3), tip, side) + '</g>')
        hk = back(t / 0.35) if t < 0.35 else 1.0
        show_hd = t < float(self.spec.get("headline_until", 1e9)) and not full
        full = "".join(full)
        prog = clamp(t / self.total)
        body = [f'<g transform="translate({540+dx:.1f},{fy+dy:.1f}) scale({z:.4f}) translate(-540,{-fy})">' + "".join(world) + "</g>",
                horror_grade(self.spec, sc, t),
                full,
                pop(540, 260, hk, header(self.spec)) if show_hd else "",
                caption(self.sents, t, ytop=self.spec.get("caption_y", 1565)),
                f'<rect x="0" y="{H-16}" width="{W}" height="16" fill="#000" opacity="0.35"/>'
                f'<rect x="0" y="{H-16}" width="{W*prog:.1f}" height="16" fill="#FFD23F"/>']
        if si > 0 and lt < 0.22 and not self.spec.get("grade") and self.spec.get("flash", True):   # no white flash in horror reels (checker 16 Dec)
            body.append(f'<rect width="{W}" height="{H}" fill="#FFF" opacity="{1 - lt/0.22:.2f}"/>')
        if self.spec.get("aspect") == "16:9":
            return self.landscape(sc, world, z, dx, dy, fy, t, si, lt, prog)
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(body) + "</svg>"

    def landscape(self, sc, world, z, dx, dy, fy, t, si, lt, prog):
        """16:9 long-video mode (owner 3 Dec): same scene world, shown as a 1920x1080 stage.
        World band y 150..1560 is scaled to the full height; mirrored copies of the background
        fill the sides; badge top-left, captions at the bottom, no big headline (thumbnail does that)."""
        LW, LH, Y0, Y1 = 1920, 1080, 150, 1560
        k = LH / (Y1 - Y0)
        ox = (LW - W * k) / 2
        b = bg(sc.get("bg", "room"), sc.get("dim", 0))
        cam = f'translate({540+dx:.1f},{fy+dy:.1f}) scale({z:.4f}) translate(-540,{-fy})'
        stage = (f'<g transform="translate({ox:.1f},0) scale({k:.4f}) translate(0,{-Y0})">'
                 f'<g transform="translate(0,0) scale(-1,1)">{b}</g>'
                 f'<g transform="translate({2*W},0) scale(-1,1)">{b}</g>'
                 f'<g transform="{cam}">' + "".join(world) + '</g></g>')
        body = [stage]
        if self.spec.get("badge"):
            bd = self.spec["badge"]; bw = len(bd) * 18 + 90
            body.append(f'<rect x="{LW-bw-40}" y="28" width="{bw}" height="56" rx="28" fill="#E53935" stroke="{OL}" stroke-width="6"/>'
                        + txt(LW - bw / 2 - 40, 68, bd, 36, "#fff", None))
        cap = caption(self.sents, t, wrap=42, x=LW / 2, ybase=LH - 26, size=52, gap=62)
        body.append(cap)
        body.append(f'<rect x="0" y="{LH-10}" width="{LW}" height="10" fill="#000" opacity="0.35"/>'
                    f'<rect x="0" y="{LH-10}" width="{LW*prog:.1f}" height="10" fill="#FFD23F"/>')
        if si > 0 and lt < 0.22 and not self.spec.get("grade"):   # no white flash in horror reels (checker 16 Dec)
            body.append(f'<rect width="{LW}" height="{LH}" fill="#FFF" opacity="{1 - lt/0.22:.2f}"/>')
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{LW}" height="{LH}" viewBox="0 0 {LW} {LH}">' + "".join(body) + "</svg>"

SHOW = None

def render_one(args):
    i, d = args
    fn = os.path.join(d, f"f{i:05d}")
    open(fn + ".svg", "w", encoding="utf-8").write(SHOW.frame_svg(i / FPS))
    r = subprocess.run(["rsvg-convert", "-o", fn + ".png", fn + ".svg"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"rsvg failed frame {i}: {r.stderr[:300]}")
    os.remove(fn + ".svg")

def main():
    global SHOW
    spec_path, out = sys.argv[1], sys.argv[2]
    spec = json.load(open(spec_path, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(spec_path))
    install_fonts()
    audio, scenes, sents = build_audio(spec)
    total = len(audio) / SR
    step = SR // FPS
    n = len(audio) // step
    env = np.array([np.sqrt(np.mean(audio[i*step:(i+1)*step] ** 2)) for i in range(n)])
    env = np.clip(env / (np.percentile(env[env > 0.005], 90) + 1e-6 if (env > 0.005).any() else 1), 0, 1)
    SHOW = Show(spec, scenes, sents, env, total)
    nf = int(total * FPS)
    work = os.path.join("/tmp", "cartoon_frames_" + hashlib.md5(out.encode()).hexdigest()[:8])
    shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    if "--frames" in sys.argv:   # quick preview: contact sheet of chosen frames
        idx = [int(x) for x in sys.argv[sys.argv.index("--frames") + 1].split(",")]
        for i in idx:
            render_one((i, work))
        ins = sum((["-i", os.path.join(work, f"f{i:05d}.png")] for i in idx), [])
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", f"hstack=inputs={len(idx)},scale={min(2400, 360*len(idx))}:-1", out], check=True)
        print(f"sheet {out}  total {total:.2f}s  frames {nf}  scenes " + ", ".join(f"{a:.2f}-{b:.2f}" for a, b in scenes))
        return
    with Pool(os.cpu_count() or 2) as p:
        p.map(render_one, [(i, work) for i in range(nf)], chunksize=8)
    import wave
    wav = os.path.join(work, "voice.wav")
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
    fx = np.zeros(int(total * SRF) + SRF, np.float32)
    if spec.get("sfx", True):
        cache = {}
        for e, n in SHOW.events:
            if n not in cache:
                cache[n] = sfx(n) * GAIN.get(n, 0.5) * spec.get("sfx_volume", 0.7)
            a = int(e * SRF); seg = cache[n][:len(fx) - a]
            fx[a:a + len(seg)] += seg
    amb = spec.get("ambience")   # e.g. "amb_village" / "amb_night" — quiet background loop for the whole reel
    if amb:
        a = sfx_file(amb)
        if a is not None:
            a = np.tile(a, int(len(fx) / len(a)) + 1)[:len(fx)] * spec.get("ambience_volume", 0.07)
            fx += a
        else:
            print(f"WARNING: ambience '{amb}' not found")
    fxw = os.path.join(work, "fx.wav")
    with wave.open(fxw, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SRF)
        w.writeframes((np.clip(fx, -1, 1) * 32767).astype(np.int16).tobytes())
    music = spec.get("music")
    cmd = ["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(work, "f%05d.png"), "-i", wav, "-i", fxw]
    if music:
        mp = music if os.path.isabs(music) else (os.path.join(ROOT, music) if os.path.exists(os.path.join(ROOT, music)) else os.path.join(base, music))
        vol = spec.get("music_volume", 0.10) * 1.4   # soft bed, ducked well under the voice
        # "music_duck": "light" (torko v2) keeps the beat audible under the voice; default = old deep duck (music almost gone while anyone talks)
        duck = "threshold=0.05:ratio=3:attack=15:release=220" if spec.get("music_duck") == "light" else "threshold=0.012:ratio=12:attack=10:release=600"
        cmd += ["-stream_loop", "-1", "-i", mp, "-filter_complex",
                "[1:a]aresample=44100,aformat=channel_layouts=stereo,asplit=3[v][vsc][vsc2];"
                f"[3:a]aresample=44100,aformat=channel_layouts=stereo,volume={vol:.3f},atrim=0:{total:.2f},afade=t=out:st={max(0, total-1.2):.2f}:d=1.2[m0];"
                f"[m0][vsc]sidechaincompress={duck}[m];"
                "[2:a]aresample=44100,aformat=channel_layouts=stereo[fx0];"
                "[fx0][vsc2]sidechaincompress=threshold=0.02:ratio=4:attack=5:release=300[fx];"
                "[v][m][fx]amix=inputs=3:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[a]",
                "-map", "0:v", "-map", "[a]"]
    else:
        cmd += ["-filter_complex", "[1:a]aresample=44100[v];[2:a]aresample=44100[fx];[v][fx]amix=inputs=2:normalize=0,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[a]",
                "-map", "0:v", "-map", "[a]"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
            "-t", f"{total:.2f}", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    json.dump({"duration": round(total, 2), "scenes": scenes, "sentences": sents}, open(out + ".timing.json", "w"), ensure_ascii=False)
    shutil.rmtree(work, ignore_errors=True)
    print(f"OK {out}  {total:.2f}s  {nf} frames")

if __name__ == "__main__":
    main()
