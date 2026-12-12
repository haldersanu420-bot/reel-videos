import json
# নিশির ডাক পর্ব ৮ — evening producer 12 Dec 2026. Audio files live in the work folder (not the repo).
W = "/home/claude/work-n8/"
FLOOR = 1300
def words(lst): return [{"text": t, "start": s, "end": e} for t, s, e in lst]
def P(svg, at=-1): return {"type": "svg", "cx": 0, "cy": 0, "svg": svg, "at": at}
# barred wooden door (খিল across, from inside), left wall
DOOR = ('<g><rect x="30" y="560" width="250" height="740" fill="#5A3A22" stroke="#2B2B2B" stroke-width="8"/>'
        '<rect x="155" y="560" width="6" height="740" fill="#2B2B2B"/>'
        '<rect x="55" y="600" width="80" height="300" fill="none" stroke="#3E2715" stroke-width="6"/>'
        '<rect x="180" y="600" width="80" height="300" fill="none" stroke="#3E2715" stroke-width="6"/>'
        '<rect x="20" y="930" width="22" height="44" fill="#1E1E1E"/><rect x="268" y="930" width="22" height="44" fill="#1E1E1E"/>'
        '<rect x="4" y="930" width="304" height="44" rx="8" fill="#E0A85E" stroke="#2B2B2B" stroke-width="6"/></g>')
def feet(x, y, s=1.0):
    drops = "".join(f'<circle cx="{dx}" cy="{dy}" r="{r}" fill="#CFE8FF" stroke="#2B2B2B" stroke-width="2"/>'
                    f'<circle cx="{dx-2}" cy="{dy-2}" r="{max(1,r//3)}" fill="#FFFFFF"/>'
                    for dx, dy, r in ((10, -6, 7), (42, 10, 6), (78, -2, 8), (30, 34, 5), (96, 30, 6)))
    grass = "".join(f'<path d="M{gx},{gy} q{q},-30 {q*2},-46" fill="none" stroke="#5FBF4A" stroke-width="5" stroke-linecap="round"/>'
                    for gx, gy, q in ((6, 20, 6), (52, 30, -5), (88, 22, 7), (66, 40, 4)))
    one = ('<path d="M0,0 q-6,-40 20,-48 q30,-6 44,10 l26,6 q16,4 14,18 q-2,14 -18,14 l-70,6 q-14,0 -16,-6 z" '
           'fill="#E0A878" stroke="#2B2B2B" stroke-width="5"/>')
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<g transform="translate(0,10)">{one}</g><g transform="translate(18,52)">{one}</g>'
            f'<g transform="translate(0,6)">{grass}{drops}</g></g>')
def lapquilt(x):   # box bed (chowki) in front of the chair seat + quilt over the lap; wet feet stick out at the right
    return (f'<rect x="{x-150}" y="{FLOOR-180}" width="520" height="180" rx="10" fill="#7A4A26" stroke="#2B2B2B" stroke-width="8"/>'
            f'<rect x="{x-150}" y="{FLOOR-205}" width="520" height="40" rx="14" fill="#FFFFFF" stroke="#2B2B2B" stroke-width="6"/>'
            f'<path d="M{x-90},{FLOOR-190} Q{x-60},{FLOOR-270} {x+60},{FLOOR-250} Q{x+200},{FLOOR-240} {x+300},{FLOOR-215} '
            f'L{x+300},{FLOOR-175} L{x-90},{FLOOR-175} Z" fill="#5C6BC0" stroke="#2B2B2B" stroke-width="8"/>'
            + feet(x + 290, FLOOR - 250, 1.4))
GR = {"dark": 0.45, "glow": [760, 1080], "glow_color": "#9DB4FF"}
BX = 600; SC = 0.62
FEET_BED = feet(BX + int(330 * SC) - 6, FLOOR - int(300 * SC) + 4, 1.5)
cast = {"dadu": {"type": "grandpa", "label": "দাদু"}, "ma": {"type": "mom", "label": "মা"},
        "bablu": {"type": "son", "label": "বাবলু"}}
L1 = words([("খিল", 0.16, 0.48), ("তো", 0.56, 0.72), ("ভেতর", 0.76, 1.04), ("থেকে", 1.12, 1.36), ("বটে…", 1.44, 2.08),
            ("পায়ে", 2.48, 2.8), ("শিশির", 2.84, 3.12), ("কেনে?", 3.2, 3.84)])
L2 = words([("বাবলু!", 0.16, 0.92), ("রাতে", 1.2, 1.52), ("বাইরে", 1.6, 1.88), ("গেছিলি?!", 1.92, 2.72)])
L3 = words([("আমি", 0.16, 0.4), ("তো…", 0.48, 1.0), ("ঘুমিয়ে", 1.28, 1.68), ("ছিলাম।", 1.72, 2.4)])
L4 = words([("ও", 0.16, 0.24), ("বলেছে…", 0.32, 1.12), ("আজ", 1.36, 1.6), ("রাতে", 1.68, 2.0), ("আবার", 2.08, 2.32), ("আসবে।", 2.36, 3.04)])
def line(who, text, f, w, pa=0.1):
    return {"who": who, "text": text, "pace": "normal", "pause_before": 0, "pause_after": pa,
            "audio": {"url": "file://" + W + f, "words": w}}
spec = {"tags": False, "music": "music/mystery__lost-frontier.mp3", "music_volume": 0.08,
 "ambience": "amb_night", "ambience_volume": 0.12, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": cast, "grade": GR,
 "scenes": [
  {"bg": "night", "dim": 0.3, "zoom": [1.0, 1.1], "focus_y": 1050, "sfx": [{"type": "pop_real", "at": 0}],
   "chars": [{"id": "dadu", "x": 330, "scale": 0.62, "pose": "stand", "mood": "worry", "look": "right", "arm": "point"},
             {"id": "bablu", "x": BX, "scale": SC, "pose": "sleep"}],
   "props": [P(DOOR), P(FEET_BED)],
   "lines": [line("dadu", "খিল তো ভেতর থেকে বটে… পায়ে শিশির কেনে?", "l1.mp3", L1)]},
  {"bg": "night", "dim": 0.3, "zoom": [1.2, 1.38], "focus_y": 1150,
   "chars": [{"id": "ma", "x": 360, "scale": 0.62, "pose": "sit", "mood": "shock", "look": "right", "arm": "point"},
             {"id": "bablu", "x": BX, "scale": SC, "pose": "sleep"}],
   "props": [P(DOOR), P(FEET_BED)],
   "lines": [line("ma", "বাবলু! রাতে বাইরে গেছিলি?!", "l2.mp3", L2)]},
  {"bg": "night", "dim": 0.3, "zoom": [1.05, 1.15], "focus_y": 1050, "sfx": [{"type": "clock_creepy", "at": 0}],
   "chars": [{"id": "dadu", "x": 320, "scale": 0.6, "pose": "stand", "mood": "worry", "look": "right"},
             {"id": "bablu", "x": 560, "scale": 0.66, "pose": "sit", "mood": "neutral", "look": "right"}],
   "props": [P(DOOR), P(lapquilt(560))],
   "lines": [line("bablu", "আমি তো… ঘুমিয়ে ছিলাম।", "l3.mp3", L3, 0.6)]},
  {"bg": "night", "dim": 0.3, "zoom": [1.35, 1.0], "focus_y": 950, "hold": 0.4,
   "chars": [{"id": "dadu", "x": 320, "scale": 0.6, "pose": "stand", "mood": "shock", "look": "right"},
             {"id": "bablu", "x": 560, "scale": 0.66, "pose": "sit", "mood": "smile", "look": "right"}],
   "props": [P(DOOR), P(lapquilt(560))],
   "lines": [line("bablu", "ও বলেছে… আজ রাতে আবার আসবে।", "l4.mp3", L4, 0.1)]}
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
print("ok")
