import json
# নিশির ডাক পর্ব ১০ — evening producer 16 Dec 2026. Audio files live in the work folder (not the repo).
W = "/home/claude/work-n10/"
def words(lst, k=1.0): return [{"text": t, "start": round(s * k, 3), "end": round(e * k, 3)} for t, s, e in lst]
def P(svg, **k): return {"type": "svg", "cx": 0, "cy": 0, "svg": svg, "at": -1, **k}
def B(svg, **k): return P(svg, behind=True, **k)
OL = "#2B2B2B"
WALL = ('<rect width="1080" height="1290" fill="#8E7FA8"/>'
        + "".join(f'<rect x="{x}" y="0" width="45" height="1290" fill="#84759F"/>' for x in range(0, 1080, 90))
        + '<rect x="40" y="240" width="190" height="230" rx="8" fill="#1B2350" stroke="#3A2614" stroke-width="12"/>'
          '<circle cx="170" cy="310" r="22" fill="#FFF3B0"/><path d="M135,240 V470 M40,355 H230" stroke="#3A2614" stroke-width="8"/>')
def stitch(d): return f'<path d="{d}" fill="none" stroke="#F6DDB8" stroke-width="6" stroke-dasharray="20 16" opacity="0.75"/>'
RED, RED2 = "#A8323E", "#7F2430"
def hood(x, y, s):   # quilt over the head (goes BEHIND the character)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-260,620 Q-300,120 -185,-60 Q-110,-200 0,-200 Q110,-200 185,-60 Q300,120 260,620 Z" fill="{RED2}" stroke="{OL}" stroke-width="9"/>'
            + stitch("M-228,560 Q-262,130 -158,-48 Q-95,-168 0,-168 Q95,-168 158,-48 Q262,130 228,560") + '</g>')
def wrap(x, y, s):   # quilt closed in front, under the chin
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-255,900 Q-290,250 -190,90 Q-120,150 0,170 Q120,150 190,90 Q290,250 255,900 Z" fill="{RED}" stroke="{OL}" stroke-width="9"/>'
            + stitch("M-215,880 Q-245,290 -172,145 Q-105,195 0,210 Q105,195 172,145 Q245,290 215,880")
            + stitch("M-140,880 Q-150,420 -110,250") + stitch("M140,880 Q150,420 110,250") + stitch("M0,880 V260") + '</g>')
def bed(y):
    return (f'<path d="M-100,{y+20} Q270,{y-30} 540,{y+10} T1180,{y} V1920 H-100 Z" fill="#35507E" stroke="{OL}" stroke-width="9"/>'
            + "".join(stitch(f"M-60,{y+k} Q270,{y+k-48} 540,{y+k-8} T1140,{y+k-18}") for k in (60, 130, 200, 270)))
def phone(cx, cy, w, h, clock, hands=True, rot=0):
    x, y = cx - w / 2, cy - h / 2; s = w / 360
    out = f'<g transform="rotate({rot},{cx},{cy})">'
    out += f'<rect x="{x-60*s}" y="{y-60*s}" width="{w+120*s}" height="{h+120*s}" rx="{90*s}" fill="#B9F6CA" opacity="0.16"/>'
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{38*s}" fill="#1C2429" stroke="{OL}" stroke-width="8"/>'
    out += f'<rect x="{x+16*s}" y="{y+18*s}" width="{w-32*s}" height="{h-36*s}" rx="{24*s}" fill="#CFFBE0"/>'
    out += f'<circle cx="{cx-66*s}" cy="{y+68*s}" r="{15*s}" fill="#E53935"/><text x="{cx+22*s}" y="{y+84*s}" font-family="DejaVu Sans" font-weight="700" font-size="{42*s}" text-anchor="middle" fill="#B71C1C">REC</text>'
    out += f'<text x="{cx}" y="{y+h-62*s}" font-family="DejaVu Sans" font-weight="700" font-size="{46*s}" text-anchor="middle" fill="#12352A">{clock}</text>'
    if hands:
        for d in ((-1, 1) if hands is True else (hands,)):
            hx = cx + d * (w / 2 + 4)
            out += "".join(f'<rect x="{hx-34*s}" y="{cy+(-60+i*42)*s}" width="{68*s}" height="{38*s}" rx="{19*s}" fill="#EDC09A" stroke="{OL}" stroke-width="6"/>' for i in range(4))
    return out + '</g>'
def wave(cx, cy, w, h): return {"type": "wave", "x": cx, "y": cy, "w": w, "h": h, "n": 19, "color": "#0B6B45", "voice": "nishi", "at": -1}
FINGERS = (f'<g transform="translate(850,800)"><path d="M-190,330 Q-20,400 8,110" fill="none" stroke="{OL}" stroke-width="112" stroke-linecap="round"/><path d="M-200,330 Q-20,400 8,110" fill="none" stroke="{RED}" stroke-width="96" stroke-linecap="round"/>'
           f'<rect x="-44" y="-120" width="44" height="170" rx="22" fill="#EDC09A" stroke="{OL}" stroke-width="7" transform="rotate(-9,-22,40)"/>'
           f'<rect x="10" y="-125" width="44" height="175" rx="22" fill="#EDC09A" stroke="{OL}" stroke-width="7" transform="rotate(9,32,40)"/>'
           f'<rect x="-58" y="10" width="124" height="110" rx="46" fill="#EDC09A" stroke="{OL}" stroke-width="7"/>'
           f'<path d="M-40,78 Q0,50 44,74" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/></g>')
def line(who, text, f, w, pb=0, pa=0.1, **k):
    return {"who": who, "text": text, "pace": "normal", "pause_before": pb, "pause_after": pa, "audio": {"url": "file://" + W + f, "words": w}, **k}
K = 1 / (0.96 * 1.04)
N1 = words([("টুম্পা…", .24, 1.26)], K); N6 = words([("টুম্পা…", .17, 1.3)], K)
L2 = words([("কাল", .16, .4), ("রাতে…", .48, 1.2), ("এটা", 1.54, 1.76), ("কেউ", 1.8, 2.0), ("শোনেনি!", 2.04, 2.62)])
L4 = words([("ওটা", .17, .4), ("আমার", .44, .72), ("গলা", .8, .96), ("না,", 1.04, 1.32), ("টুম্পা।", 1.74, 2.24)])
L5 = words([("দু'বার…", .14, .8), ("তিনবার", 1.3, 1.84), ("ডাকলে", 1.88, 2.36), ("তবে", 2.52, 2.8), ("মানুষ।", 2.84, 3.42)])
GREEN = "#B9F6CA"
TX, TS = 540, 1.12
HY = 1300 - 675 * TS
def close(clock): return [P(wrap(TX, HY, TS)), P(bed(1380)), P(phone(540, 1185, 350, 440, clock)), wave(540, 1178, 250, 190)]
def tum(mood, **k): return {"id": "tumpa", "x": TX, "scale": TS, "pose": "sit", "mood": mood, "look": "down", **k}
spec = {"tags": False, "music": "music/suspense__echoes-of-time.mp3", "music_volume": 0.08, "ambience": "amb_night", "ambience_volume": 0.10,
 "premade_speed": 1.0, "pause_scale": 0.6, "cast": {"tumpa": {"type": "daughter"}, "bablu": {"type": "son"}, "nishi": {"type": "son"}},
 "grade": {"dark": 0.5, "glow": [540, 860], "glow_color": GREEN},
 "scenes": [
  {"bg": "room", "zoom": [1.0, 1.12], "focus_y": 900, "sfx": [{"type": "clock_creepy", "at": 0}], "chars": [tum("worry")],
   "props": [B(WALL), B(hood(TX, HY, TS))] + close("02:14 AM"),
   "lines": [line("nishi", "টুম্পা…", "p_n1.mp3", N1, set={"tumpa": {"mood": "shock"}}),
             line("tumpa", "কাল রাতে… এটা কেউ শোনেনি!", "q_l2.mp3", L2, set={"tumpa": {"look": "front"}})]},
  {"bg": "room", "zoom": [1.04, 1.18], "focus_y": 900, "grade": {"dark": 0.42, "glow": [560, 860], "glow_color": GREEN},
   "chars": [{"id": "bablu", "x": 290, "scale": 0.92, "pose": "sit", "mood": "worry", "look": "right", "face": "right"},
             {"id": "tumpa", "x": 800, "scale": 0.86, "pose": "sit", "mood": "worry", "look": "left"}],
   "props": [B(WALL), B(hood(800, 1300 - 675 * .86, .86)), P(wrap(800, 1300 - 675 * .86, .86)), P(bed(1170)),
             P(phone(590, 1130, 250, 320, "02:15 AM")), wave(590, 1124, 200, 140)],
   "lines": [line("nishi", "টুম্পা…", "p_n1.mp3", N1, set={"bablu": {"mood": "shock"}}),
             line("bablu", "ওটা আমার গলা না, টুম্পা।", "q_l4.mp3", L4)]},
  {"bg": "room", "zoom": [1.08, 1.24], "focus_y": 720, "grade": {"dark": 0.40, "glow": [480, 800], "glow_color": GREEN},
   "chars": [{"id": "tumpa", "x": 430, "scale": 1.2, "pose": "sit", "mood": "worry", "look": "right"}],
   "props": [B(WALL), B(hood(430, 1300 - 675 * 1.2, 1.2)), P(wrap(430, 1300 - 675 * 1.2, 1.2)), P(FINGERS), P(bed(1330)),
             P(phone(400, 1150, 280, 350, "02:15 AM", hands=-1)), wave(400, 1142, 200, 120)],
   "lines": [line("tumpa", "দু'বার… তিনবার ডাকলে তবে মানুষ।", "q_l5.mp3", L5, set={"tumpa": {"mood": "neutral"}})]},
  {"bg": "room", "zoom": [1.14, 1.0], "focus_y": 900, "sfx": [{"type": "clock_creepy", "at": 0}],
   "chars": [{"id": "bablu", "x": 150, "scale": 0.72, "pose": "sit", "mood": "worry", "look": "right", "face": "right"}, tum("neutral")],
   "props": [B(WALL), P(wrap(TX, HY, TS))][:1] + close("02:16 AM"),
   "lines": [line("nishi", "টুম্পা…", "p_n6.mp3", N6, 0.45, 0.3, set={"tumpa": {"mood": "shock", "look": "front"}, "bablu": {"mood": "shock"}})]}
 ]}
spec["scenes"][3]["props"].insert(1, B(hood(TX, HY, TS)))
for s in spec["scenes"]: s["dim"] = 0.35
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1); print("ok")
