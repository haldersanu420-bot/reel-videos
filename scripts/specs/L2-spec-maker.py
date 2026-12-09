import json, os, subprocess
D = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/reel-videos"
W = [x for x in json.load(open(f"{D}/words.json"))["words"] if x["type"] == "word"]
FIX = {"আটআশি": "আটাশি", "কিভাবে?": "কীভাবে?", "কি": "কী", "একশ": "একশো"}
for w in W:
    w["text"] = FIX.get(w["text"], w["text"])
os.makedirs(f"{D}/clips", exist_ok=True)
SRC = f"{REPO}/voice/L2.mp3"
n = [0]

def L(a, b, who="narrator", bubble=False, red=None, **kw):
    s = max(0.0, W[a]["start"] - 0.06)
    e = W[b]["end"] + 0.2
    if b + 1 < len(W):
        e = min(e, W[b + 1]["start"] - 0.01)
    n[0] += 1
    f = f"{D}/clips/l{n[0]:02d}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-ss", f"{s:.3f}", "-to", f"{e:.3f}", "-ac", "1", "-ar", "24000", f], check=True)
    ws = [{"text": W[i]["text"], "start": round(W[i]["start"] - s, 3), "end": round(W[i]["end"] - s, 3), "type": "word"} for i in range(a, b + 1)]
    ln = {"who": who, "text": " ".join(x["text"] for x in ws), "audio": {"url": "file://" + f, "words": ws},
          "pace": "normal", "pause_before": 0, "pause_after": 0.1}
    if bubble:
        ln["bubble"] = True
    if red:
        ln["red"] = red
    ln.update(kw)
    return ln

def card(lines, at=0.3, y=430, size=60, red=None, bg=None, x=540):
    p = {"type": "card", "lines": lines if isinstance(lines, list) else [lines], "at": at, "x": x, "y": y, "size": size}
    if red: p["red"] = red
    if bg: p["bg"] = bg
    return p

PUMP = {"type": "svg", "at": 0, "cx": 230, "cy": 1050, "svg":
        "<rect x='120' y='800' width='220' height='500' rx='20' fill='#E53935' stroke='#2B2B2B' stroke-width='8'/>"
        "<rect x='150' y='840' width='160' height='160' rx='10' fill='#FFF8E7' stroke='#2B2B2B' stroke-width='6'/>"
        "<text x='230' y='915' font-family='Noto Sans Bengali' font-size='48' font-weight='700' text-anchor='middle' fill='#2B2B2B'>₹১০০</text>"
        "<rect x='160' y='990' width='140' height='70' rx='8' fill='#263238'/>"
        "<path d='M175 1050 A55 55 0 0 1 285 1050' fill='none' stroke='#FFD23F' stroke-width='6'/>"
        "<line x1='230' y1='1050' x2='190' y2='1020' stroke='#E53935' stroke-width='6'/>"
        "<path d='M340 900 C400 900 410 1000 380 1100 L360 1180' fill='none' stroke='#2B2B2B' stroke-width='14'/>"
        "<rect x='340' y='1170' width='50' height='40' rx='8' fill='#455A64' stroke='#2B2B2B' stroke-width='5'/>"
        "<rect x='100' y='760' width='260' height='50' rx='10' fill='#FFD23F' stroke='#2B2B2B' stroke-width='6'/>"}
SHIP = {"type": "svg", "at": "line:0", "cx": 540, "cy": 950, "svg":
        "<path d='M120 1000 L420 1000 L380 1080 L160 1080 Z' fill='#455A64' stroke='#2B2B2B' stroke-width='8'/>"
        "<rect x='200' y='930' width='120' height='70' fill='#FFF8E7' stroke='#2B2B2B' stroke-width='6'/>"
        "<path d='M440 1030 L520 1030 M500 1010 L525 1030 L500 1050' stroke='#2B2B2B' stroke-width='10' fill='none'/>"
        "<rect x='560' y='900' width='60' height='180' fill='#90A4AE' stroke='#2B2B2B' stroke-width='6'/>"
        "<rect x='640' y='960' width='90' height='160' fill='#B0BEC5' stroke='#2B2B2B' stroke-width='6'/>"
        "<path d='M760 1030 L840 1030 M820 1010 L845 1030 L820 1050' stroke='#2B2B2B' stroke-width='10' fill='none'/>"
        "<rect x='870' y='940' width='90' height='140' rx='10' fill='#E53935' stroke='#2B2B2B' stroke-width='6'/>"
        "<text x='270' y='1140' font-family='Noto Sans Bengali' font-size='40' text-anchor='middle' fill='#2B2B2B'>জাহাজ</text>"
        "<text x='645' y='1140' font-family='Noto Sans Bengali' font-size='40' text-anchor='middle' fill='#2B2B2B'>শোধনাগার</text>"
        "<text x='915' y='1140' font-family='Noto Sans Bengali' font-size='40' text-anchor='middle' fill='#2B2B2B'>পাম্প</text>"}

def bar(parts, at, cy=780):
    # stacked horizontal bar: parts = [(label, value, color)]
    x = 140; s = ""
    for lab, v, col in parts:
        w = v * 8.4
        s += (f"<rect x='{x:.0f}' y='{cy-80}' width='{w:.0f}' height='160' fill='{col}' stroke='#2B2B2B' stroke-width='6'/>"
              f"<text x='{x+w/2:.0f}' y='{cy+15}' font-family='Noto Sans Bengali' font-size='50' font-weight='700' text-anchor='middle' fill='#fff'>{lab}</text>")
        x += w
    return {"type": "svg", "at": at, "cx": 540, "cy": cy, "svg": s}

CO = ("কোম্পানি ₹৫৩", 53, "#757575"); CE = ("কেন্দ্র ₹২২", 22, "#E53935"); VA = ("ভ্যাট ₹১৫", 15, "#C62828"); DL = ("₹৪.৪", 4.4, "#1E88E5")
dad = lambda x, **k: dict({"id": "dad", "x": x}, **k)
dau = lambda x, **k: dict({"id": "daughter", "x": x}, **k)
gpa = lambda x, **k: dict({"id": "grandpa", "x": x}, **k)
unc = lambda x, **k: dict({"id": "uncle", "x": x}, **k)

S = []
def sc(bg, chars, lines, props=None, **kw):
    d = {"bg": bg, "chars": chars, "lines": lines}
    if props: d["props"] = props
    d.update(kw); S.append(d)

# ch1 পাম্পে ঝগড়া 0:00
sc("village", [dad(700, arm="point", mood="angry", look="left")], [L(0, 7, "dad", True, "এটুকু"), L(8, 13)], [PUMP], zoom=[1.0, 1.06], sfx=[{"type": "fail", "at": 1.2}])
sc("village", [dad(520, mood="worry", look="right"), dau(860, enter="right", mood="worry", look="left")], [L(14, 17), L(18, 24, "daughter", True, "ঠিক করে কে?")], [PUMP, card("দাম ঠিক করে কে?", at="line:1", red="দাম ঠিক করে কে?")])
sc("village", [dad(600, mood="worry", arm="explain")], [L(25, 27), L(28, 30)], [PUMP], zoom=[1.0, 1.1])
sc("room", [dau(300, mood="smile"), dad(780, mood="worry")], [L(31, 39), L(40, 49)],
   [card("এক লিটারের টাকা কোথায় যায়?", at="line:0", y=360, size=54), card("যুদ্ধেও দাম বাড়েনি কেন?", at="line:1", y=500, size=54, red="যুদ্ধেও দাম বাড়েনি কেন?")])
# ch2 তেল আসে কোথা থেকে
sc("night", [gpa(300, pose="sit", arm="explain"), dau(620, pose="sit"), dad(880, pose="sit")], [L(50, 54), L(55, 68, "grandpa")],
   [card("কাঁচা তেল: প্রায় ৯০% বিদেশ থেকে", at="line:1", size=52)], dim=0.1)
sc("night", [gpa(300, pose="sit"), dau(700, mood="shock", arm="up")], [L(69, 71), L(72, 73, "daughter", True, "নব্বই ভাগ!")], dim=0.1, zoom=[1.0, 1.08])
sc("night", [gpa(380, arm="explain"), dau(780, pose="sit", mood="worry")], [L(74, 83, "grandpa")], [card("২০২৫-২৬: ৮৮.৭%", at="আটাশি", size=70, red="২০২৫-২৬: ৮৮.৭%")], dim=0.1)
sc("#DFF1FB", [], [L(84, 87, "narrator"), L(88, 95, "narrator")], [SHIP])
sc("night", [gpa(300, mood="happy"), dau(760, mood="worry", arm="explain")], [L(96, 102, "daughter", True), L(103, 104), L(105, 110, "grandpa", True, set={"grandpa": {"mood": "happy"}})], dim=0.1,
   sfx=[{"type": "laugh_man", "at": "line:1"}])
sc("night", [gpa(300), dau(760, mood="worry")], [L(111, 116)], [card("মাঝখানে আর কে কে?", y=450, size=66, red="মাঝখানে আর কে কে?")], dim=0.1)
# ch3 এক লিটারের ভাগ
sc("room", [unc(820, enter="right", mood="happy", arm="wave"), dau(300, mood="smile")], [L(117, 121), L(122, 124), L(125, 128, "uncle", True)],
   [{"type": "svg", "at": "line:1", "cx": 700, "cy": 900, "svg": "<rect x='640' y='840' width='120' height='150' rx='8' fill='#FFF8E7' stroke='#2B2B2B' stroke-width='6'/><line x1='660' y1='880' x2='740' y2='880' stroke='#90A4AE' stroke-width='6'/><line x1='660' y1='915' x2='740' y2='915' stroke='#90A4AE' stroke-width='6'/><line x1='660' y1='950' x2='720' y2='950' stroke='#90A4AE' stroke-width='6'/>"}],
   sfx=[{"type": "door_open", "at": 0.1}])
sc("room", [unc(780, arm="explain"), dau(300)], [L(129, 141, "uncle")], [card(["দিল্লি, এপ্রিল ২০২৫", "₹৯৪.৭৭ / লিটার"], at="চুরানব্বই", size=58, red="₹৯৪.৭৭ / লিটার")])
sc("#FFF3DC", [], [L(142, 149, "narrator"), L(150, 151, "narrator")], [bar([CO], "তেল"), card("এক লিটার পেট্রোল = ₹৯৪.৭৭", at=0.1, y=520, size=52)])
sc("#FFF3DC", [], [L(152, 156), L(157, 161), L(162, 169)],
   [bar([CO], 0), bar([CO, CE], "line:0"), bar([CO, CE, VA], "line:1"), bar([CO, CE, VA, DL], "line:2"), card("ডিলার কমিশন ≈ ₹৪.৪", at="line:2", y=1000, size=48, bg="#E3F2FD")])
sc("room", [dau(540, mood="shock", arm="up")], [L(170, 172), L(173, 177, "daughter", True, "সাঁইত্রিশ")], [card("কর ≈ ₹৩৭", at="সাঁইত্রিশ", x=840, y=420, size=80, red="কর ≈ ₹৩৭")], zoom=[1.0, 1.08])
sc("room", [unc(760, arm="explain"), dau(300)], [L(178, 183, "uncle"), L(184, 189, "uncle")], [card(["রাজ্যে রাজ্যে ভ্যাট আলাদা", "→ দামও আলাদা"], at="line:0", size=52, red="→ দামও আলাদা")])
sc("room", [unc(760, mood="worry"), dau(300, mood="worry")], [L(190, 195)], [card("রোজ সকালে দাম বদলায় কে?", y=450, size=60, red="রোজ সকালে দাম বদলায় কে?")])
# ch4 রোজ দাম বদলায় কে
sc("room", [gpa(320, arm="explain"), dad(800, pose="sit")], [L(196, 197), L(198, 214, "grandpa")],
   [{"type": "svg", "at": "সকাল", "cx": 560, "cy": 520, "svg": "<circle cx='560' cy='520' r='90' fill='#FFF8E7' stroke='#2B2B2B' stroke-width='8'/><line x1='560' y1='520' x2='560' y2='455' stroke='#2B2B2B' stroke-width='10'/><line x1='560' y1='520' x2='560' y2='590' stroke='#E53935' stroke-width='8'/>"},
    card("২০১৭ থেকে: রোজ সকাল ৬টায় নতুন দাম", at="line:1", y=730, size=46)])
sc("room", [gpa(320, arm="explain"), dad(800, pose="sit")], [L(215, 222, "grandpa")], [card(["বিশ্ববাজারে তেলের দাম", "+ ডলারের দাম"], size=56)])
sc("room", [dad(700, arm="point", mood="angry"), gpa(300)], [L(223, 224), L(225, 229, "dad", True, "আসল মালিক")])
sc("room", [gpa(340, arm="explain"), dad(800, mood="worry")], [L(230, 232, "grandpa"), L(233, 238, "grandpa")], [card("বড় ৩টে তেল কোম্পানি = সরকারি", at="line:1", size=50)])
sc("room", [gpa(340, arm="explain"), dad(800, mood="worry")], [L(239, 243, "grandpa"), L(244, 249)],
   [card("করের চাবি = সরকারের হাতে", at="line:0", size=52), card("যুদ্ধ লাগলে কী হয়?", at="line:1", y=600, size=60, red="যুদ্ধ লাগলে কী হয়?")])
# ch5 যুদ্ধ আর আটকে থাকা দাম
sc("#1B2440", [], [L(250, 258), L(259, 266)],
   [dict(SHIP, at=0), card("হরমুজ প্রণালীতে বাধা", at="line:1", y=500, size=62, red="হরমুজ প্রণালীতে বাধা")])
sc("#1B2440", [], [L(267, 277)],
   [{"type": "svg", "at": 0.2, "cx": 540, "cy": 950, "svg": "<path d='M200 1150 L450 1000 L600 1050 L880 760' fill='none' stroke='#E53935' stroke-width='22' stroke-linecap='round' stroke-linejoin='round'/><path d='M820 760 L900 740 L885 820 Z' fill='#E53935' stroke='#E53935' stroke-width='10'/>"},
    card("কাঁচা তেল +৫০%", at="পঞ্চাশ", y=480, size=76, red="কাঁচা তেল +৫০%")], sfx=[{"type": "magic_up", "at": "পঞ্চাশ"}])
sc("room", [dad(600, arm="up", mood="angry")], [L(278, 279), L(280, 285, "dad", True, "আকাশ")], zoom=[1.0, 1.06])
sc("night", [gpa(380, mood="worry"), dad(800, mood="shock")], [L(286, 289), L(290, 297, "grandpa")],
   [card("প্রায় আড়াই মাস দাম একই!", at="line:1", y=420, size=60, red="প্রায় আড়াই মাস দাম একই!")], twist=True, dim=0.15, zoom=[1.0, 1.1])
sc("room", [dau(800, mood="shock", arm="up"), gpa(320, arm="explain")], [L(298, 298, "daughter", True), L(299, 305, "grandpa")], [card("মার্চ ২০২৬: লিটারে কর ₹১০ কম", at="line:1", size=52)])
sc("room", [gpa(320, arm="explain"), dau(800, mood="worry")], [L(306, 311, "grandpa"), L(312, 319, "grandpa")], [card(["কোম্পানির লোকসান", "≈ ₹১,০০০ কোটি / দিন"], at="line:1", size=54, red="≈ ₹১,০০০ কোটি / দিন")])
sc("room", [gpa(320, arm="explain"), dad(800, mood="worry")], [L(320, 330, "grandpa"), L(331, 338, "grandpa")],
   [card("মে: কয়েক দফায় ≈ ₹৭.৫ বাড়ল", at="line:0", y=380, size=50), card("দিল্লি ₹১০২.১২", at="line:1", y=540, size=64, red="দিল্লি ₹১০২.১২")])
sc("#FFF3DC", [], [L(339, 344), L(345, 351), L(352, 353)],
   [{"type": "svg", "at": "line:1", "cx": 540, "cy": 900, "svg":
     "<circle cx='280' cy='900' r='150' fill='#1E88E5' opacity='0.85' stroke='#2B2B2B' stroke-width='8'/><circle cx='540' cy='900' r='150' fill='#757575' opacity='0.85' stroke='#2B2B2B' stroke-width='8'/><circle cx='800' cy='900' r='150' fill='#E53935' opacity='0.85' stroke='#2B2B2B' stroke-width='8'/>"
     "<text x='280' y='915' font-family='Noto Sans Bengali' font-size='44' font-weight='700' text-anchor='middle' fill='#fff'>বাজার</text><text x='540' y='915' font-family='Noto Sans Bengali' font-size='44' font-weight='700' text-anchor='middle' fill='#fff'>কোম্পানি</text><text x='800' y='915' font-family='Noto Sans Bengali' font-size='44' font-weight='700' text-anchor='middle' fill='#fff'>সরকার</text>"},
    card("দাম ঠিক করে তিনজনে মিলে", at="line:2", y=520, size=56, red="দাম ঠিক করে তিনজনে মিলে")])
# ch6 আমাদের কী করার আছে
sc("room", [unc(780, mood="worry"), gpa(320, arm="explain")], [L(354, 356), L(357, 361, "uncle", True), L(362, 363), L(364, 369, "grandpa"), L(370, 372, "grandpa", True)])
sc("village", [gpa(320, mood="happy", arm="explain"), unc(780, mood="smile")], [L(373, 376, "grandpa"), L(377, 380, "grandpa")],
   [card("কাছে গেলে হাঁটো", at="line:0", y=400, size=56), card("গাড়ি ঠিকমতো সার্ভিস", at="line:1", y=540, size=56)])
sc("room", [gpa(320, arm="explain"), unc(780, mood="worry")], [L(381, 392, "grandpa"), L(393, 397, "grandpa")],
   [card("গুজব নয় — কোম্পানির ঘোষণা দেখো", at="line:1", size=50, red="গুজব নয় — কোম্পানির ঘোষণা দেখো")])
sc("room", [dau(300, mood="smile", arm="wave"), dad(780, mood="smile")], [L(398, 407), L(408, 409)], [card(["তোমার শহরে ₹১০০-র", "ওপরে, না নিচে?"], at=0.2, size=60, red="ওপরে, না নিচে?")])
sc("room", [dau(300, mood="happy"), unc(780, mood="happy", arm="wave")], [L(410, 419), L(420, 426)],
   [card("সাবস্ক্রাইব করো", at="subscribe", y=400, size=64, bg="#FFEBEE", red="সাবস্ক্রাইব করো"), card("পরের পর্বে: নতুন রহস্য", at="line:1", y=560, size=52)])
sc("village", [dad(700, mood="happy", arm="point", look="left")], [L(427, 432), L(433, 439, "dad", True, "এটুকুই")], [PUMP], sfx=[{"type": "laugh_man", "at": "এটুকুই"}])

spec = {"badge": "রায়বাড়ি • পর্ব ১১", "aspect": "16:9", "music": "music/curious__investigations.mp3", "music_volume": 0.08,
        "premade_speed": 1.0, "pause_scale": 0.3, "max_sfx": 10,
        "cast": {"narrator": {"voice": "bn-IN-TanishaaNeural"},
                 "dad": {"type": "dad", "label": "বাবা নিতাই"}, "daughter": {"type": "daughter", "label": "টুম্পা"},
                 "grandpa": {"type": "grandpa", "label": "দাদু"}, "uncle": {"type": "uncle", "label": "পল্টু মামা"}},
        "scenes": S}
json.dump(spec, open(f"{D}/cartoon.json", "w"), ensure_ascii=False, indent=1)
print(len(S), "scenes", n[0], "lines")
