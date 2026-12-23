import json
# T5 সুদ বাড়ল — spec maker (morning producer 23 Dec 2026). Audio = EL v4 per line in W (media.jsonl = word timings).
W = "/home/claude/work-t5/"
OL = "#2B2B2B"
M = [json.loads(l) for l in open(W + "media.jsonl")]
def words(i): return [{"text": t, "start": s, "end": e} for t, s, e in M[i]["w"] if not t.startswith("[")]
TXT = ["খাবারের দাম এক বছরে নয় শতাংশ বেড়েছে! সুদ বাড়িয়ে লাগাম দিতেই হবে!",
       "সুদ বাড়লে লোনের কিস্তিও বাড়তে পারে বটে। সংসার চলবেক কী করে?",
       "দাম না থামলে সবার পকেট কাটবে, লোন থাক বা না থাক!",
       "রিজার্ভ ব্যাংক অক্টোবরে একবার বাড়াল, ডিসেম্বরে আবার। দু'মাসে দু'বার কেনে?",
       "দাম তো ছয় শতাংশের সীমা পেরিয়ে গেছে! ব্যাংক চুপ করে বসে থাকবে?",
       "গাঁয়ে দাম বেড়েছে পৌনে সাত শতাংশ, শহরে সাড়ে পাঁচ। গাঁয়ের কষ্টই বেশি বটে।",
       "কিন্তু টমেটো আর আলুর দাম তো গত বছরের চেয়ে কমেছে!",
       "আর রসুন প্রায় ছেষট্টি শতাংশ দামি! কড়া ওষুধ না দিলে রোগ সারবে না!",
       "ওষুধ ঠিক আছে। কিন্তু ডোজ বেশি হলে ছোট দোকান-ব্যবসা ধুঁকবেক না?",
       "তুমি কার দলে — মামা না দাদু? কমেন্টে লেখো, লাইক আর ফলো করো!"]
WHO = ["mama", "dadu", "mama", "dadu", "mama", "dadu", "tumpa", "mama", "dadu", "tumpa"]
RED = ["নয় শতাংশ", "কিস্তিও", "পকেট কাটবে,", "দু'বার", "ছয় শতাংশের", "গাঁয়ের", "কমেছে!", "ছেষট্টি শতাংশ", "ছোট দোকান-ব্যবসা", "লাইক আর ফলো"]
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
def up(x, y, col="#E53935"):
    return f'<path transform="translate({x},{y})" d="M0,-55 L40,0 L15,0 L15,50 L-15,50 L-15,0 L-40,0 Z" fill="{col}" stroke="{OL}" stroke-width="6"/>'
def down(x, y, col="#3E9B3A"):
    return f'<path transform="translate({x},{y}) rotate(180)" d="M0,-55 L40,0 L15,0 L15,50 L-15,50 L-15,0 L-40,0 Z" fill="{col}" stroke="{OL}" stroke-width="6"/>'
def bag(x, y, s=1.0):   # jute bazaar bag with vegetables
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<circle cx="-30" cy="-70" r="26" fill="#E53935" stroke="{OL}" stroke-width="5"/><path d="M10,-60 L30,-120 L45,-60 Z" fill="#3E9B3A" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="40" cy="-62" rx="24" ry="18" fill="#B5793F" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-80,-50 L80,-50 L65,70 L-65,70 Z" fill="#D9A55B" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-45,-50 Q-45,-110 0,-110 Q45,-110 45,-50" fill="none" stroke="{OL}" stroke-width="7"/></g>')
def house(x, y):
    return (f'<g transform="translate({x},{y})"><path d="M-90,0 L0,-80 L90,0 Z" fill="#E53935" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-70" y="0" width="140" height="100" fill="#FFE0A3" stroke="{OL}" stroke-width="6"/><rect x="-20" y="40" width="40" height="60" fill="#8D5524" stroke="{OL}" stroke-width="5"/></g>')
def pocket(x, y):
    return (f'<g transform="translate({x},{y})"><path d="M-80,-60 L80,-60 L70,60 Q0,95 -70,60 Z" fill="#3B8FD9" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-50,-20 L50,40 M50,-20 L-50,40" stroke="#E53935" stroke-width="9"/></g>')
def bank(x, y):   # generic bank building, no logo
    return (f'<g transform="translate({x},{y})"><path d="M-110,-40 L0,-110 L110,-40 Z" fill="#9AA5B1" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<rect x="{-95+i*50}" y="-35" width="24" height="110" fill="#E8EDF2" stroke="{OL}" stroke-width="5"/>' for i in range(4))
            + f'<rect x="-115" y="75" width="230" height="22" fill="#9AA5B1" stroke="{OL}" stroke-width="6"/></g>')
def shop(x, y):
    return (f'<g transform="translate({x},{y})"><rect x="-100" y="-30" width="200" height="120" fill="#FFE0A3" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<path d="M{-100+i*50},-30 L{-100+i*50},-80 L{-50+i*50},-80 L{-50+i*50},-30 Z" fill="{["#E53935","#fff"][i%2]}" stroke="{OL}" stroke-width="5"/>' for i in range(4))
            + f'<rect x="-70" y="10" width="140" height="50" fill="#B5793F" stroke="{OL}" stroke-width="5"/></g>')
def garlic(x, y):
    return (f'<g transform="translate({x},{y})"><path d="M0,-80 Q-15,-55 -5,-40 Q-75,-20 -60,30 Q-40,70 0,70 Q40,70 60,30 Q75,-20 5,-40 Q15,-55 0,-80 Z" fill="#F5F0E6" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M0,-38 L0,68 M-30,-25 Q-40,30 -20,66 M30,-25 Q40,30 20,66" stroke="#C9BFA8" stroke-width="4" fill="none"/></g>')
HOOK = board(bag(270, 690, 1.0) + up(410, 640) + T(670, 600, "খাবার", 60, OL) + T(670, 700, "+৯.০৪%", 104, "#E53935")
             + T(670, 765, "নভেম্বর · মোট ৬.১৭%", 40, "#555"), 320)
EMI = board(house(290, 650) + up(450, 640) + T(690, 620, "লোনের কিস্তি", 62, OL) + T(690, 720, "বাড়বে?", 80, "#3B8FD9"), 320)
POCKET = board(pocket(300, 650) + T(680, 620, "দাম না থামলে", 58, OL) + T(680, 720, "সবার পকেট!", 74, "#E53935"), 320)
def stepbox(x, y, mon, val, col):
    return (f'<rect x="{x-140}" y="{y-110}" width="280" height="220" rx="16" fill="#fff" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-140}" y="{y-110}" width="280" height="62" rx="16" fill="{col}" stroke="{OL}" stroke-width="6"/>'
            + T(x, y - 62, mon, 40) + T(x, y + 45, val, 70, OL) + T(x, y + 95, "রেপো রেট", 30, "#555"))
RATE = board(stepbox(350, 650, "অক্টোবর", "৫.৫০%", "#3B8FD9") + T(540, 660, "→", 70, OL) + stepbox(730, 650, "৪ ডিসেম্বর", "৬%", "#E53935"), 320)
LIMIT = board(bank(260, 650) + T(680, 600, "সীমা ৬%", 64, OL) + T(680, 700, "এখন ৬.১৭%", 80, "#E53935"), 320)
VILLAGE = board(T(330, 600, "গ্রাম", 64, OL) + T(330, 710, "৬.৭৪%", 90, "#E53935") + T(540, 660, "·", 80, OL)
                + T(750, 600, "শহর", 64, OL) + T(750, 710, "৫.৪৬%", 90, "#3B8FD9"), 300)
def tomato(x, y): return f'<circle cx="{x}" cy="{y}" r="55" fill="#E53935" stroke="{OL}" stroke-width="6"/><path d="M{x-25},{y-50} L{x},{y-35} L{x+25},{y-50}" stroke="#3E9B3A" stroke-width="10" fill="none"/>'
def potato(x, y): return f'<ellipse cx="{x}" cy="{y}" rx="70" ry="48" fill="#C8955A" stroke="{OL}" stroke-width="6"/>'
CHEAP = board(tomato(270, 640) + down(380, 640) + potato(620, 645) + down(740, 640) + T(540, 760, "এক বছরে সস্তা", 50, "#3E9B3A"), 320)
GARLIC = board(garlic(280, 650) + up(410, 640) + T(680, 620, "রসুন", 70, OL) + T(680, 725, "+৬৫.৮৪%", 92, "#E53935"), 320)
DOSE = board(shop(290, 650) + T(690, 620, "ছোট ব্যবসা", 62, OL) + T(690, 720, "ডোজ কত?", 80, "#3B8FD9"), 320)
VS = board(T(300, 650, "মামা", 100, "#E53935") + T(540, 640, "বনাম", 60, OL) + T(780, 650, "দাদু", 100, "#3B8FD9")
           + T(540, 740, "কমেন্ট করো · লাইক · ফলো", 50, OL), 280)
def two(mm, ma, dm, da="explain"):
    return [{"id": "mama", "x": 280, "scale": .68, "mood": mm, "arm": ma, "look": "right"}, {"id": "dadu", "x": 800, "scale": .68, "mood": dm, "arm": da, "look": "left"}]
spec = {
 "badge": "#মামা_বনাম_দাদু", "headline": ["খাবার ৯% দামি,", "সুদও বাড়ল!"],
 "music": "music/upbeat__local-forecast.mp3", "music_volume": 0.08, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": {"mama": {"type": "uncle", "label": "পল্টু মামা"}, "dadu": {"type": "grandpa", "label": "দাদু"}, "tumpa": {"type": "daughter", "label": "টুম্পা"}},
 "scenes": [
  {"bg": "veranda", "zoom": [1.06, 1.0], "sfx": [{"type": "punch", "at": 0.05}], "chars": two("angry", "point", "neutral"),
   "props": [P(HOOK, -1, "line:1"), P(EMI, "line:1")],
   "lines": [line(0), line(1, set={"dadu": {"mood": "worry"}, "mama": {"arm": "down"}})]},
  {"bg": "veranda", "zoom": [1.0, 1.06], "chars": two("angry", "up", "neutral"),
   "props": [P(POCKET, -1, "line:1"), P(RATE, "line:1")],
   "lines": [line(2), line(3, set={"mama": {"mood": "worry", "arm": "down"}})]},
  {"bg": "village", "zoom": [1.05, 1.0], "sfx": [{"type": "whoosh_real", "at": 0}], "chars": two("angry", "point", "neutral"),
   "props": [P(LIMIT, -1, "line:1"), P(VILLAGE, "line:1")],
   "lines": [line(4), line(5, set={"mama": {"mood": "neutral", "arm": "down"}, "dadu": {"mood": "worry"}})]},
  {"bg": "veranda", "zoom": [1.0, 1.05], "sfx": [{"type": "pop_real", "at": 0.1}],
   "chars": [{"id": "mama", "x": 220, "scale": .66, "mood": "neutral", "look": "right"}, {"id": "tumpa", "x": 540, "scale": .66, "enter": "right", "mood": "happy", "arm": "up"},
             {"id": "dadu", "x": 860, "scale": .66, "mood": "neutral", "look": "left"}],
   "props": [P(CHEAP, -1, "line:1"), P(GARLIC, "line:1", "line:2"), P(DOSE, "line:2", "line:3"), P(VS, "line:3")],
   "lines": [line(6), line(7, set={"mama": {"mood": "angry", "arm": "point"}, "tumpa": {"mood": "shock", "arm": "down"}}),
             line(8, set={"dadu": {"arm": "explain", "mood": "worry"}, "mama": {"mood": "neutral", "arm": "down"}}),
             line(9, bubble=False, set={"tumpa": {"mood": "happy", "arm": "up"}, "dadu": {"mood": "smile"}})]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
