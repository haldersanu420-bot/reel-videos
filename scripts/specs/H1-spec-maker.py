"""H1 "শীতে চান" — first reel of the 7-day comedy run (rules/hashi-series.md). Copy for H2…H7.
Usage: python3 scripts/specs/H1-spec-maker.py <folder with l0.mp3 + l0.json (word times) …>  -> <folder>/cartoon.json"""
import json, os, sys
W = os.path.abspath(sys.argv[1]) + "/"
OL = "#2B2B2B"; S = f'stroke="{OL}" stroke-width="7" stroke-linejoin="round"'
WHO = ["mama", "mama", "ma", "mama", "dadu", "mama", "tumpa", "tumpa"]
words = [json.load(open(W + f"l{i}.json")) for i in range(len(WHO))]
TXT = [" ".join(w["text"] for w in ws) for ws in words]
def line(i, **k):
    return {"who": WHO[i], "text": TXT[i], "pace": "normal", "pause_before": 0, "pause_after": k.pop("after", 0.0),
            "audio": {"url": f"file://{W}l{i}.mp3", "words": words[i]}, **k}
def who(cid, mood, arm="down", x=540, scale=.95, **k): return {"id": cid, "x": x, "scale": scale, "mood": mood, "arm": arm, **k}
b = lambda a, c: f"burst:{a}:{c}"
MUG = f'<g transform="rotate(-58)"><path d="M-58,-46 L58,-46 L48,64 L-48,64 Z" fill="#E53935" {S}/><ellipse cx="0" cy="-46" rx="58" ry="17" fill="#6EC6F0" {S}/><path d="M56,-24 q44,8 34,50 q-8,22 -40,16" fill="none" stroke="{OL}" stroke-width="16"/></g>'
SOAP = f'<rect x="-88" y="-52" width="176" height="104" rx="44" fill="#F48FB1" {S}/><rect x="-54" y="-24" width="108" height="48" rx="22" fill="none" stroke="#C2185B" stroke-width="6"/><circle cx="-84" cy="-58" r="20" fill="#fff" opacity=".9" {S}/><circle cx="72" cy="-66" r="28" fill="#fff" opacity=".9" {S}/><circle cx="104" cy="-22" r="16" fill="#fff" opacity=".9" {S}/>'
def gamcha(w=210, h=330):
    v = "".join(f'<rect x="{x}" y="0" width="16" height="{h}" fill="#fff" opacity=".55"/>' for x in range(-w//2 + 20, w//2 - 10, 46))
    z = "".join(f'<rect x="{-w//2}" y="{y}" width="{w}" height="16" fill="#fff" opacity=".55"/>' for y in range(24, h, 52))
    return f'<rect x="{-w//2}" y="0" width="{w}" height="{h}" rx="10" fill="#D32F2F" {S}/>{v}{z}<rect x="{-w//2}" y="0" width="{w}" height="{h}" rx="10" fill="none" {S}/>' + "".join(f'<path d="M{x},{h} v26" stroke="{OL}" stroke-width="6"/>' for x in range(-w//2 + 8, w//2, 24))
CAP = (f'<path d="M-122,40 Q-132,-100 0,-104 Q132,-100 122,40 Z" fill="#1E88E5" {S}/><path d="M-124,36 Q0,-6 124,36 L124,72 Q0,28 -124,72 Z" fill="#FFD23F" {S}/><circle cx="0" cy="-116" r="30" fill="#FFD23F" {S}/>')
# the gag: a shivering towel in its own winter cap
COLD = (f'<g transform="translate(540,640)">{gamcha(470, 640)}<g transform="translate(0,-8) scale(2.05)">{CAP}</g>'
        + "".join(f'<circle cx="{d*85}" cy="250" r="40" fill="#fff" {S}/><circle cx="{d*85+4}" cy="258" r="16" fill="{OL}"/><path d="M{d*130},{186} L{d*50},{166}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>' for d in (-1, 1))
        + f'<path d="M-90,390 l30,-24 l30,24 l30,-24 l30,24 l30,-24 l30,24" fill="none" stroke="{OL}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/></g>'
        + f'<path d="M-40,640 Q540,600 1120,640" fill="none" stroke="{OL}" stroke-width="12"/>')
WINTER = {"top": "sweater", "top_c": "#7E57C2", "wear": ["cap", "muffler"]}
spec = {
 "headline": ["শীতে চান করার", "গোপন কায়দা!"], "headline_until": 2.3, "tags": False, "flash": False, "caption_y": 1440,
 "music": W + "music.mp3", "music_volume": 0.12, "premade_speed": 1.0, "pause_scale": 0.10, "sfx": False,
 "cast": {"mama": {"type": "uncle"}, "dadu": {"type": "grandpa"}, "tumpa": {"type": "daughter"}, "ma": {"type": "mom"}},
 "scenes": [
  {"bg": "bath", "zoom": [1.0, 1.1], "focus_y": 960, "punch": .12, "chars": [who("mama", "worry", [96, -15], 285, .96, face="right", shiver=5, hold=MUG, **WINTER)],
   "props": [{"type": "water", "at": -1, "x": 873, "y0": 886, "y1": 1190, "w": 34, "behind": False},
             {"type": "svg", "at": -1, "cx": 873, "cy": 1240, "svg": f'<path d="M770,1170 L976,1170 L950,1360 L796,1360 Z" fill="#1E88E5" {S}/><ellipse cx="873" cy="1170" rx="103" ry="24" fill="#6EC6F0" {S}/>'},
             {"type": "water", "at": 0.1, "x": 668, "y0": 800, "y1": 1390, "w": 46}], "lines": [line(0)]},
  {"bg": "bath", "zoom": [1.75, 1.95], "focus_y": 470, "punch": .2, "chars": [who("mama", "smile", [35, -15], 540, .95, look="front", **WINTER)],
   "props": [{"type": "svg", "at": 0.0, "cx": 540, "cy": 830, "svg": f'<g transform="translate(540,850) scale(1.15)">{SOAP}</g>'},
             {"type": "stamp", "at": "প্রমাণ", "text": "প্রমাণ নং ১", "x": 540, "y": 860, "size": 66, "rot": -9}], "lines": [line(1, after=.12)]},
  {"bg": "room", "zoom": [1.35, 1.5], "focus_y": 640, "punch": .22, "chars": [who("ma", "angry", [78, -15], 610, .95, hold=f'<g transform="translate(0,-14) scale(.92)">{gamcha()}</g>')], "lines": [line(2, after=.1)]},
  {"bg": "room", "zoom": [1.5, 1.6], "focus_y": 520, "punch": .15, "chars": [who("mama", "worry", "down", 540, .95, shiver=3, **WINTER)],
   "props": [{"type": "mg", "k": "scene", "at": "গামছারও", "until": "দিদি!", "scene_bg": b("#0D5C8C", "#1373AB"), "items": [{"type": "sway", "at": 0, "amp": 9, "deg": 1.6, "hz": 9, "cx": 540, "cy": 640, "svg": COLD}]}], "lines": [line(3, after=.18)]},
  {"bg": "veranda", "zoom": [1.8, 1.95], "focus_y": 470, "punch": .15, "chars": [who("dadu", "neutral", "explain", 540, .95)], "lines": [line(4, after=.12)]},
  {"bg": b("#C75B12", "#DE6E1E"), "zoom": [1.62, 1.78], "focus_y": 520, "punch": .25, "chars": [who("mama", "happy", "up", 540, .95, **WINTER)], "lines": [line(5, after=.1)]},
  {"bg": b("#6A1B9A", "#7B28AD"), "zoom": [1.6, 1.72], "focus_y": 480, "punch": .2, "chars": [who("tumpa", "happy", "point", 560, .95)],
   "props": [{"type": "mg", "k": "slip", "at": "পা", "hit": .96, "who": {"type": "uncle"}}], "lines": [line(6, after=.75)]},
  {"bg": "veranda", "zoom": [1.0, 1.06], "focus_y": 900, "punch": .15, "chars": [who("tumpa", "happy", "explain", 250, .78), who("mama", "sad", "down", 560, .8, look="down", shiver=4, **WINTER), who("dadu", "happy", "down", 860, .78)],
   "props": [{"type": "mg", "k": "cta", "at": "কমেন্টে", "bg": ["#173A8C", "#1F4AAE"], "items": ["কমেন্টে নাম", "লাইক", "ফলো"], "step": .6}], "lines": [line(7)]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
