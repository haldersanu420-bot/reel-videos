import json
# T4 গাড়ির দাম — spec maker (morning producer 21 Dec 2026). Audio = EL v4 per line in W (media.jsonl = word timings).
W = "/home/claude/work-t4/"
OL = "#2B2B2B"
M = [json.loads(l) for l in open(W + "media.jsonl")]
def words(i): return [{"text": t, "start": s, "end": e} for t, s, e in M[i]["w"] if not t.startswith("[")]
TXT = ["হুন্ডাই-মারুতির গাড়ি পয়লা জানুয়ারি থেকে তিরিশ হাজার পর্যন্ত দামি! এ কেমন কথা?",
       "লোহা আর কাঁচামালের দাম বাড়ছে কেনে। কোম্পানি একা কত সইবেক?",
       "হুন্ডাই তো ডিসেম্বরেই একবার দাম বাড়াল! মাসে মাসে বাড়বে নাকি?",
       "উয়ারা বলছে, খরচের অনেকটা নিজেরাই সয়েছে। বাকিটুকু ক্রেতার ঘাড়ে।",
       "মারুতি মে মাসে বাড়াল, অগাস্টে বাড়াল, এখন আবার! মধ্যবিত্ত যাবে কোথায়?",
       "মাহিন্দ্রার গড় বাড়তি দেড় শতাংশ বটে। কুড়ি লাখের গাড়িতে তিরিশ হাজার।",
       "কিন্তু কিছু মডেলে সাড়ে তিন শতাংশ! মানে সত্তর হাজার পর্যন্ত!",
       "সাইকেল থেকে গাড়িতে ওঠার স্বপ্নটা প্রতি বছর আরও দূরে সরছে!",
       "কারখানায় কত লোক কাজ করে। লোকসানে চললে উয়াদের কী হবেক?",
       "তুমি কার দলে — মামা না দাদু? কমেন্টে লেখো, লাইক আর ফলো করো!"]
WHO = ["mama", "dadu", "mama", "dadu", "mama", "dadu", "tumpa", "mama", "dadu", "tumpa"]
RED = ["তিরিশ হাজার", "কাঁচামালের", "ডিসেম্বরেই", "নিজেরাই সয়েছে।", "এখন আবার!", "দেড় শতাংশ", "সত্তর হাজার", "দূরে সরছে!", "কারখানায়", "লাইক আর ফলো"]
def line(i, bubble=True, **k):
    return {"who": WHO[i], "text": TXT[i], "bubble": bubble, "red": RED[i], "pace": "normal", "pause_before": 0, "pause_after": 0.1,
            "audio": {"url": "file://" + W + f"l{i}.mp3", "words": words(i)}, **k}
def T(x, y, s, size, col="#fff", w="bold"):
    return f'<text x="{x}" y="{y}" font-family="Noto Sans Bengali" font-weight="{w}" font-size="{size}" fill="{col}" text-anchor="middle" >{s}</text>'
BY = 545
def board(inner, h=300, fill="#FFF8E7"):
    return f'<g transform="translate(540,545) scale({0.9*260/h:.3f}) translate(-540,-640)">' + (f'<rect x="150" y="{640-h/2+10}" width="790" height="{h}" rx="34" fill="#000" opacity=".2"/>'
            f'<rect x="140" y="{640-h/2}" width="790" height="{h}" rx="34" fill="{fill}" stroke="{OL}" stroke-width="8"/>' + inner) + '</g>'
def P(svg, at, until=None, **k):
    d = {"type": "svg", "cx": 540, "cy": BY, "svg": svg, "at": at, **k}
    if until is not None: d["until"] = until
    return d
def car(x, y, s=1.0, col="#E53935"):   # generic cartoon car, no brand
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-110,20 L-110,-10 Q-100,-30 -70,-32 L-45,-70 Q-35,-80 -15,-80 L45,-80 Q65,-80 75,-65 L95,-32 Q115,-30 115,-10 L115,20 Z" fill="{col}" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-35,-35 L-20,-66 L10,-66 L10,-35 Z M22,-35 L22,-66 L55,-66 L75,-35 Z" fill="#BFE3F5" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="-60" cy="22" r="24" fill="#333" stroke="{OL}" stroke-width="5"/><circle cx="-60" cy="22" r="9" fill="#ccc"/>'
            f'<circle cx="65" cy="22" r="24" fill="#333" stroke="{OL}" stroke-width="5"/><circle cx="65" cy="22" r="9" fill="#ccc"/></g>')
def cycle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})" fill="none" stroke="{OL}" stroke-width="7">'
            f'<circle cx="-50" cy="20" r="34"/><circle cx="50" cy="20" r="34"/>'
            f'<path d="M-50,20 L-10,-30 L35,-30 L50,20 M-10,-30 L5,20 L35,-30 M-18,-45 L0,-45 M35,-30 L30,-55 L45,-58"/></g>')
def up(x, y, col="#E53935"):
    return f'<path transform="translate({x},{y})" d="M0,-55 L40,0 L15,0 L15,50 L-15,50 L-15,0 L-40,0 Z" fill="{col}" stroke="{OL}" stroke-width="6"/>'
HOOK = board(car(270, 670, 1.0) + up(410, 610) + T(660, 590, "১ জানুয়ারি থেকে", 54, OL) + T(660, 690, "+₹৩০,০০০", 96, "#E53935")
             + T(660, 760, "পর্যন্ত · হুন্ডাই, মারুতি", 40, "#555"), 320)
def ingot(x, y):
    return f'<path transform="translate({x},{y})" d="M-70,30 L-45,-25 L45,-25 L70,30 Z" fill="#9AA5B1" stroke="{OL}" stroke-width="6"/>'
RAW = board(ingot(240, 690) + ingot(330, 640) + up(420, 640) + T(670, 615, "লোহা, কাঁচামাল", 60, OL) + T(670, 715, "খরচ বাড়ছে", 72, "#E53935"), 300)
def cal(x, y, mon, amt, col):
    return (f'<rect x="{x-140}" y="{y-110}" width="280" height="220" rx="16" fill="#fff" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-140}" y="{y-110}" width="280" height="62" rx="16" fill="{col}" stroke="{OL}" stroke-width="6"/>'
            + T(x, y - 62, mon, 40) + T(x, y + 45, amt, 54, OL) + T(x, y + 95, "পর্যন্ত", 30, "#555"))
CAL = board(cal(350, 650, "ডিসেম্বর", "+₹৮,০০০", "#3B8FD9") + T(540, 660, "→", 70, OL) + cal(730, 650, "জানুয়ারি", "+₹৩০,০০০", "#E53935"), 320)
SAY = board(T(535, 590, "কোম্পানির কথা:", 50, "#555") + T(535, 680, "খরচের অনেকটা", 64, OL) + T(535, 760, "নিজেরাই সয়েছি", 64, "#3E9B3A"), 320)
def arrow(x, lab):
    return up(x, 640) + T(x, 750, lab, 46, OL)
THRICE = board(T(540, 560, "মারুতি · দাম বাড়ল", 50, OL) + arrow(310, "মে") + arrow(540, "অগাস্ট") + arrow(770, "জানুয়ারি"), 320)
AVG = board(car(260, 680, 0.85, "#3B8FD9") + T(660, 600, "গড় ~১.৫%", 80, "#3B8FD9") + T(660, 700, "₹২০ লাখে ≈ ₹৩০,০০০", 50, OL), 300)
MAX = board(car(260, 680, 0.85, "#E53935") + T(660, 600, "সর্বোচ্চ ৩.৫%", 74, "#E53935") + T(660, 700, "₹২০ লাখে ≈ ₹৭০,০০০", 50, OL), 300)
DREAM = board(cycle(240, 680, 1.0) + f'<path d="M340,690 Q540,560 720,690" stroke="#E53935" stroke-width="8" stroke-dasharray="20 14" fill="none"/>'
              + car(820, 690, 0.8, "#F2C14E") + T(540, 590, "স্বপ্ন আরও দূরে?", 60, OL), 320)
def worker(x, y):
    return (f'<circle cx="{x}" cy="{y-60}" r="30" fill="#F2C9A0" stroke="{OL}" stroke-width="5"/><path d="M{x-34},{y-72} q34,-40 68,0 z" fill="#F2C14E" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{x-40}" y="{y-28}" width="80" height="90" rx="14" fill="#3B8FD9" stroke="{OL}" stroke-width="5"/>')
FACT = board(f'<path d="M180,760 L180,600 L260,640 L260,600 L340,640 L340,560 L380,560 L380,760 Z" fill="#B0763F" stroke="{OL}" stroke-width="6"/>'
             + worker(470, 720) + worker(560, 720) + T(780, 640, "কারখানার", 58, OL) + T(780, 720, "চাকরি?", 70, "#3B8FD9"), 320)
VS = board(T(300, 650, "মামা", 100, "#E53935") + T(540, 640, "বনাম", 60, OL) + T(780, 650, "দাদু", 100, "#3B8FD9")
           + T(540, 740, "কমেন্ট করো · লাইক · ফলো", 50, OL), 280)
def two(mm, ma, dm, da="explain"):
    return [{"id": "mama", "x": 280, "scale": .68, "mood": mm, "arm": ma, "look": "right"}, {"id": "dadu", "x": 800, "scale": .68, "mood": dm, "arm": da, "look": "left"}]
spec = {
 "badge": "#মামা_বনাম_দাদু", "headline": ["১ জানুয়ারি থেকে", "গাড়ি দামি!"],
 "music": "music/curious__amazing-plan.mp3", "music_volume": 0.08, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": {"mama": {"type": "uncle", "label": "পল্টু মামা"}, "dadu": {"type": "grandpa", "label": "দাদু"}, "tumpa": {"type": "daughter", "label": "টুম্পা"}},
 "scenes": [
  {"bg": "village", "zoom": [1.06, 1.0], "sfx": [{"type": "punch", "at": 0.05}], "chars": two("angry", "point", "neutral"),
   "props": [P(HOOK, -1, "line:1"), P(RAW, "line:1")],
   "lines": [line(0), line(1, set={"dadu": {"mood": "smile"}, "mama": {"arm": "down"}})]},
  {"bg": "village", "zoom": [1.0, 1.06], "chars": two("angry", "up", "neutral"),
   "props": [P(CAL, -1, "line:1"), P(SAY, "line:1")],
   "lines": [line(2), line(3, set={"mama": {"mood": "worry", "arm": "down"}})]},
  {"bg": "veranda", "zoom": [1.05, 1.0], "sfx": [{"type": "whoosh_real", "at": 0}], "chars": two("angry", "point", "neutral"),
   "props": [P(THRICE, -1, "line:1"), P(AVG, "line:1")],
   "lines": [line(4), line(5, set={"mama": {"mood": "neutral", "arm": "down"}, "dadu": {"mood": "smile"}})]},
  {"bg": "veranda", "zoom": [1.0, 1.05], "sfx": [{"type": "pop_real", "at": 0.1}],
   "chars": [{"id": "mama", "x": 220, "scale": .66, "mood": "neutral", "look": "right"}, {"id": "tumpa", "x": 540, "scale": .66, "enter": "right", "mood": "shock", "arm": "up"},
             {"id": "dadu", "x": 860, "scale": .66, "mood": "neutral", "look": "left"}],
   "props": [P(MAX, -1, "line:1"), P(DREAM, "line:1", "line:2"), P(FACT, "line:2", "line:3"), P(VS, "line:3")],
   "lines": [line(6), line(7, set={"mama": {"mood": "angry", "arm": "point"}, "tumpa": {"mood": "worry", "arm": "down"}}),
             line(8, set={"dadu": {"arm": "explain"}, "mama": {"mood": "worry", "arm": "down"}}),
             line(9, bubble=False, set={"tumpa": {"mood": "happy", "arm": "up"}})]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
