"""H2 "মেলার মাইক" (Sat 26 Dec, mela season) — rules/hashi-series.md. Pattern: H1/H4 spec makers.
Usage: python3 scripts/specs/H2-spec-maker.py <folder with l0.mp3 + l0.json …>  -> <folder>/cartoon.json
Mic lines (l0, l2, l3 = বাবার ভয়েস) are filtered after tools/tighten.py: highpass=350,lowpass=3400,aecho=0.6:0.5:90:0.25"""
import json, os, sys
W = os.path.abspath(sys.argv[1]) + "/"
OL = "#2B2B2B"; S = f'stroke="{OL}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
WHO = ["mic", "ma", "mic", "mic", "mama", "bablu", "dadu", "tumpa"]
words = [json.load(open(W + f"l{i}.json")) for i in range(len(WHO))]
def line(i, **k):
    return {"who": WHO[i], "text": " ".join(w["text"] for w in words[i]), "pace": "normal", "pause_before": 0, "pause_after": k.pop("after", 0.0),
            "audio": {"url": f"file://{W}l{i}.mp3", "words": words[i]}, **k}
def who(cid, mood, arm="down", x=540, scale=.95, **k): return {"id": cid, "x": x, "scale": scale, "mood": mood, "arm": arm, **k}
b = lambda a, c: f"burst:{a}:{c}"
g = lambda x, y, z, s, r=0: f'<g transform="translate({x},{y}) rotate({r}) scale({z})">{s}</g>'

# ---- the fair at dusk: ferris wheel, string lights, stalls (absolute coords, floor y = 1300)
def stall(x, w, c1, c2):
    st = "".join(f'<path d="M{x + i*w/6:.0f},900 L{x + (i+1)*w/6:.0f},900 L{x + (i+1)*w/6 + 8:.0f},990 L{x + i*w/6 - 8:.0f},990 Z" fill="{c1 if i % 2 else c2}" {S}/>' for i in range(6))
    return (f'<rect x="{x+10}" y="980" width="{w-20}" height="320" fill="#6D4C41" {S}/><rect x="{x+30}" y="1010" width="{w-60}" height="150" fill="#FFE9A8" {S}/>'
            + "".join(f'<circle cx="{x + 60 + j*44}" cy="1120" r="18" fill="{("#E53935", "#FFD23F", "#43A047", "#3B8FD9")[j % 4]}" stroke="{OL}" stroke-width="5"/>' for j in range(int((w - 90) // 44)))
            + st + f'<path d="M{x},900 L{x+w},900" stroke="{OL}" stroke-width="9"/>')
WHEEL = (f'<g transform="translate(250,640)">' + "".join(f'<path d="M0,0 L{260*__import__("math").cos(a/8*6.2832):.0f},{260*__import__("math").sin(a/8*6.2832):.0f}" stroke="#B0BEC5" stroke-width="9"/>' for a in range(8))
         + f'<circle r="260" fill="none" stroke="#CFD8DC" stroke-width="16"/><circle r="260" fill="none" stroke="{OL}" stroke-width="4"/><circle r="30" fill="#FFD23F" {S}/>'
         + "".join(f'<rect x="{260*__import__("math").cos(a/8*6.2832)-34:.0f}" y="{260*__import__("math").sin(a/8*6.2832)-10:.0f}" width="68" height="56" rx="12" fill="{("#E53935", "#FFD23F", "#43A047", "#3B8FD9")[a % 4]}" {S}/>' for a in range(8))
         + f'<path d="M-30,20 L-170,660 M30,20 L170,660" stroke="#90A4AE" stroke-width="22"/></g>')
LIGHTS = (f'<path d="M-20,330 Q270,430 540,340 T1100,330" fill="none" stroke="{OL}" stroke-width="6"/>'
          + "".join(f'<circle cx="{30 + i*95}" cy="{352 + 40*__import__("math").sin(i*1.1+.5):.0f}" r="15" fill="{("#FFD23F", "#FF7043", "#66BB6A", "#4FC3F7")[i % 4]}" stroke="{OL}" stroke-width="4"/>' for i in range(12)))
MELA = (f'<rect width="1080" height="1300" fill="#2A2266"/><rect y="760" width="1080" height="540" fill="#3B2E7E"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>' for x, y in ((120, 170), (420, 120), (690, 210), (980, 150), (840, 300), (560, 260)))
        + WHEEL + LIGHTS + stall(-40, 400, "#E53935", "#FFF3E0") + stall(380, 360, "#1E88E5", "#FFF3E0") + stall(760, 360, "#43A047", "#FFF3E0")
        + f'<rect y="1290" width="1080" height="630" fill="#A1764B"/><rect y="1290" width="1080" height="14" fill="{OL}" opacity=".5"/>'
        + "".join(f'<ellipse cx="{x}" cy="{y}" rx="44" ry="10" fill="#8B5E34"/>' for x, y in ((120, 1450), (520, 1580), (900, 1500), (300, 1780), (820, 1820))))
BG = {"type": "svg", "behind": True, "at": -1, "svg": MELA}
# ---- props
HORN = (f'<path d="M965,420 L965,1300" stroke="#78909C" stroke-width="26"/><path d="M965,420 L965,1300" stroke="{OL}" stroke-width="5" opacity=".5"/>'
        f'<g transform="rotate(-22,965,470)"><path d="M985,440 L985,500 L700,590 L700,350 Z" fill="#CFD8DC" {S}/><ellipse cx="700" cy="470" rx="40" ry="120" fill="#455A64" {S}/>'
        f'<rect x="960" y="425" width="60" height="90" rx="14" fill="#90A4AE" {S}/></g>'
        )
QMARK = f'<path d="M-40,-50 Q-40,-100 0,-100 Q46,-100 46,-56 Q46,-22 0,0 L0,34" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><circle cx="0" cy="80" r="16" fill="#fff"/>'
POSTER = (f'<g transform="translate(40,0) rotate(-4,215,730)"><rect x="50" y="500" width="330" height="460" rx="10" fill="#FFF8E1" {S}/><rect x="50" y="500" width="330" height="96" rx="10" fill="#E53935" {S}/>'
          f'<circle cx="215" cy="720" r="88" fill="#263238" {S}/><path d="M160,752 Q190,728 215,748 Q240,728 270,752 Q240,770 215,760 Q190,770 160,752 Z" fill="#fff" {S}/>'
          f'<g transform="translate(215,700) scale(.55)">{QMARK}</g><path d="M120,960 Q120,830 215,815 Q310,830 310,960" fill="#3BAA6E" {S}/>'
          f'<path d="M330,830 Q338,720 322,640" fill="none" stroke="{OL}" stroke-width="5"/><ellipse cx="322" cy="600" rx="34" ry="44" fill="#E53935" {S}/></g>')
BALLOON = (f'<path d="M0,0 Q-24,-80 0,-150 Q24,-215 0,-250" fill="none" stroke="{OL}" stroke-width="6"/>'
           f'<ellipse cx="0" cy="-340" rx="88" ry="108" fill="#E53935" {S}/><path d="M-12,-232 L12,-232 L0,-250 Z" fill="#E53935" {S}/><ellipse cx="-32" cy="-380" rx="18" ry="30" fill="#fff" opacity=".6"/>')
JILIPI = (f'<path d="M0,0 m-12,0 a12,12 0 1,1 24,0 a24,24 0 1,1 -48,0 a36,36 0 1,1 72,0 a48,48 0 1,1 -96,0" fill="none" stroke="{OL}" stroke-width="30" stroke-linecap="round"/>'
          f'<path d="M0,0 m-12,0 a12,12 0 1,1 24,0 a24,24 0 1,1 -48,0 a36,36 0 1,1 72,0 a48,48 0 1,1 -96,0" fill="none" stroke="#F39C12" stroke-width="17" stroke-linecap="round"/>')
def hidehead(cx, cy, r=150): return {"type": "svg", "at": -1, "cx": cx, "cy": cy, "svg": f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#15102E" stroke="#000" stroke-width="8"/>' + g(cx, cy - 10, 1.1, QMARK)}
def tears(x0, y0, scl, at=-1):     # two little fountains from the eyes
    return [{"type": "water", "at": at, "x": x0 + d * 44 * scl, "y0": y0, "y1": y0 + 230 * scl, "w": 16} for d in (-1, 1)]
BOOTH = (f'<rect width="1080" height="1300" fill="#FFF3E0"/>' + "".join(f'<rect x="{x}" y="0" width="90" height="1300" fill="#E53935"/>' for x in range(0, 1080, 180))
         + f'<rect y="1290" width="1080" height="630" fill="#A1764B"/><rect y="1290" width="1080" height="14" fill="{OL}" opacity=".5"/>')
MICSTAND = f'<path d="M800,1300 L800,880" stroke="#455A64" stroke-width="18"/><ellipse cx="800" cy="1300" rx="80" ry="18" fill="#455A64" {S}/><rect x="768" y="800" width="64" height="110" rx="32" fill="#263238" {S}/><path d="M778,830 l44,0 M778,858 l44,0" stroke="#90A4AE" stroke-width="6"/>'
STOOL = f'<rect x="330" y="1210" width="280" height="34" rx="12" fill="#8D6E63" {S}/><path d="M360,1244 L340,1300 M580,1244 L600,1300" stroke="{OL}" stroke-width="14"/>'
BAG = (f'<path d="M110,720 L970,720 L930,1330 L150,1330 Z" fill="#C8955A" {S}/><path d="M110,720 l40,-16 l40,16 l40,-16 l40,16 l40,-16 l40,16 l40,-16 l40,16 l40,-16 l40,16 l40,-16 l40,16 l40,-16 l40,16 l40,-16 l40,16 l40,-16 l40,16 l40,-16 l40,16 l40,-16 l20,8" fill="#C8955A" {S}/>'
       + f'<path d="M300,800 L280,1260 M780,800 L800,1260" stroke="#A97A44" stroke-width="8"/>')
MAMA_FAIR = {"hold": BALLOON}
spec = {
 "headline": ["মেলায় হারিয়ে গেছে", "একজন!"], "headline_until": 2.4, "tags": False, "flash": False, "caption_y": 1440,
 "music": W + "music.mp3", "music_volume": 0.12, "premade_speed": 1.0, "pause_scale": 0.10, "sfx": False,
 "cast": {"mic": {"type": "man"}, "mama": {"type": "uncle"}, "dadu": {"type": "grandpa"}, "tumpa": {"type": "daughter"}, "ma": {"type": "mom"}, "bablu": {"type": "son"}},
 "scenes": [
  {"bg": "#2A2266", "zoom": [1.14, 1.2], "focus_y": 1000, "punch": .1, "chars": [who("ma", "worry", [20, -165], 560, .72, look="up"), who("bablu", "shock", "down", 790, .62, look="up")],
   "props": [BG, {"type": "svg", "behind": True, "at": -1, "svg": POSTER}, {"type": "sway", "at": -1, "amp": 7, "deg": 1.2, "hz": 6, "cx": 820, "cy": 480, "svg": HORN}], "lines": [line(0, after=.1)]},
  {"bg": "#2A2266", "zoom": [1.7, 1.85], "focus_y": 520, "punch": .2, "chars": [who("ma", "sad", [165, -15], 540, .95)], "props": [BG], "lines": [line(1, after=.1)]},
  {"bg": "#2A2266", "dim": .35, "zoom": [1.28, 1.36], "focus_y": 760, "punch": .2, "chars": [who("mama", "sad", [120, -15], 540, .95, **MAMA_FAIR)],
   "props": [BG, hidehead(540, 600)], "lines": [line(2, after=.1)]},
  {"bg": "#2A2266", "zoom": [1.3, 1.42], "focus_y": 760, "punch": .25, "chars": [who("mama", "sad", [120, -60], 540, .95, **MAMA_FAIR)],
   "props": [BG, {**hidehead(540, 600), "until": "আটচল্লিশ"}, *tears(540, 615, .95, "আটচল্লিশ"),
             {"type": "svg", "at": "আটচল্লিশ", "cx": 813, "cy": 860, "svg": g(813, 860, 1.0, JILIPI)},
             {"type": "svg", "at": "আটচল্লিশ", "cx": 600, "cy": 680, "svg": f'<path d="M596,660 q10,30 0,70 q-6,18 6,24" fill="none" stroke="#F39C12" stroke-width="14" stroke-linecap="round"/><circle cx="602" cy="760" r="10" fill="#F39C12"/>'},
             {"type": "stamp", "at": "আটচল্লিশ", "text": "বয়স ৪৮!", "x": 540, "y": 1010, "size": 104, "rot": -8},
             {"type": "svg", "at": "গোঁফ", "cx": 540, "cy": 650, "svg": f'<ellipse cx="540" cy="672" rx="96" ry="36" fill="none" stroke="#FFD23F" stroke-width="12"/><path d="M780,520 L650,620" stroke="#FFD23F" stroke-width="16" stroke-linecap="round"/><path d="M650,620 l50,-6 M650,620 l14,-46" stroke="#FFD23F" stroke-width="16" stroke-linecap="round"/>'}],
   "lines": [line(3, after=.15)]},
  {"bg": "#FFF3E0", "zoom": [1.25, 1.35], "focus_y": 820, "punch": .2, "chars": [who("mama", "sad", "wave", 470, .9, pose="sit", **MAMA_FAIR)],
   "props": [{"type": "svg", "behind": True, "at": -1, "svg": BOOTH + STOOL}, {"type": "svg", "behind": True, "at": -1, "svg": MICSTAND},
             {"type": "stamp", "at": -1, "text": "ঘোষণা কেন্দ্র", "x": 540, "y": 330, "size": 80, "rot": 0, "color": "#1565C0"}, *tears(470, 1300 - 675 * .9 + 14, .9)],
   "lines": [line(4, after=.1)]},
  {"bg": b("#146B3A", "#1A8449"), "zoom": [1.65, 1.8], "focus_y": 500, "punch": .25, "chars": [who("bablu", "shock", "point", 560, .9)], "lines": [line(5, after=.1)]},
  {"bg": "#2A2266", "zoom": [1.12, 1.2], "focus_y": 760, "punch": .2,
   "chars": [who("dadu", "smile", "down", 290, .84, look="right"), who("ma", "worry", "down", 540, .84, look="left"), who("bablu", "smile", "down", 790, .84, look="left")],
   "props": [BG, {"type": "svg", "at": -1, "cx": 540, "cy": 1000, "svg": BAG + g(415, 718, .8, JILIPI) + g(665, 712, .8, JILIPI, 40) + g(925, 705, .7, JILIPI, -20)},
             {"type": "stamp", "at": -1, "text": "জিলিপি", "x": 540, "y": 1040, "size": 110, "rot": -5, "color": "#8D4E1A"}], "lines": [line(6, after=.3)]},
  {"bg": "#2A2266", "zoom": [1.0, 1.06], "focus_y": 900, "punch": .15, "chars": [who("tumpa", "happy", "explain", 250, .78), who("mama", "sad", [120, -15], 560, .8, look="down", **MAMA_FAIR), who("dadu", "happy", "down", 860, .78)],
   "props": [BG, {"type": "mg", "k": "cta", "at": "কমেন্টে", "bg": ["#173A8C", "#1F4AAE"], "items": ["কমেন্টে নাম", "লাইক", "ফলো"], "step": .6}], "lines": [line(7)]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
