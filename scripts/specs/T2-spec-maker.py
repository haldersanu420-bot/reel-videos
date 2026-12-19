import json
# T2 পেঁয়াজের দাম — spec maker (morning producer 19 Dec 2026). Audio = EL v4 per line in W (media.jsonl = word timings).
W = "/home/claude/work-t2/"
OL = "#2B2B2B"
M = [json.loads(l) for l in open(W + "media.jsonl")]
def words(i): return [{"text": t, "start": s, "end": e} for t, s, e in M[i]["w"] if not t.startswith("[")]
TXT = ["এক বছরে পেঁয়াজের দাম দ্বিগুণেরও বেশি! সরকার দাম বেঁধে দিক!", "দাম বাঁধলে চাষি বাঁচবেক কী করে? উয়ার কথাটোও ভাব।",
       "আর আমরা? থলে নিয়ে যাই, অর্ধেক খালি নিয়ে ফিরি!", "গত মে মাসে মহারাষ্ট্রের হাটে চাষি পেয়েছে কেজিতে এক টাকা!",
       "সরকার তো পঁয়ত্রিশ টাকায় পেঁয়াজ বেচেছে! সারা বছর পারবে না কেন?", "তুই দশ টাকা দিলে চাষি পায় সাড়ে তিন। গলদ তো মাঝখানে!",
       "কলকাতায় দাম এখন একটু কমেছে। আবার বাড়লে তখন কী হবে?", "গরিবের পান্তা ভাতে পেঁয়াজটুকুও জুটবে না?",
       "যে ফলায়, তারও তো দু'বেলা ভাত জোটা চাই!", "তুমি কার দলে — মামা না দাদু? কমেন্টে লেখো, লাইক আর ফলো করো!"]
WHO = ["mama", "dadu", "mama", "dadu", "mama", "dadu", "tumpa", "mama", "dadu", "tumpa"]
RED = ["দ্বিগুণেরও বেশি!", "চাষি", "অর্ধেক খালি", "এক টাকা!", "সারা বছর", "মাঝখানে!", "আবার বাড়লে", "পান্তা ভাতে", "দু'বেলা ভাত", "লাইক আর ফলো"]
def line(i, bubble=True, **k):
    return {"who": WHO[i], "text": TXT[i], "bubble": bubble, "red": RED[i], "pace": "normal", "pause_before": 0, "pause_after": 0.1,
            "audio": {"url": "file://" + W + f"l{i}.mp3", "words": words(i)}, **k}
def T(x, y, s, size, col="#fff", w="bold"):
    return f'<text x="{x}" y="{y}" font-family="Noto Sans Bengali" font-weight="{w}" font-size="{size}" fill="{col}" text-anchor="middle" >{s}</text>'
BY = 545
def board(inner, h=300):
    return f'<g transform="translate(540,545) scale({0.9*260/h:.3f}) translate(-540,-640)">' + (f'<rect x="150" y="{640-h/2+10}" width="790" height="{h}" rx="34" fill="#000" opacity=".2"/>'
            f'<rect x="140" y="{640-h/2}" width="790" height="{h}" rx="34" fill="#FFF8E7" stroke="{OL}" stroke-width="8"/>' + inner) + '</g>'
def P(svg, at, until=None, **k):
    d = {"type": "svg", "cx": 540, "cy": BY, "svg": svg, "at": at, **k}
    if until is not None: d["until"] = until
    return d
def onion(x, y, r=60):
    return (f'<path d="M{x},{y-r-34} q-8,20 0,34" stroke="#3E9B3A" stroke-width="8" fill="none"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.92}" fill="#A0446E" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x},{y-r+4} q-{r*0.45},{r*0.9} 0,{r*1.75} M{x},{y-r+4} q{r*0.45},{r*0.9} 0,{r*1.75}" stroke="#D88AAE" stroke-width="5" fill="none"/>')
PCT = board(onion(270, 650, 70) + T(610, 650, "+১১৮%", 130, "#E53935") + T(610, 735, "নভেম্বর · এক বছরে", 44, OL), 300)
def sack(x, y):
    return (f'<path d="M{x-90},{y+90} q-10,-130 30,-170 h120 q40,40 30,170 z" fill="#C9A26B" stroke="{OL}" stroke-width="6"/>'
            + onion(x - 30, y - 90, 30) + onion(x + 25, y - 95, 28))
FARM = board(sack(300, 660) + T(650, 625, "চাষির কথা?", 78, "#3B8FD9") + T(650, 715, "দাম বাঁধলে…", 54, OL), 300)
BAG = board(f'<path d="M230,560 h180 l-20,220 h-140 z" fill="#E7D2A8" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M270,560 q50,-80 100,0" stroke="{OL}" stroke-width="7" fill="none"/>' + onion(320, 740, 26)
            + T(660, 630, "থলে", 70, OL) + T(660, 730, "অর্ধেক খালি", 74, "#E53935"), 300)
ONE = board(T(535, 600, "মে ২০২৬ · কিছু হাটে", 54, OL) + T(535, 720, "চাষি পেয়েছে ₹১ কেজি", 76, "#E53935"), 260)
VAN = (f'<rect x="200" y="600" width="210" height="120" rx="14" fill="#F2C14E" stroke="{OL}" stroke-width="6"/>'
       f'<rect x="410" y="640" width="80" height="80" rx="10" fill="#F2C14E" stroke="{OL}" stroke-width="6"/>'
       f'<circle cx="260" cy="730" r="26" fill="{OL}"/><circle cx="440" cy="730" r="26" fill="{OL}"/>')
GOV = board(VAN + T(710, 630, "সরকারি বিক্রি", 58, OL) + T(710, 735, "₹৩৫ কেজি", 96, "#3B8FD9"), 300)
SPLIT = board(T(535, 575, "তুমি দিলে ₹১০", 56, OL)
              + f'<rect x="200" y="610" width="245" height="90" fill="#3E9B3A" stroke="{OL}" stroke-width="6"/>'
              + f'<rect x="445" y="610" width="435" height="90" fill="#E53935" stroke="{OL}" stroke-width="6"/>'
              + T(322, 672, "চাষি ৩.৬", 44) + T(662, 672, "বাকি মাঝখানে", 44) + T(535, 760, "RBI গবেষণা, ২০২৪", 40, "#555"), 300)
KOL = board(T(535, 590, "কলকাতায় খুচরো দাম", 58, OL) + T(535, 700, "২০% কমেছে ↓", 92, "#3E9B3A") + T(535, 765, "৪ ডিসেম্বরের হিসেব", 38, "#555"), 300)
SIDE_M = board(T(535, 615, "মামা:", 64, OL) + T(535, 720, "আগে ক্রেতার থালা", 74, "#E53935"), 260)
SIDE_D = board(T(535, 615, "দাদু:", 64, OL) + T(535, 720, "আগে চাষির ভাত", 76, "#3B8FD9"), 260)
VS = board(T(300, 650, "মামা", 100, "#E53935") + T(540, 640, "বনাম", 60, OL) + T(780, 650, "দাদু", 100, "#3B8FD9")
           + T(540, 740, "কমেন্ট করো · লাইক · ফলো", 50, OL), 280)
def two(mm, ma, dm, da="explain"):
    return [{"id": "mama", "x": 280, "scale": .68, "mood": mm, "arm": ma, "look": "right"}, {"id": "dadu", "x": 800, "scale": .68, "mood": dm, "arm": da, "look": "left"}]
spec = {
 "badge": "#মামা_বনাম_দাদু", "headline": ["পেঁয়াজ +১১৮%!", "দাম কে ঠিক করবে?"],
 "music": "music/calm_info__wallpaper.mp3", "music_volume": 0.08, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": {"mama": {"type": "uncle", "label": "পল্টু মামা"}, "dadu": {"type": "grandpa", "label": "দাদু"}, "tumpa": {"type": "daughter", "label": "টুম্পা"}},
 "scenes": [
  {"bg": "veranda", "zoom": [1.06, 1.0], "sfx": [{"type": "punch", "at": 0.05}], "chars": two("angry", "point", "neutral"),
   "props": [P(PCT, -1, "line:1"), P(FARM, "line:1")],
   "lines": [line(0), line(1, set={"dadu": {"mood": "smile"}, "mama": {"arm": "down"}})]},
  {"bg": "veranda", "zoom": [1.0, 1.06], "chars": two("angry", "up", "neutral"),
   "props": [P(BAG, -1, "line:1"), P(ONE, "line:1")],
   "lines": [line(2), line(3, set={"mama": {"mood": "shock", "arm": "down"}})]},
  {"bg": "village", "zoom": [1.05, 1.0], "sfx": [{"type": "whoosh_real", "at": 0}], "chars": two("angry", "point", "neutral"),
   "props": [P(GOV, -1, "line:1"), P(SPLIT, "line:1")],
   "lines": [line(4), line(5, set={"mama": {"mood": "worry", "arm": "down"}})]},
  {"bg": "village", "zoom": [1.0, 1.05], "sfx": [{"type": "pop_real", "at": 0.1}],
   "chars": [{"id": "mama", "x": 220, "scale": .66, "mood": "neutral", "look": "right"}, {"id": "tumpa", "x": 540, "scale": .66, "enter": "right", "mood": "worry", "arm": "explain"},
             {"id": "dadu", "x": 860, "scale": .66, "mood": "neutral", "look": "left"}],
   "props": [P(KOL, -1, "line:1"), P(SIDE_M, "line:1", "line:2"), P(SIDE_D, "line:2", "line:3"), P(VS, "line:3")],
   "lines": [line(6), line(7, set={"mama": {"mood": "angry", "arm": "point"}}), line(8, set={"dadu": {"arm": "explain"}}),
             line(9, bubble=False, set={"tumpa": {"mood": "happy", "arm": "up"}})]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
