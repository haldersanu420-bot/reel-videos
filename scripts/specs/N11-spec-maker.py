import json
# নিশির ডাক পর্ব ১১ — morning producer 17 Dec 2026. Audio files live in the work folder (not the repo).
W = "/home/claude/work-n11/"
OL = "#2B2B2B"
def words(lst, k=1.0): return [{"text": t, "start": round(s * k, 3), "end": round(e * k, 3)} for t, s, e in lst]
def P(svg, **k): return {"type": "svg", "cx": 0, "cy": 0, "svg": svg, "at": -1, **k}
def B(svg, **k): return P(svg, behind=True, **k)
# ---- foggy night yard seen from the veranda
SKY = ('<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26306B"/><stop offset="0.6" stop-color="#5C6BA8"/><stop offset="1" stop-color="#8C9AC8"/></linearGradient>'
       '<filter id="bl" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="26"/></filter></defs>'
       '<rect x="-60" y="-60" width="1200" height="2040" fill="url(#sk)"/>'
       '<circle cx="830" cy="400" r="130" fill="#DCE6FF" opacity="0.35" filter="url(#bl)"/><circle cx="830" cy="400" r="62" fill="#F4F3DC"/>'
       + "".join(f'<g fill="#1B2350" opacity="{o}"><rect x="{x-9}" y="{y}" width="18" height="{1200-y}"/>'
                 + "".join(f'<path d="M{x},{y} q{dx*.5},{-abs(dx)*.5} {dx},{dy} q{-dx*.4},{-dy*.3-20} {-dx},{-dy}"/>' for dx, dy in ((-150, 70), (150, 70), (-110, 130), (110, 130), (-60, -40), (60, -40))) + '</g>'
                 for x, y, o in ((300, 470, .6), (640, 560, .4), (500, 420, .28)))
       + '<path d="M-60,1010 Q200,930 480,990 T1140,960 V1320 H-60 Z" fill="#1E2852" opacity="0.75"/>')
def fog(y, h, op): return (f'<g filter="url(#bl)" fill="#E6ECFF" opacity="{op}"><ellipse cx="160" cy="{y}" rx="430" ry="{h}"/><ellipse cx="820" cy="{y+50}" rx="520" ry="{h*.8}"/><ellipse cx="500" cy="{y-70}" rx="320" ry="{h*.6}"/></g>')
def fogs(v=1.0):
    return [B(fog(760, 70, .34), slide=[-240*v, 0, 5]), B(fog(930, 90, .44), slide=[280*v, 0, 5]), B(fog(1090, 80, .5), slide=[-320*v, 10, 5])]
def eyes(x, y, s, op=1.0):   # only two eyes in the fog, never a figure
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}"><ellipse rx="80" ry="40" fill="#0B0F2A" opacity="0.55" filter="url(#bl)"/>'
            + "".join(f'<ellipse cx="{d*34}" rx="15" ry="9" fill="#F4FBFF"/><circle cx="{d*34}" r="5" fill="#0B0714"/>' for d in (-1, 1)) + '</g>')
BAL = "".join(f'<rect x="{x}" y="1080" width="26" height="220" fill="#5A3D28" stroke="{OL}" stroke-width="6"/>' for x in range(20, 1080, 106))
VER = (BAL + f'<rect x="-60" y="1050" width="1200" height="40" rx="8" fill="#7A5336" stroke="{OL}" stroke-width="7"/>'
       + "".join(f'<rect x="{x}" y="-60" width="84" height="1370" fill="#6E4A30" stroke="{OL}" stroke-width="8"/><rect x="{x+14}" y="-60" width="16" height="1370" fill="#8A6040"/>' for x in (-14, 1010))
       + f'<rect x="-60" y="1296" width="1200" height="700" fill="#57402F"/><path d="M-60,1296 H1140" stroke="{OL}" stroke-width="10"/>'
       + "".join(f'<path d="M-60,{y} H1140" stroke="#3A281B" stroke-width="5"/>' for y in (1400, 1520, 1650, 1790)))
# ---- shawl
C1, C2 = "#8E8A86", "#66625F"   # দাদু: grey
D1, D2 = "#8A5A3A", "#5F3B25"   # বাবা: brown
def hood(x, s, C2=C2):
    y = 1300 - 675 * s
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-250,620 Q-285,120 -165,-40 Q-100,-165 0,-165 Q100,-165 165,-40 Q285,120 250,620 Z" fill="{C2}" stroke="{OL}" stroke-width="9"/></g>')
def wrap(x, s, C1=C1, C2=C2):
    y = 1300 - 675 * s
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-250,800 Q-290,250 -180,90 Q-110,150 0,165 Q110,150 180,90 Q290,250 250,800 Z" fill="{C1}" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-150,120 Q-40,300 60,800 M150,125 Q80,260 -30,420 M-215,300 Q-190,500 -200,790 M215,300 Q190,500 200,790" fill="none" stroke="{C2}" stroke-width="10"/>'
            '<path d="M-236,700 H236" stroke="#A8323E" stroke-width="16"/></g>')
def hand(cx, cy, s, n, skin="#E2AE85", rot=0):   # raised fist with n fingers up
    f = ""
    for i in range(4):
        x = -84 + i * 46
        up = i < n
        h = (190, 215, 205, 165)[i]
        f += (f'<rect x="{x}" y="{-h}" width="44" height="{h+60}" rx="22" fill="{skin}" stroke="{OL}" stroke-width="8" transform="rotate({(i-1.5)*6},{x+22},40)"/>' if up
              else f'<rect x="{x}" y="-22" width="44" height="72" rx="22" fill="{skin}" stroke="{OL}" stroke-width="8"/>')
    palm = f'<rect x="-92" y="-6" width="188" height="170" rx="52" fill="{skin}" stroke="{OL}" stroke-width="8"/>'
    thumb = f'<path d="M-84,108 Q-20,40 48,84" fill="none" stroke="{OL}" stroke-width="54" stroke-linecap="round"/><path d="M-84,108 Q-20,40 48,84" fill="none" stroke="{skin}" stroke-width="38" stroke-linecap="round"/>'
    folded = "".join(f'<rect x="{-84+i*46}" y="-18" width="44" height="80" rx="22" fill="{skin}" stroke="{OL}" stroke-width="8"/>' for i in range(n, 4))
    sleeve = (f'<path d="M4,130 Q0,262 -165,262" fill="none" stroke="{OL}" stroke-width="150" stroke-linecap="round"/>'
              f'<path d="M4,130 Q0,262 -192,262" fill="none" stroke="{C1}" stroke-width="134" stroke-linecap="round"/>')   # forearm blends into দাদু's shawl
    return f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})">{sleeve}{f}{palm}{folded}{thumb}</g>'
def page(cx, cy, s, rot):
    sk = "#E2AE85"
    return (f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})"><path d="M-170,-210 L150,-222 L166,-150 L140,-96 L170,-30 L146,40 L172,120 L150,214 L-160,206 Z" fill="#E9D49A" stroke="{OL}" stroke-width="8"/>'
            '<path d="M-60,60 q60,-40 110,20 q-40,60 -110,-20" fill="#C9A860" opacity="0.6"/>'
            + "".join(f'<path d="M-135,{y} q20,-16 40,0 t40,0 t40,0 t40,0 {"t40,0 t36,0" if k % 2 else "t34,0"}" fill="none" stroke="#5B3A22" stroke-width="7" stroke-linecap="round"/>' for k, y in enumerate(range(-150, 170, 46)))
            + "".join(f'<rect x="-206" y="{60+i*40}" width="80" height="38" rx="19" fill="{sk}" stroke="{OL}" stroke-width="7"/>' for i in range(3)) + '</g>')
DOOR = (f'<rect x="60" y="420" width="330" height="880" fill="#4A2F1D" stroke="{OL}" stroke-width="10"/><path d="M225,420 V1300 M90,700 H200 M250,700 H360 M90,980 H200 M250,980 H360" stroke="#2E1B0F" stroke-width="9"/>'
        f'<circle cx="205" cy="880" r="12" fill="#C9A24A"/><circle cx="246" cy="880" r="12" fill="#C9A24A"/>')
WALLD = '<rect x="-60" y="-60" width="520" height="1360" fill="#7C6A80"/><path d="M460,-60 V1300" stroke="#2B2B2B" stroke-width="10"/>'
def line(who, text, f, w, pb=0, pa=0.1, **k):
    return {"who": who, "text": text, "pace": "normal", "pause_before": pb, "pause_after": pa, "audio": {"url": "file://" + W + f, "words": w}, **k}
K = 1 / (0.96 * 1.04)
L1 = words([("দু'বার", .16, .48), ("ডেকেছে…", .56, 1.36), ("আর", 1.64, 1.84), ("ডাকবে", 1.92, 2.24), ("না।", 2.28, 2.6)])
L2 = words([("বাবা…", .24, 1.5)], K)
L3 = words([("টুম্পা?!", .18, .92), ("উ", 1.36, 1.52), ("তো", 1.6, 1.68), ("ঘরে", 1.76, 2.0), ("ঘুমাইছে!", 2.03, 2.7)])
L4 = words([("বাবা…", .2, 1.45)], K)
L5 = words([("চতুর্থ", .1, .72), ("ডাক", .8, 1.12), ("মানে…", 1.2, 1.64)])
DX, DS, BX, BS = 285, .86, 800, .86
def two(dm, dl, bm, bl): return [{"id": "dadu", "x": DX, "scale": DS, "pose": "sit", "mood": dm, "look": dl}, {"id": "baba", "x": BX, "scale": BS, "pose": "sit", "mood": bm, "look": bl}]
wraps = [P(wrap(DX, DS)), P(wrap(BX, BS, D1, D2))]
hoods = [B(hood(DX, DS)), B(hood(BX, BS, D2))]
G = {"dark": 0.40, "glow": [600, 640], "glow_color": "#9DB4FF"}
spec = {"tags": False, "music": "music/horror__ghost-story.mp3", "music_volume": 0.08, "ambience": "amb_night", "ambience_volume": 0.12,
 "premade_speed": 1.0, "pause_scale": 0.6, "cast": {"dadu": {"type": "grandpa"}, "baba": {"type": "dad", "moustache": "#5A5A5A"}, "nishi": {"type": "daughter"}}, "grade": G,
 "scenes": [
  {"bg": "#10142E", "zoom": [1.0, 1.12], "focus_y": 900, "sfx": [{"type": "whoosh_real", "at": 0}], "chars": two("worry", "right", "worry", "left"),
   "props": [B(SKY)] + fogs() + [B(eyes(545, 520, 1.0, .9), slide=[40, 0, 4]), B(VER)] + hoods + wraps + [P(hand(545, 1010, 1.05, 2))],
   "lines": [line("dadu", "দু'বার ডেকেছে… আর ডাকবে না।", "l1.mp3", L1)]},
  {"bg": "#10142E", "zoom": [1.04, 1.2], "focus_y": 800, "grade": {"dark": 0.40, "glow": [760, 640], "glow_color": "#9DB4FF"},
   "chars": [{"id": "baba", "x": 560, "scale": 1.08, "pose": "sit", "mood": "worry", "look": "right"}],
   "props": [B(SKY)] + fogs(2) + [B(eyes(890, 620, 1.25), slide=[60, 0, 2]), B(VER), B(WALLD + DOOR), B(hood(560, 1.08, D2)), P(wrap(560, 1.08, D1, D2))],
   "lines": [line("nishi", "বাবা…", "l2.mp3", L2, 0.1, 0.05, set={"baba": {"mood": "shock"}}),
             line("baba", "টুম্পা?! উ তো ঘরে ঘুমাইছে!", "l3.mp3", L3, 0, 0.1, set={"baba": {"look": "left"}})]},
  {"bg": "#10142E", "zoom": [1.0, 1.2], "focus_y": 860, "grade": {"dark": 0.38, "glow": [560, 820], "glow_color": "#9DB4FF"}, "sfx": [{"type": "knock_wood", "at": 2.25}], "hold": 0.45,
   "chars": [{"id": "dadu", "x": 270, "scale": .95, "pose": "sit", "mood": "worry", "look": "right"}],
   "props": [B(SKY)] + fogs(1.6) + [B(eyes(820, 560, 1.7), slide=[30, 0, 2]), B(VER), B(hood(270, .95)), P(wrap(270, .95)),
             P(hand(660, 1010, 1.4, 3), until=1.75), P(hand(660, 1010, 1.4, 4, rot=3), at=1.75)],
   "lines": [line("nishi", "বাবা…", "l4.mp3", L4, 0.5, 0.1, set={"dadu": {"mood": "shock"}})]},
  {"bg": "#10142E", "zoom": [1.14, 1.0], "focus_y": 900, "sfx": [{"type": "whoosh_real", "at": "মানে"}], "chars": two("shock", "down", "shock", "left"),
   "props": [B(SKY)] + fogs() + [B(eyes(545, 520, 1.0, .9), slide=[-30, 0, 2]), B(VER)] + hoods + wraps + [P(page(545, 1010, .95, -4))],
   "lines": [line("dadu", "চতুর্থ ডাক মানে…", "l5.mp3", L5, 0.1, 0.05)]}
 ]}
for s in spec["scenes"]: s["dim"] = 0.35
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1); print("ok")
