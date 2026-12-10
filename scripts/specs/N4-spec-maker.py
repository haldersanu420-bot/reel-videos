import json
# নিশির ডাক পর্ব ৪ — evening producer 10 Dec 2026. Audio files live in the work folder (not the repo).
W = "/home/claude/work-n4/"
def words(lst): return [{"text": t, "start": s, "end": e} for t, s, e in lst]
F = "Hind Siliguri"
# veranda opening on the right: dark yard, moon, pond with mist, palm silhouette, wooden pillar
YARD = ('<g><rect x="600" y="360" width="480" height="940" fill="#070A1E"/>'
        '<circle cx="930" cy="470" r="34" fill="#DCE4FF" opacity="0.9"/><circle cx="944" cy="462" r="30" fill="#070A1E"/>'
        '<path d="M600,1010 Q760,960 900,1000 T1080,985 L1080,1300 L600,1300 Z" fill="#0E1A14"/>'
        '<ellipse cx="900" cy="1120" rx="170" ry="40" fill="#1B2A52" opacity="0.9"/>'
        '<ellipse cx="900" cy="1110" rx="230" ry="38" fill="#C9D6FF" opacity="0.16"/>'
        '<ellipse cx="760" cy="1060" rx="260" ry="34" fill="#C9D6FF" opacity="0.10"/>'
        '<rect x="1000" y="760" width="22" height="260" fill="#05060F"/><circle cx="1011" cy="745" r="70" fill="#05060F"/>'
        '<rect x="590" y="330" width="46" height="975" fill="#3A2614" stroke="#1A1008" stroke-width="6"/>'
        '<rect x="560" y="320" width="520" height="40" fill="#3A2614"/></g>')
MAT = '<g><rect x="150" y="1290" width="440" height="34" rx="14" fill="#4A3F6B" stroke="#1A1630" stroke-width="5"/></g>'
def phone(bars_txt=True):
    return ('<g><rect x="660" y="560" width="330" height="600" rx="44" fill="#111" stroke="#000" stroke-width="8"/>'
            '<rect x="680" y="610" width="290" height="500" rx="18" fill="#2B3B66"/>'
            '<rect x="700" y="630" width="12" height="10" fill="none" stroke="#9AA" stroke-width="3"/>'
            '<rect x="716" y="624" width="12" height="16" fill="none" stroke="#9AA" stroke-width="3"/>'
            '<rect x="732" y="618" width="12" height="22" fill="none" stroke="#9AA" stroke-width="3"/>'
            '<rect x="748" y="612" width="12" height="28" fill="none" stroke="#9AA" stroke-width="3"/>'
            '<text x="770" y="640" font-family="DejaVu Sans" font-size="22" fill="#FF8A80">No Service</text>'
            '<circle cx="825" cy="760" r="70" fill="#5C6BC0" stroke="#C5CAE9" stroke-width="5"/>'
            f'<text x="825" y="790" font-family="{F}" font-weight="700" font-size="84" fill="#fff" text-anchor="middle">মা</text>'
            f'<text x="825" y="900" font-family="{F}" font-weight="700" font-size="54" fill="#fff" text-anchor="middle">কলিং…</text>'
            '<circle cx="745" cy="1030" r="42" fill="#E53935"/><circle cx="905" cy="1030" r="42" fill="#43A047"/></g>')
SHADOW_S = '<g opacity="0.55"><ellipse cx="150" cy="760" rx="50" ry="62" fill="#000"/><rect x="95" y="810" width="110" height="420" rx="50" fill="#000"/></g>'
SHADOW_L = '<g opacity="0.8"><ellipse cx="160" cy="640" rx="70" ry="86" fill="#000"/><path d="M80,720 Q160,690 240,720 L270,1300 L50,1300 Z" fill="#000"/></g>'
def bgprops(extra=()):
    return [{"type": "svg", "cx": 0, "cy": 0, "svg": YARD, "at": -1}, {"type": "svg", "cx": 0, "cy": 0, "svg": MAT, "at": -1}] + list(extra)
spec = {"tags": False, "music": "music/suspense__echoes-of-time.mp3", "music_volume": 0.08,
 "ambience": "amb_night", "ambience_volume": 0.13, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": {"mama": {"type": "uncle", "label": "মামা"}, "nishi": {"type": "mom", "label": "নিশি"}},
 "grade": {"dark": 0.5, "glow": [820, 840], "glow_color": "#9DB4FF"},
 "scenes": [
  {"bg": "night", "dim": 0.35, "zoom": [1.0, 1.1], "focus_y": 900, "sfx": [{"type": "message_tone", "at": 0}],
   "chars": [{"id": "mama", "x": 360, "pose": "sit", "mood": "worry", "look": "right", "arm": "phone"}],
   "props": bgprops([{"type": "svg", "cx": 0, "cy": 0, "svg": phone(), "at": -1}]),
   "lines": [{"who": "mama", "text": "নেটওয়ার্ক নেই… মা ফোন করছে?", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l1.mp3", "words": words([("নেটওয়ার্ক", 0.24, 0.72), ("নেই…", 0.76, 1.28), ("মা", 1.6, 1.76), ("ফোন", 1.84, 2.0), ("করছে?", 2.08, 2.72)])}}]},
  {"bg": "night", "dim": 0.35, "zoom": [1.15, 1.35], "focus_y": 850, "grade": {"dark": 0.55, "glow": [440, 700], "glow_color": "#9DB4FF"},
   "chars": [{"id": "mama", "x": 360, "pose": "sit", "mood": "worry", "look": "right", "arm": "phone"}],
   "props": bgprops([{"type": "svg", "cx": 0, "cy": 0, "svg": SHADOW_S, "at": -1}]),
   "lines": [{"who": "nishi", "text": "খোকা… পুকুরপাড়ে আয়।", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l2.mp3", "words": words([("খোকা…", 0.24, 1.28), ("পুকুরপাড়ে", 1.36, 2.0), ("আয়।", 2.08, 2.64)])}}]},
  {"bg": "night", "dim": 0.35, "zoom": [1.05, 1.15], "focus_y": 950, "grade": {"dark": 0.5, "glow": [900, 1100], "glow_color": "#9DB4FF"},
   "chars": [{"id": "mama", "x": 420, "pose": "stand", "mood": "smile", "look": "right", "arm": "phone"}],
   "props": bgprops([{"type": "svg", "cx": 0, "cy": 0, "svg": SHADOW_S, "at": -1}]),
   "lines": [{"who": "mama", "text": "সব গল্প! মা, তুমি কোথায়?", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l3.mp3", "words": words([("সব", 0.8, 1.12), ("গল্প!", 1.2, 1.92), ("মা,", 2.24, 2.72), ("তুমি", 2.88, 3.04), ("কোথায়?", 3.08, 3.7)])}}]},
  {"bg": "night", "dim": 0.4, "zoom": [1.1, 1.45], "focus_y": 760, "sfx": [{"type": "clock_creepy", "at": 0}],
   "grade": {"dark": 0.6, "glow": [480, 640], "glow_color": "#9DB4FF"},
   "chars": [{"id": "mama", "x": 420, "pose": "stand", "mood": "shock", "look": "front", "arm": "phone"}],
   "props": bgprops([{"type": "svg", "cx": 0, "cy": 0, "svg": SHADOW_L, "at": -1}]),
   "lines": [{"who": "nishi", "text": "আমি তো… তোর পেছনেই।", "pace": "normal", "pause_before": 0.6, "pause_after": 0.05,
     "audio": {"url": "file://" + W + "l4.mp3", "words": words([("আমি", 0.24, 0.56), ("তো…", 0.8, 1.36), ("তোর", 1.6, 1.84), ("পেছনেই।", 1.92, 3.04)])}}]}
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
print("ok")
