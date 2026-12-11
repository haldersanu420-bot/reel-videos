import json
# নিশির ডাক পর্ব ৬ — evening producer 11 Dec 2026. Audio files live in the work folder (not the repo).
W = "/home/claude/work-n6/"
def words(lst, k=1.0): return [{"text": t, "start": round(s * k, 3), "end": round(e * k, 3)} for t, s, e in lst]
K4 = 1 / (0.96 * 1.04)  # Nishi filter (asetrate 0.96 + atempo 1.04)

def window(eyes=False):
    s = ('<g><rect x="70" y="300" width="300" height="470" fill="#03040A" stroke="#3A2614" stroke-width="16"/>'
         '<line x1="220" y1="300" x2="220" y2="770" stroke="#3A2614" stroke-width="10"/>'
         '<line x1="70" y1="530" x2="370" y2="530" stroke="#3A2614" stroke-width="8"/>')
    if eyes:
        s += ('<ellipse cx="140" cy="460" rx="11" ry="6" fill="#E8F0FF" opacity="0.8"/>'
              '<ellipse cx="190" cy="460" rx="11" ry="6" fill="#E8F0FF" opacity="0.8"/>')
    return s + '</g>'
TRUNK = ('<g transform="translate(250,1210)"><rect x="-130" y="-30" width="260" height="120" rx="8" fill="#5B6670" stroke="#2A2F36" stroke-width="7"/>'
         '<rect x="-140" y="-80" width="280" height="55" rx="10" fill="#6E7A85" stroke="#2A2F36" stroke-width="7" transform="rotate(-18 -140 -30)"/>'
         '<rect x="-12" y="0" width="24" height="30" fill="#B8962E" stroke="#2A2F36" stroke-width="4"/></g>')
LAMP = ('<g transform="translate(450,1250)"><rect x="-26" y="34" width="52" height="16" fill="#444"/>'
        '<ellipse cx="0" cy="0" rx="28" ry="40" fill="#FFB347" opacity="0.9" stroke="#333" stroke-width="6"/>'
        '<path d="M-26,-34 Q0,-80 26,-34" fill="none" stroke="#333" stroke-width="6"/></g>')
def book(cx, cy, torn=False, s=1.0):
    # old yellow notebook, open; scribbled (unreadable) handwriting lines; right page torn if torn=True
    lines = "".join(f'<path d="M{-88},{-40 + i * 18} q20,-6 40,0 t40,0" fill="none" stroke="#6B4A2A" stroke-width="3" opacity="0.8"/>'
                    for i in range(5))
    right = ('<path d="M4,-60 L96,-60 L86,-40 L98,-22 L84,-4 L97,14 L86,32 L96,50 L4,50 Z" fill="#E9D79A" stroke="#7A5A2A" stroke-width="4"/>'
             if torn else
             '<rect x="4" y="-60" width="96" height="110" fill="#E9D79A" stroke="#7A5A2A" stroke-width="4"/>'
             + "".join(f'<path d="M16,{-40 + i * 18} q18,-6 36,0 t34,0" fill="none" stroke="#6B4A2A" stroke-width="3" opacity="0.8"/>' for i in range(5)))
    return (f'<g transform="translate({cx},{cy}) scale({s})">'
            '<rect x="-104" y="-66" width="208" height="122" rx="6" fill="#8B5A2B" stroke="#3A2614" stroke-width="5"/>'
            '<rect x="-100" y="-60" width="96" height="110" fill="#EADBA0" stroke="#7A5A2A" stroke-width="4"/>'
            + lines + right + '<line x1="0" y1="-62" x2="0" y2="52" stroke="#5A3A1A" stroke-width="5"/></g>')
def P(svg): return {"type": "svg", "cx": 0, "cy": 0, "svg": svg, "at": -1}
def base(eyes=False): return [P(window(eyes)), P(TRUNK), P(LAMP)]
GR = {"dark": 0.5, "glow": [450, 1240], "glow_color": "#FFB347"}
spec = {"tags": False, "music": "music/horror__ghost-story.mp3", "music_volume": 0.08,
 "ambience": "amb_night", "ambience_volume": 0.12, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": {"tumpa": {"type": "daughter", "label": "টুম্পা"}, "dadu": {"type": "grandpa", "label": "দাদু"},
          "nishi": {"type": "grandpa", "label": "নিশি"}},
 "grade": GR,
 "scenes": [
  {"bg": "room", "dim": 0.35, "zoom": [1.0, 1.12], "focus_y": 1100, "sfx": [{"type": "knock_wood", "at": 0}],
   "chars": [{"id": "tumpa", "x": 640, "pose": "sit", "mood": "worry", "look": "down"}],
   "props": base() + [P(book(640, 1190))],
   "lines": [{"who": "tumpa", "text": "দাদুর খাতা… 'নিশি আমায় তিন রাত ডেকেছিল।'", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l1.mp3", "words": words([("দাদুর", 0.16, 0.64), ("খাতা…", 0.68, 1.48), ("'নিশি", 1.84, 2.16), ("আমায়", 2.2, 2.48), ("তিন", 2.56, 2.8), ("রাত", 2.88, 3.2), ("ডেকেছিল।'", 3.24, 4.16)])}}]},
  {"bg": "room", "dim": 0.35, "zoom": [1.2, 1.35], "focus_y": 1150,
   "chars": [{"id": "tumpa", "x": 640, "pose": "sit", "mood": "shock", "look": "down"}],
   "props": base() + [P(book(640, 1190, torn=True, s=1.15))],
   "lines": [{"who": "tumpa", "text": "শেষ পাতাটা… ছেঁড়া!", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l2.mp3", "words": words([("শেষ", 0.4, 0.8), ("পাতাটা…", 0.88, 1.92), ("ছেঁড়া!", 2.08, 2.96)])}}]},
  {"bg": "room", "dim": 0.38, "zoom": [1.05, 1.18], "focus_y": 1000, "sfx": [{"type": "door_knob", "at": 0}],
   "chars": [{"id": "tumpa", "x": 480, "pose": "sit", "mood": "shock", "look": "right"},
             {"id": "dadu", "x": 900, "enter": "right", "mood": "angry", "look": "left", "arm": "point"}],
   "props": base() + [P(book(790, 1030, torn=True, s=0.75))],
   "lines": [{"who": "dadu", "text": "রেখে দে কেনে! আজ তিন নম্বর রাত বটে।", "pace": "normal", "pause_before": 0, "pause_after": 0.1,
     "audio": {"url": "file://" + W + "l3.mp3", "words": words([("রেখে", 0.16, 0.56), ("দে", 0.6, 0.72), ("কেনে!", 0.76, 1.16), ("আজ", 1.76, 2.08), ("তিন", 2.32, 2.48), ("নম্বর", 2.56, 2.88), ("রাত", 2.92, 3.12), ("বটে।", 3.2, 3.84)])}}]},
  {"bg": "room", "dim": 0.4, "zoom": [1.1, 1.3], "focus_y": 800, "sfx": [{"type": "clock_creepy", "at": 0}],
   "grade": {"dark": 0.6, "glow": [165, 460], "glow_color": "#9DB4FF"},
   "chars": [{"id": "tumpa", "x": 480, "pose": "sit", "mood": "shock", "look": "left"},
             {"id": "dadu", "x": 900, "mood": "shock", "look": "left"}],
   "props": base(eyes=True) + [P(book(790, 1030, torn=True, s=0.75))],
   "lines": [{"who": "nishi", "text": "নিতাই… বাইরে আয় বাপ।", "pace": "normal", "pause_before": 0.8, "pause_after": 0.05,
     "audio": {"url": "file://" + W + "l4.mp3", "words": words([("নিতাই…", 0.227, 1.44), ("বাইরে", 1.52, 1.92), ("আয়", 1.96, 2.08), ("বাপ।", 2.16, 2.88)], K4)}}]}
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
print("ok")
