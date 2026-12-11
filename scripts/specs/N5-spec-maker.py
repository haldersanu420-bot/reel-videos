import json
# নিশির ডাক পর্ব ৫ — midday/morning producer 11 Dec 2026. Audio files live in the work folder (not the repo).
W = "/home/claude/work-n5/"
def words(lst, k=1.0): return [{"text": t, "start": round(s * k, 3), "end": round(e * k, 3)} for t, s, e in lst]
K4 = 1 / (0.92 * 1.04)  # Nishi filter (asetrate 0.92 + atempo 1.04) stretches time
def plates(rice=False):
    g = ['<g>']
    for i in range(7):
        x = 150 + i * 125
        g.append(f'<ellipse cx="{x}" cy="1418" rx="62" ry="20" fill="#9AA3AD" stroke="#2A2F36" stroke-width="5"/>'
                 f'<ellipse cx="{x}" cy="1414" rx="44" ry="12" fill="#C9D0D8"/>')
    if rice:
        g.append('<path d="M864,1414 Q900,1370 936,1414 Z" fill="#F4F1E6" stroke="#B9B39E" stroke-width="3"/>')
    g.append('</g>')
    return "".join(g)
LAMP = ('<g transform="translate(540,1330)"><rect x="-30" y="40" width="60" height="18" fill="#444"/>'
        '<ellipse cx="0" cy="0" rx="34" ry="46" fill="#FFB347" opacity="0.9" stroke="#333" stroke-width="6"/>'
        '<path d="M-30,-40 Q0,-90 30,-40" fill="none" stroke="#333" stroke-width="6"/></g>')
def window(eyes=False):
    s = ('<g><rect x="760" y="300" width="305" height="470" fill="#03040A" stroke="#3A2614" stroke-width="16"/>'
         '<line x1="912" y1="300" x2="912" y2="770" stroke="#3A2614" stroke-width="10"/>'
         '<line x1="760" y1="530" x2="1065" y2="530" stroke="#3A2614" stroke-width="8"/>')
    if eyes:
        s += ('<ellipse cx="830" cy="470" rx="11" ry="6" fill="#E8F0FF" opacity="0.85"/>'
              '<ellipse cx="880" cy="470" rx="11" ry="6" fill="#E8F0FF" opacity="0.85"/>')
    return s + '</g>'
def props(rice=False, eyes=False):
    return [{"type": "svg", "cx": 0, "cy": 0, "svg": window(eyes), "at": -1},
            {"type": "svg", "cx": 0, "cy": 0, "svg": plates(rice), "at": -1},
            {"type": "svg", "cx": 0, "cy": 0, "svg": LAMP, "at": -1}]
GR = {"dark": 0.5, "glow": [540, 1300], "glow_color": "#FFB347"}
spec = {"tags": False, "music": "music/suspense__night-vigil.mp3", "music_volume": 0.08,
 "ambience": "amb_night", "ambience_volume": 0.12, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": {"ma": {"type": "mom", "label": "মা"}, "tumpa": {"type": "daughter", "label": "টুম্পা"},
          "mama": {"type": "uncle", "label": "মামা"}, "nishi": {"type": "mom", "label": "নিশি"}},
 "grade": GR,
 "scenes": [
  {"bg": "room", "dim": 0.35, "zoom": [1.0, 1.1], "focus_y": 1100, "sfx": [{"type": "knock_wood", "at": 0}],
   "chars": [{"id": "ma", "x": 200, "pose": "sit", "mood": "worry", "look": "front"},
             {"id": "tumpa", "x": 430, "pose": "sit", "mood": "worry", "look": "left"},
             {"id": "mama", "x": 650, "pose": "sit", "mood": "worry", "look": "left"}],
   "props": props(),
   "lines": [{"who": "ma", "text": "ছ'জন খাব… থালা সাতটা কেন?", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l1.mp3", "words": words([("ছ'জন", 0.373, 0.72), ("খাব…", 0.8, 1.68), ("থালা", 1.76, 2.08), ("সাতটা", 2.16, 2.56), ("কেন?", 2.6, 3.28)])}}]},
  {"bg": "room", "dim": 0.35, "zoom": [1.12, 1.25], "focus_y": 1000,
   "chars": [{"id": "ma", "x": 200, "pose": "sit", "mood": "worry", "look": "right"},
             {"id": "tumpa", "x": 430, "pose": "sit", "mood": "shock", "look": "front", "arm": "up"},
             {"id": "mama", "x": 650, "pose": "sit", "mood": "worry", "look": "left"}],
   "props": props(),
   "lines": [{"who": "tumpa", "text": "আমি তো ছ'টাই রেখেছিলাম!", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l2.mp3", "words": words([("আমি", 0.16, 0.48), ("তো", 0.52, 0.72), ("ছ'টাই", 0.88, 1.28), ("রেখেছিলাম!", 1.36, 2.32)])}}]},
  {"bg": "room", "dim": 0.35, "zoom": [1.05, 1.22], "focus_y": 1150, "grade": {"dark": 0.5, "glow": [900, 1100], "glow_color": "#FFB347"},
   "chars": [{"id": "ma", "x": 200, "pose": "sit", "mood": "shock", "look": "right"},
             {"id": "tumpa", "x": 430, "pose": "sit", "mood": "shock", "look": "right"},
             {"id": "mama", "x": 650, "pose": "sit", "mood": "shock", "look": "right"}],
   "props": props(rice=True),
   "lines": [{"who": "mama", "text": "সাত নম্বরটায়… ভাত বাড়ল কে?", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l3.mp3", "words": words([("সাত", 0.4, 0.72), ("নম্বরটায়…", 0.76, 1.92), ("ভাত", 2.08, 2.32), ("বাড়ল", 2.4, 2.64), ("কে?", 2.72, 3.28)])}}]},
  {"bg": "room", "dim": 0.4, "zoom": [1.1, 1.3], "focus_y": 750, "sfx": [{"type": "door_open", "at": 0}, {"type": "clock_creepy", "at": 0}],
   "grade": {"dark": 0.6, "glow": [855, 470], "glow_color": "#9DB4FF"},
   "chars": [{"id": "ma", "x": 200, "pose": "sit", "mood": "shock", "look": "right"},
             {"id": "tumpa", "x": 430, "pose": "sit", "mood": "shock", "look": "right"},
             {"id": "mama", "x": 650, "pose": "sit", "mood": "shock", "look": "right"}],
   "props": props(rice=True, eyes=True),
   "lines": [{"who": "nishi", "text": "খোকা… আমার থালাটা কই?", "pace": "normal", "pause_before": 0.8, "pause_after": 0.05,
     "audio": {"url": "file://" + W + "l4.mp3", "words": words([("খোকা…", 0.16, 1.2), ("আমার", 1.24, 1.52), ("থালাটা", 1.56, 2.0), ("কই?", 2.08, 2.64)], K4)}}]}
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
print("ok")
