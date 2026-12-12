import json
# নিশির ডাক পর্ব ৭ — morning producer 12 Dec 2026. Audio files live in the work folder (not the repo).
W = "/home/claude/work-n7/"
def words(lst): return [{"text": t, "start": s, "end": e} for t, s, e in lst]
LAMP = ('<g transform="translate(540,1360)"><rect x="-26" y="34" width="52" height="16" fill="#444"/>'
        '<ellipse cx="0" cy="0" rx="26" ry="36" fill="#FFB347" opacity="0.85" stroke="#333" stroke-width="6"/>'
        '<path d="M-24,-30 Q0,-74 24,-30" fill="none" stroke="#333" stroke-width="6"/></g>')
HANDS = ('<g opacity="0.8" fill="#000000">'
         '<path d="M800,700 l0,-70 q0,-12 10,-12 q10,0 10,12 l0,40 l6,-60 q2,-12 11,-11 q9,1 9,13 l-2,58 l10,-52 q3,-11 12,-9 q8,2 7,14 l-8,60 q-4,40 -30,46 q-30,4 -35,-29 z"/>'
         '<path d="M930,690 l0,-60 q0,-12 10,-12 q10,0 10,12 l0,36 l6,-56 q2,-12 11,-11 q9,1 9,13 l-2,54 l10,-48 q3,-11 12,-9 q8,2 7,14 l-8,56 q-4,40 -30,44 q-30,4 -35,-29 z"/></g>')
def P(svg): return {"type": "svg", "cx": 0, "cy": 0, "svg": svg, "at": -1}
GR = {"dark": 0.5, "glow": [540, 1330], "glow_color": "#FFB347"}
SLEEP3 = [{"id": "ma", "x": 190, "scale": 0.46, "pose": "sleep"},
          {"id": "tumpa", "x": 540, "scale": 0.46, "pose": "sleep"},
          {"id": "bablu", "x": 890, "scale": 0.46, "pose": "sleep"}]
spec = {"tags": False, "music": "music/suspense__darkest-child.mp3", "music_volume": 0.08,
 "ambience": "amb_night", "ambience_volume": 0.12, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": {"ma": {"type": "mom", "label": "মা"}, "tumpa": {"type": "daughter", "label": "টুম্পা"},
          "bablu": {"type": "son", "label": "বাবলু"}, "nishi": {"type": "mom", "label": "নিশি"}},
 "grade": GR,
 "scenes": [
  {"bg": "night", "dim": 0.35, "zoom": [1.0, 1.1], "focus_y": 1100, "sfx": [{"type": "clock_creepy", "at": 0}],
   "chars": SLEEP3, "props": [P(LAMP)],
   "lines": [{"who": "nishi", "text": "বাবলু… ও বাবলু…", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l1.mp3", "words": words([("বাবলু…", 0.16, 1.0), ("ও", 1.28, 1.44), ("বাবলু…", 1.52, 2.28)])}}]},
  {"bg": "night", "dim": 0.35, "zoom": [1.25, 1.45], "focus_y": 1150,
   "chars": SLEEP3, "props": [P(LAMP)],
   "lines": [{"who": "nishi", "text": "উঠে আয়… আমরা বাইরে।", "pace": "normal", "pause_before": 0, "pause_after": 0.15,
     "audio": {"url": "file://" + W + "l2.mp3", "words": words([("উঠে", 0.11, 0.43), ("আয়…", 0.51, 1.05), ("আমরা", 1.15, 1.39), ("বাইরে।", 1.47, 2.27)])}},
             {"who": "bablu", "text": "হুঁ…", "pace": "normal", "pause_before": 0, "pause_after": 0.7,
     "audio": {"url": "file://" + W + "l3.mp3", "words": words([("হুঁ…", 0.2, 0.8)])}}]},
  {"bg": "night", "dim": 0.35, "zoom": [1.0, 1.12], "focus_y": 1000,
   "chars": [{"id": "ma", "x": 190, "scale": 0.46, "pose": "sleep"},
             {"id": "tumpa", "x": 480, "scale": 0.7, "pose": "sit", "mood": "shock", "look": "right"},
             {"id": "bablu", "x": 890, "scale": 0.46, "pose": "sleep"}],
   "props": [P(LAMP)],
   "lines": [{"who": "tumpa", "text": "দাদা! দু'বারেই সাড়া দিলি?!", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l4.mp3", "words": words([("দাদা!", 0.08, 0.88), ("দু'বারেই", 1.2, 1.68), ("সাড়া", 1.72, 1.92), ("দিলি?!", 1.96, 2.64)])}}]},
  {"bg": "night", "dim": 0.35, "zoom": [1.0, 1.15], "focus_y": 800, "hold": 2.0,
   "sfx": [{"type": "knock_wood", "at": 0.5}],
   "grade": {"dark": 0.45, "glow": [895, 600], "glow_color": "#9DB4FF"},
   "chars": [{"id": "ma", "x": 190, "scale": 0.46, "pose": "sleep"},
             {"id": "tumpa", "x": 480, "scale": 0.7, "pose": "sit", "mood": "shock", "look": "right"},
             {"id": "bablu", "x": 820, "scale": 0.7, "pose": "sit", "mood": "shock", "look": "right"}],
   "props": [P(LAMP), P(HANDS)], "lines": []}
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
print("ok")
