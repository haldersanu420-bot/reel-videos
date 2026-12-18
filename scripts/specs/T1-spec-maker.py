import json
W = "/home/claude/work-t1/"
OL = "#2B2B2B"
M = [json.loads(l) for l in open(W + "media.jsonl")]
def words(i): return [{"text": t, "start": s, "end": e} for t, s, e in M[i]["w"] if not t.startswith("[")]
TXT = ["চুক্তি শেষ! এবার গঙ্গার এক ফোঁটা জলও দেব না!", "নদী কি তোর বাপের পুকুর, যে পাড় বেঁধে রাখবি?",
       "তিরিশ বছর তো দিলাম! আমাদের চাষি, কলকাতা বন্দর, এদের জল লাগে না?", "লাগে। কিন্তু ওপারের চাষিও তো ধান রুইবে। সে খাবে কী?",
       "ওরা গ্যারান্টি চাইছে! নদীতে জল না থাকলে গ্যারান্টি দেব কোত্থেকে?", "আর নিয়মই না থাকলে, কে কতটা নিল, মাপবে কে?",
       "পয়লা জানুয়ারি থেকে তো শুখা মরসুম। তখন কী হবে?", "আগে নিজের ঘর!", "আগে কথা বলে মীমাংসা!", "তুমি কার দলে? মামা, না দাদু?"]
WHO = ["mama", "dadu", "mama", "dadu", "mama", "dadu", "tumpa", "mama", "dadu", "tumpa"]
RED = ["চুক্তি শেষ!", "বাপের পুকুর", "জল লাগে না?", "সে খাবে কী?", "গ্যারান্টি", "মাপবে কে?", "শুখা মরসুম", "নিজের ঘর!", "মীমাংসা!", "কার দলে?"]
def line(i, bubble=True, **k):
    return {"who": WHO[i], "text": TXT[i], "bubble": bubble, "red": RED[i], "pace": "normal", "pause_before": 0, "pause_after": 0.12,
            "audio": {"url": "file://" + W + f"l{i}.mp3", "words": words(i)}, **k}
def T(x, y, s, size, col="#fff", w="bold"):
    return f'<text x="{x}" y="{y}" font-family="Noto Sans Bengali" font-weight="{w}" font-size="{size}" fill="{col}" text-anchor="middle" >{s}</text>'
BY = 545  # board centre y
def board(inner, h=300):
    return f'<g transform="translate(540,545) scale({0.9*260/h:.3f}) translate(-540,-640)">' + (f'<rect x="150" y="{640-h/2+10}" width="790" height="{h}" rx="34" fill="#000" opacity=".2"/>'
            f'<rect x="140" y="{640-h/2}" width="790" height="{h}" rx="34" fill="#FFF8E7" stroke="{OL}" stroke-width="8"/>' + inner) + '</g>'
def P(svg, at, until=None, **k):
    d = {"type": "svg", "cx": 540, "cy": BY, "svg": svg, "at": at, **k}
    if until is not None: d["until"] = until
    return d
RIVER = board('<path d="M330,500 C420,560 470,600 520,640 S640,720 760,770" stroke="#3B8FD9" stroke-width="34" fill="none" stroke-linecap="round"/>'
              '<line x1="560" y1="560" x2="560" y2="780" stroke="#9A7B4F" stroke-width="6" stroke-dasharray="14 10"/>'
              '<circle cx="520" cy="640" r="20" fill="#E53935" stroke="#2B2B2B" stroke-width="6"/>'
              + T(380, 720, "ফরাক্কা", 50, "#E53935") + T(300, 560, "ভারত", 46, "#2B2B2B") + T(800, 590, "বাংলাদেশ", 46, "#2B2B2B")
              + T(700, 690, "গঙ্গা → পদ্মা", 38, "#3B8FD9"), 320)
END = board(T(535, 625, "১২ ডিসেম্বর", 84, "#2B2B2B") + T(535, 725, "চুক্তির মেয়াদ শেষ", 64, "#E53935"), 260)
YRS = board(T(535, 650, "১৯৯৬  →  ২০২৬", 96, "#2B2B2B") + T(535, 735, "৩০ বছরের চুক্তি", 52, "#3B8FD9"), 260)
def field(x0, lab):
    rows = "".join(f'<path d="M{x0+10+i*34},770 q10,-50 -6,-90 M{x0+10+i*34},770 q-12,-46 10,-80" stroke="#3E9B3A" stroke-width="7" fill="none"/>' for i in range(8))
    return f'<rect x="{x0}" y="560" width="290" height="220" rx="20" fill="#B9E08F" stroke="{OL}" stroke-width="6"/>' + rows + T(x0 + 145, 625, lab, 48, "#2B2B2B")
FIELDS = board(field(165, "এপারের চাষি") + '<rect x="470" y="520" width="130" height="300" fill="#3B8FD9"/>' + field(615, "ওপারের চাষি"), 320)
GUAR = board(T(535, 625, "ন্যূনতম জলের", 72, "#2B2B2B") + T(535, 725, "গ্যারান্টি?", 92, "#E53935"), 260)
RULER = board('<rect x="220" y="560" width="120" height="200" rx="14" fill="#F2C14E" stroke="#2B2B2B" stroke-width="6"/>'
              + "".join(f'<line x1="220" y1="{580+i*20}" x2="{270 if i%5 else 300}" y2="{580+i*20}" stroke="#2B2B2B" stroke-width="5"/>' for i in range(9))
              + T(600, 640, "নিয়ম না থাকলে", 60, "#2B2B2B") + T(600, 730, "মাপবে কে?", 84, "#E53935"), 260)
DRY = board(T(535, 615, "শুখা মরসুম", 76, "#E53935") + T(535, 720, "১ জানুয়ারি – ৩১ মে", 70, "#2B2B2B"), 260)
SIDE_M = board(T(535, 615, "মামা:", 64, "#2B2B2B") + T(535, 720, "আগে নিজের ঘর", 80, "#E53935"), 260)
SIDE_D = board(T(535, 615, "দাদু:", 64, "#2B2B2B") + T(535, 720, "আগে আলোচনা", 80, "#3B8FD9"), 260)
VS = board(T(300, 690, "মামা", 100, "#E53935") + T(540, 680, "বনাম", 60, "#2B2B2B") + T(780, 690, "দাদু", 100, "#3B8FD9"), 260)
def two(mm, ma, dm, da="explain"):
    return [{"id": "mama", "x": 280, "scale": .68, "mood": mm, "arm": ma, "look": "right"}, {"id": "dadu", "x": 800, "scale": .68, "mood": dm, "arm": da, "look": "left"}]
spec = {
 "badge": "#মামা_বনাম_দাদু", "headline": ["চুক্তি শেষ!", "গঙ্গার জল কার?"],
 "music": "music/curious__investigations.mp3", "music_volume": 0.09, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": {"mama": {"type": "uncle", "label": "পল্টু মামা"}, "dadu": {"type": "grandpa", "label": "দাদু"}, "tumpa": {"type": "daughter", "label": "টুম্পা"}},
 "scenes": [
  {"bg": "veranda", "zoom": [1.0, 1.06], "sfx": [{"type": "punch", "at": 0.05}], "chars": two("angry", "point", "neutral"),
   "props": [P(END, -1, "line:1"), P(RIVER, "line:1")],
   "lines": [line(0), line(1, set={"dadu": {"mood": "smile"}})]},
  {"bg": "veranda", "zoom": [1.04, 1.0], "chars": two("angry", "up", "neutral"),
   "props": [P(YRS, -1, "line:1"), P(FIELDS, "line:1")],
   "lines": [line(2), line(3, set={"mama": {"mood": "worry", "arm": "down"}})]},
  {"bg": "veranda", "zoom": [1.0, 1.07], "sfx": [{"type": "whoosh_real", "at": 0}], "chars": two("angry", "point", "neutral"),
   "props": [P(GUAR, -1, "line:1"), P(RULER, "line:1")],
   "lines": [line(4), line(5, set={"mama": {"mood": "worry", "arm": "down"}})]},
  {"bg": "village", "zoom": [1.0, 1.05], "sfx": [{"type": "pop_real", "at": 0.1}],
   "chars": [{"id": "mama", "x": 220, "scale": .66, "mood": "neutral", "look": "right"}, {"id": "tumpa", "x": 540, "scale": .66, "enter": "right", "mood": "worry", "arm": "explain"},
             {"id": "dadu", "x": 860, "scale": .66, "mood": "neutral", "look": "left"}],
   "props": [P(DRY, -1, "line:1"), P(SIDE_M, "line:1", "line:2"), P(SIDE_D, "line:2", "line:3"), P(VS, "line:3")],
   "lines": [line(6), line(7, set={"mama": {"mood": "angry", "arm": "point"}}), line(8, set={"dadu": {"arm": "explain"}}),
             line(9, bubble=False, set={"tumpa": {"mood": "happy", "arm": "up"}})]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
