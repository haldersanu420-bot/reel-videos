import json
# নিশির ডাক পর্ব ৯ — morning producer 16 Dec 2026. Audio files live in the work folder (not the repo).
W = "/home/claude/work-n9/"
FLOOR = 1300
def words(lst, k=1.0): return [{"text": t, "start": round(s * k, 3), "end": round(e * k, 3)} for t, s, e in lst]
def P(svg, **k): return {"type": "svg", "cx": 0, "cy": 0, "svg": svg, "at": -1, **k}
def B(svg, **k): return P(svg, behind=True, **k)
# plain wall (covers the stock window + calendar) with one small moonlit window, top right
WALL = ('<rect width="1080" height="1290" fill="#E0AE72"/>'
        + "".join(f'<rect x="{x}" y="0" width="45" height="1290" fill="#D6A265"/>' for x in range(0, 1080, 90))
        + '<rect x="850" y="250" width="170" height="210" rx="8" fill="#1B2350" stroke="#3A2614" stroke-width="12"/>'
          '<circle cx="960" cy="310" r="24" fill="#FFF3B0"/>'
          '<path d="M935,250 V460 M850,355 H1020" stroke="#3A2614" stroke-width="8"/>')
DIMW = '<rect width="1080" height="1920" fill="#120E26" opacity="0.35"/>'
INK = "#0B0714"
def shadow(x, hy, r, w, op=0.72, lean=0):
    """soft wall shadow: head + neck + shoulders running down to the floor line"""
    return (f'<g fill="{INK}" opacity="{op}" transform="rotate({lean},{x},1290)"><circle cx="{x}" cy="{hy}" r="{r}"/>'
            f'<path d="M{x-r*0.32},{hy+r*0.8} L{x-r*0.32},{hy+r*1.2} Q{x-w},{hy+r*1.35} {x-w},{hy+r*2.6} L{x-w*0.9},1290 '
            f'L{x+w*0.9},1290 L{x+w},{hy+r*2.6} Q{x+w},{hy+r*1.35} {x+r*0.32},{hy+r*1.2} L{x+r*0.32},{hy+r*0.8} Z"/></g>')
def tall(x, hy=520, op=0.88):   # the 4th: standing, thin, long neck, hanging arms, no face ever
    return (f'<g fill="{INK}" opacity="{op}"><path d="M{x-46},{hy} a46,60 0 1 1 92,0 a46,60 0 1 1 -92,0"/>'
            f'<path d="M{x-15},{hy+40} L{x-15},{hy+120} Q{x-82},{hy+130} {x-88},{hy+230} L{x-104},{hy+520} L{x-72},{hy+520} L{x-60},{hy+300} '
            f'L{x-58},1290 L{x+58},1290 L{x+60},{hy+300} L{x+72},{hy+520} L{x+104},{hy+520} L{x+88},{hy+230} Q{x+82},{hy+130} {x+15},{hy+120} L{x+15},{hy+40} Z"/></g>')
def lamp(x, y, s=1.0, lit=True, lean=0):
    glass = "#FFC766" if lit else "#39405A"
    fl = (f'<path d="M0,34 Q-24,4 0,-34 Q24,4 0,34" fill="#FFF3C0" transform="rotate({lean},0,34)"/>' if lit else '')
    halo = '<circle r="190" fill="#FFB347" opacity="0.22"/><circle r="110" fill="#FFD27A" opacity="0.28"/>' if lit else ''
    return (f'<g transform="translate({x},{y}) scale({s})">{halo}'
            '<path d="M-52,-60 Q0,-170 52,-60" fill="none" stroke="#23262B" stroke-width="9"/>'
            f'<ellipse rx="44" ry="58" fill="{glass}" stroke="#23262B" stroke-width="8"/>{fl}'
            '<rect x="-34" y="-84" width="68" height="28" rx="8" fill="#4A5058" stroke="#23262B" stroke-width="7"/>'
            '<rect x="-52" y="52" width="104" height="40" rx="10" fill="#4A5058" stroke="#23262B" stroke-width="7"/></g>')
WARM = {"dark": 0.36, "glow": [540, 980], "glow_color": "#FFB347"}
COLDW = '<rect width="1080" height="1920" fill="#22346E" opacity="0.62"/>'
COLD = {"dark": 0.45, "glow": [760, 560], "glow_color": "#9DB4FF"}
cast = {"dadu": {"type": "grandpa"}, "tumpa": {"type": "daughter"}, "bablu": {"type": "son"}, "nishi": {"type": "son"}}
SIT = dict(pose="sit", scale=0.6)
X4 = 660
three = [B(shadow(190, 700, 78, 125), sway=1.6, pivot=[190, 1290]), B(shadow(455, 700, 78, 125), sway=1.6, pivot=[455, 1290]),
         B(shadow(905, 700, 82, 120), sway=1.6, pivot=[905, 1290])]
def sitters(tl, dm, dl="front", bm="neutral", tarm="down"):
    return [{"id": "dadu", "x": 235, "mood": dm, "look": dl, **SIT}, {"id": "bablu", "x": 540, "mood": bm, "look": "front", **SIT},
            {"id": "tumpa", "x": 845, "mood": "shock", "look": tl, "arm": tarm, **SIT}]
def line(who, text, f, w, pb=0, pa=0.1):
    return {"who": who, "text": text, "pace": "normal", "pause_before": pb, "pause_after": pa, "audio": {"url": "file://" + W + f, "words": w}}
L1 = words([("আমরা", .16, .48), ("তো", .56, .72), ("তিনজন…", .8, 1.76), ("দেয়ালে", 2.08, 2.48), ("ছায়া", 2.56, 2.88), ("চারটে!", 2.96, 3.92)])
L2 = words([("কেউ", .08, .32), ("নড়বি", .4, .72), ("না…", .76, 1.28), ("আলোটো", 1.6, 1.92), ("নিভতে", 1.96, 2.24), ("দিস", 2.32, 2.48), ("না।", 2.52, 3.12)])
L3 = words([("ও", .08, .32), ("আজ", .64, .88), ("ডাকবে", .96, 1.28), ("না…", 1.32, 1.92), ("ও", 2.0, 2.08), ("ভেতরেই।", 2.16, 2.8)])
L4 = words([("টুম্পা…", .16, 1.44)], 1 / (0.96 * 1.04))
ARM = (f'<path d="M225,700 Q300,540 352,712" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round" opacity="0.95"/>'
       f'<path d="M346,700 l30,48 M350,696 l50,34 M342,704 l6,58" stroke="{INK}" stroke-width="13" stroke-linecap="round" opacity="0.95"/>')
spec = {"tags": False, "music": "music/suspense__night-vigil.mp3", "music_volume": 0.08, "ambience": "amb_night", "ambience_volume": 0.12,
 "premade_speed": 1.0, "pause_scale": 0.6, "cast": cast, "grade": WARM,
 "scenes": [
  {"bg": "room", "zoom": [1.0, 1.1], "focus_y": 900, "sfx": [{"type": "clock_creepy", "at": 0}],
   "chars": sitters("left", "worry", tarm="point"),
   "props": [B(WALL + DIMW)] + three + [B(tall(X4)), P(lamp(540, 1370))],
   "lines": [line("tumpa", "আমরা তো তিনজন… দেয়ালে ছায়া চারটে!", "l1.mp3", L1)]},
  {"bg": "room", "zoom": [1.05, 1.2], "focus_y": 850, "grade": {"dark": 0.42, "glow": [600, 800], "glow_color": "#FFB347"},
   "chars": [{"id": "dadu", "x": 400, "scale": 0.78, "pose": "sit", "mood": "shock", "look": "right", "face": "right", "arm": "up"}],
   "props": [B(WALL + DIMW), B(shadow(150, 560, 92, 140), sway=4, pivot=[150, 1290]), B(shadow(900, 640, 80, 120), sway=4, pivot=[900, 1290]),
             B(tall(730, 470)), P(lamp(560, 830, 0.85))],
   "lines": [line("dadu", "কেউ নড়বি না… আলোটো নিভতে দিস না।", "l2.mp3", L2)]},
  {"bg": "room", "zoom": [1.0, 1.16], "focus_y": 800, "sfx": [{"type": "whoosh_real", "at": "ভেতরেই"}],
   "chars": [{"id": "bablu", "x": 720, "scale": 0.8, "pose": "sit", "mood": "neutral", "look": "front"}],
   "props": [B(WALL + DIMW), B(shadow(455, 590, 92, 140), sway=0.8, pivot=[455, 1290]), B(tall(170, 480)),
             B(ARM, at="না…", slide=[-60, -170, 0.9]), P(lamp(400, 1370, lean=0), until="ভেতরেই"), P(lamp(400, 1370, 1.0, lean=48), at="ভেতরেই")],
   "lines": [line("bablu", "ও আজ ডাকবে না… ও ভেতরেই।", "l3.mp3", L3)]},
  {"bg": "room", "zoom": [1.1, 1.0], "focus_y": 900, "grade": COLD, "sfx": [{"type": "clock_creepy", "at": "line:0"}],
   "chars": sitters("left", "shock", "right"),
   "props": [B(WALL + COLDW), B(tall(X4, 520, 0.97)), P(lamp(540, 1370, lit=False))],
   "lines": [line("nishi", "টুম্পা…", "l4.mp3", L4, 0.35, 0.1)]}
 ]}
for s in spec["scenes"]:   # the two lamp states in scene 3 swap at one word: no pop-in
    s["dim"] = 0.35
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
print("ok")
