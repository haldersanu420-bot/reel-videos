"""H1 "সান্তা মামা" (Fri 25 Dec, Christmas) — rules/hashi-series.md.
Usage: python3 scripts/specs/H1-spec-maker.py <folder with l0.mp3 + l0.json …>  -> <folder>/cartoon.json"""
import json, os, sys
W = os.path.abspath(sys.argv[1]) + "/"
OL = "#2B2B2B"; S = f'stroke="{OL}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
WHO = ["mama", "bablu", "mama", "dadu", "mama", "ma", "tumpa", "mama", "bablu"]
words = [json.load(open(W + f"l{i}.json")) for i in range(len(WHO))]
def line(i, **k):
    return {"who": WHO[i], "text": " ".join(w["text"] for w in words[i]), "pace": "normal", "pause_before": 0, "pause_after": k.pop("after", 0.0),
            "audio": {"url": f"file://{W}l{i}.mp3", "words": words[i]}, **k}
def who(cid, mood, arm="down", x=540, scale=.95, **k): return {"id": cid, "x": x, "scale": scale, "mood": mood, "arm": arm, **k}
b = lambda a, c: f"burst:{a}:{c}"
g = lambda x, y, z, s, r=0: f'<g transform="translate({x},{y}) rotate({r}) scale({z})">{s}</g>'
SACK = (f'<path d="M-150,-120 Q-250,40 -190,190 Q0,250 190,190 Q250,40 150,-120 Z" fill="#B5473C" {S}/><path d="M-165,-120 Q0,-70 165,-120 Q150,-190 90,-180 Q0,-150 -90,-180 Q-150,-190 -165,-120 Z" fill="#8E2F27" {S}/>'
        f'<path d="M-158,-112 Q0,-56 158,-112" fill="none" stroke="#FFD23F" stroke-width="20"/><rect x="-60" y="10" width="120" height="110" rx="12" fill="#C9665B" {S}/><path d="M-60,40 l24,0 M-60,80 l24,0 M60,40 l-24,0 M60,80 l-24,0" stroke="#fff" stroke-width="7"/>')
SPECS = f'<circle cx="-120" cy="0" r="92" fill="#D8F1FA" fill-opacity=".85" stroke="{OL}" stroke-width="22"/><circle cx="120" cy="0" r="92" fill="#D8F1FA" fill-opacity=".85" stroke="{OL}" stroke-width="22"/><path d="M-30,-14 Q0,-44 30,-14 M-212,-10 L-280,-60 M212,-10 L280,-60" fill="none" stroke="{OL}" stroke-width="22" stroke-linecap="round"/><path d="M-160,-40 l44,-24 M80,-40 l44,-24" stroke="#fff" stroke-width="14" stroke-linecap="round"/><path d="M-150,40 l36,-30 l18,30 l30,-26" fill="none" stroke="#78909C" stroke-width="6"/>'
UMB = (f'<path d="M-250,20 Q-240,-210 0,-220 Q240,-210 250,20 Q190,-30 125,20 Q62,-30 0,20 Q-62,-30 -125,20 Q-190,-30 -250,20 Z" fill="#3949AB" {S}/><path d="M-125,20 Q-100,-140 0,-220 Q100,-140 125,20" fill="none" stroke="{OL}" stroke-width="7"/>'
       f'<path d="M0,-220 L0,-256 M0,0 L0,230 Q0,290 -50,290 Q-96,290 -94,244" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round"/><rect x="60" y="-116" width="74" height="60" rx="8" fill="#FFD23F" {S}/><path d="M72,-100 l50,0 M72,-76 l50,0" stroke="{OL}" stroke-width="5" stroke-dasharray="8 7"/>')
KHUNTI = f'<rect x="-14" y="-40" width="28" height="210" rx="14" fill="#8A5A34" {S}/><path d="M-60,-170 L60,-170 L48,-40 L-48,-40 Z" fill="#CFD8DC" {S}/>'
REMOTE = f'<rect x="-46" y="-130" width="92" height="260" rx="24" fill="#37474F" {S}/><circle cx="0" cy="-88" r="17" fill="#E53935"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#fff"/>' for x in (-22, 0, 22) for y in (-36, -4, 28, 60, 92))
CHARGER = f'<rect x="-44" y="-60" width="88" height="96" rx="16" fill="#fff" {S}/><path d="M-20,-60 l0,-34 M20,-60 l0,-34" stroke="#90A4AE" stroke-width="14"/><path d="M0,36 Q0,110 70,96 Q140,80 116,150" fill="none" stroke="{OL}" stroke-width="12"/>'
CHAPPAL = f'<ellipse cx="0" cy="0" rx="62" ry="140" fill="#1E88E5" {S}/><path d="M0,-70 Q-60,-20 -56,50 M0,-70 Q60,-20 56,50" fill="none" stroke="#FFD23F" stroke-width="22"/>'
MUGG = f'<path d="M-64,-70 L64,-70 L54,80 L-54,80 Z" fill="#43A047" {S}/><path d="M62,-40 q54,8 40,64 q-10,24 -46,18" fill="none" stroke="{OL}" stroke-width="16"/>'
SANTA = {"top": "sweater", "top_c": "#D32F2F", "wear": ["santa", "beard", "coat"]}
def gift(svg, z, at, until, title, stamp, bgc, st_at):
    return {"type": "mg", "k": "scene", "at": at, "until": until, "scene_bg": b(*bgc), "title": title, "title_size": 104,
            "items": [{"type": "sway", "at": 0, "amp": 0, "deg": 4, "hz": .9, "cx": 540, "cy": 860, "svg": g(540, 860, z, svg)}]
                     + ([{"type": "stamp", "at": st_at, "text": stamp, "x": 540, "y": 1240, "size": 88}] if stamp else [])}
JUNK = [(SPECS, .62, 250, 760, -12), (UMB, .8, 780, 720, 14), (KHUNTI, 1.15, 200, 1120, -20), (REMOTE, 1.0, 470, 1090, 10), (CHAPPAL, .95, 860, 1160, 24), (CHARGER, 1.25, 640, 1240, -8), (MUGG, 1.15, 520, 790, 6)]
spec = {
 "headline": ["সান্তা এসেছে!", "ঝুলিতে কী আছে?!"], "headline_until": 2.4, "tags": False, "flash": False, "caption_y": 1440,
 "music": W + "music.mp3", "music_volume": 0.12, "premade_speed": 1.0, "pause_scale": 0.10, "sfx": False,
 "cast": {"mama": {"type": "uncle"}, "dadu": {"type": "grandpa", "glasses": False}, "tumpa": {"type": "daughter"}, "ma": {"type": "mom"}, "bablu": {"type": "son"}},
 "scenes": [
  {"bg": "xmas", "zoom": [1.04, 1.16], "focus_y": 1080, "punch": .12, "chars": [who("mama", "happy", [125, -15], 350, .92, **SANTA)],
   "props": [{"type": "sway", "at": -1, "amp": 5, "deg": 2.5, "hz": 2.2, "cx": 735, "cy": 1300, "svg": g(735, 1130, 1.0, SACK)}], "lines": [line(0)]},
  {"bg": b("#146B3A", "#1A8449"), "zoom": [1.7, 1.9], "focus_y": 500, "punch": .25, "chars": [who("bablu", "happy", "up", 540, .9)], "lines": [line(1)]},
  {"bg": "xmas", "zoom": [1.6, 1.72], "focus_y": 520, "punch": .15, "chars": [who("mama", "smile", [55, -15], 540, .95, **SANTA)],
   "props": [gift(SPECS, 1.35, "একটা", None, "দাদুর উপহার!", None, ("#C75B12", "#DE6E1E"), 0)], "lines": [line(2, after=.1)]},
  {"bg": "xmas", "zoom": [1.8, 1.95], "focus_y": 470, "punch": .2, "chars": [who("dadu", "angry", "point", 540, .95)],
   "props": [gift(SPECS, 1.35, "পুজোয়", None, "", "পুজো থেকে নিখোঁজ!", ("#8E1B1B", "#A82424"), .25)], "lines": [line(3, after=.1)]},
  {"bg": "xmas", "zoom": [1.6, 1.72], "focus_y": 520, "punch": .15, "chars": [who("mama", "smile", [55, -15], 540, .95, **SANTA)],
   "props": [gift(UMB, 1.35, "একটা", None, "দিদির উপহার!", None, ("#173A8C", "#1F4AAE"), 0)], "lines": [line(4, after=.1)]},
  {"bg": "xmas", "zoom": [1.7, 1.85], "focus_y": 500, "punch": .25, "chars": [who("ma", "angry", "up", 540, .95)],
   "props": [gift(UMB, 1.35, "দু'বছর", None, "", "২ বছর নিখোঁজ!", ("#8E1B1B", "#A82424"), .25)], "lines": [line(5, after=.12)]},
  {"bg": b("#6A1B9A", "#7B28AD"), "zoom": [1.6, 1.75], "focus_y": 480, "punch": .2, "chars": [who("tumpa", "happy", "point", 560, .95)],
   "props": [{"type": "mg", "k": "scene", "at": "সব", "until": "ফেরত", "scene_bg": b("#C75B12", "#DE6E1E"), "title": "সব আমাদের!", "title_size": 120,
              "items": [{"type": "toss", "at": .02 + i * .1, "x": x, "y": -260, "dx": 0, "dy": y + 260, "rot": 360 + r if i % 2 else r - 360, "dur": .42, "scale": z, "svg": s} for i, (s, z, x, y, r) in enumerate(JUNK)]}], "lines": [line(6, after=.1)]},
  {"bg": "xmas", "zoom": [1.7, 1.85], "focus_y": 520, "punch": .25, "chars": [who("mama", "worry", "explain", 540, .95, shiver=2, **{**SANTA, "wear": ["santa", "coat"]})],
   "props": [{"type": "toss", "at": .12, "x": 540, "y": 600, "dx": 110, "dy": 900, "rot": 130, "dur": .8, "scale": .95, "svg": "BEARD"}], "lines": [line(7, after=.45)]},
  {"bg": "xmas", "zoom": [1.0, 1.06], "focus_y": 900, "punch": .15, "chars": [who("bablu", "happy", "up", 190, .66), who("mama", "sad", "down", 440, .78, look="down", **{**SANTA, "wear": ["santa", "coat"]}), who("ma", "angry", "down", 700, .78), who("dadu", "neutral", "down", 930, .74)],
   "props": [{"type": "mg", "k": "cta", "at": "কমেন্টে", "bg": ["#146B3A", "#1A8449"], "items": ["কমেন্টে নাম", "লাইক", "ফলো"], "step": .6}], "lines": [line(8)]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
