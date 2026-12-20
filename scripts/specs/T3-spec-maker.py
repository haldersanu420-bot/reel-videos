import json
# T3 বিদ্যুৎ বিল — spec maker (morning producer 20 Dec 2026). Audio = EL v4 per line in W (media.jsonl = word timings).
W = "/home/claude/work-t3/"
OL = "#2B2B2B"
M = [json.loads(l) for l in open(W + "media.jsonl")]
def words(i): return [{"text": t, "start": s, "end": e} for t, s, e in M[i]["w"] if not t.startswith("[")]
TXT = ["তিনশো ইউনিট পেরোলেই বিদ্যুৎ বিলে বাড়তি মাশুল! এটা কি ঠিক?",
       "আগে শোন কেনে। তিনশোর নীচে যারা, উয়াদের এক পয়সাও বাড়বেক নাই।",
       "গরমে ফ্যান, ফ্রিজ, জলের পাম্প চালালে মাঝারি ঘরও তো তিনশো পেরোয়!",
       "দু'কোটি তেরো লাখ গ্রাহক বাদ। বাড়ছে মোটে তিন লাখ পঁয়ষট্টি হাজারের।",
       "তাতেই সরকারের ঘরে বছরে এগারোশো পঞ্চাশ কোটি! পকেট তো আমাদেরই!",
       "দু'হাজার চোদ্দর পর মাশুল বাড়েনি। চাহিদা দ্বিগুণ হবেক, টাকা লাগবেক নাই?",
       "বাড়তিটা ইউনিটে ষোলো-সতেরো পয়সা। কারো কাছে সামান্য, কারো কাছে বোঝা!",
       "বলছে বাইরে থেকে কিনে পরে খরচ কমবে। সেটা তো পাকা কথা নয়!",
       "সত্তরের দশকের মতো লোডশেডিং ফিরলে, তখন কী বলবি?",
       "তুমি কার দলে — মামা না দাদু? কমেন্টে লেখো, লাইক আর ফলো করো!"]
WHO = ["mama", "dadu", "mama", "dadu", "mama", "dadu", "tumpa", "mama", "dadu", "tumpa"]
RED = ["বাড়তি মাশুল!", "এক পয়সাও", "মাঝারি ঘরও", "বাদ।", "এগারোশো পঞ্চাশ কোটি!", "দ্বিগুণ", "ষোলো-সতেরো পয়সা।", "পাকা কথা নয়!", "লোডশেডিং", "লাইক আর ফলো"]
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
def bolt(x, y, s=1.0):
    return f'<path transform="translate({x},{y}) scale({s})" d="M10,-70 L-40,10 L-5,10 L-20,70 L40,-15 L5,-15 L25,-70 Z" fill="#F2C14E" stroke="{OL}" stroke-width="6"/>'
def meter(x, y, val, col="#E53935"):
    return (f'<rect x="{x-95}" y="{y-75}" width="190" height="150" rx="18" fill="#DDE3EA" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-70}" y="{y-45}" width="140" height="55" rx="6" fill="#1E2A36" stroke="{OL}" stroke-width="4"/>'
            + T(x, y - 3, val, 44, col) + T(x, y + 55, "ইউনিট", 30, OL))
HOOK = board(bolt(240, 650, 1.1) + T(620, 600, "৩০০ ইউনিট পেরোলেই", 60, OL) + T(620, 700, "বাড়তি মাশুল!", 86, "#E53935")
             + T(620, 765, "বিধানসভায় পাশ · ১৫ ডিসেম্বর", 36, "#555"), 320)
UNDER = board(meter(280, 650, "২৯৯", "#7CFC8A") + T(650, 615, "৩০০-র নীচে:", 62, OL) + T(650, 715, "কোনো বাড়তি নেই", 66, "#3E9B3A"), 300)
def icon_fan(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="14" fill="{OL}"/>' + "".join(
        f'<ellipse cx="{x}" cy="{y-42}" rx="16" ry="38" fill="#9EC9F0" stroke="{OL}" stroke-width="5" transform="rotate({a},{x},{y})"/>' for a in (0, 120, 240)))
def icon_fridge(x, y):
    return (f'<rect x="{x-45}" y="{y-75}" width="90" height="150" rx="12" fill="#F4F6F8" stroke="{OL}" stroke-width="6"/>'
            f'<line x1="{x-45}" y1="{y-20}" x2="{x+45}" y2="{y-20}" stroke="{OL}" stroke-width="5"/><rect x="{x+22}" y="{y-60}" width="8" height="28" fill="{OL}"/>')
def icon_pump(x, y):
    return (f'<rect x="{x-60}" y="{y-30}" width="90" height="70" rx="10" fill="#3B8FD9" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x+30}" y="{y-10}" width="45" height="22" fill="#9EC9F0" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x+80},{y+20} q10,25 0,45" stroke="#3B8FD9" stroke-width="8" fill="none"/>')
HOME = board(icon_fan(230, 620) + icon_fridge(380, 640) + icon_pump(520, 650) + T(770, 625, "মাঝারি ঘর", 54, OL) + T(770, 715, "৩০০+ ?", 76, "#E53935"), 300)
def bar(x, y, w, col, lab, big):
    return f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="10" fill="{col}" stroke="{OL}" stroke-width="6"/>' + T(x + w/2 if w > 300 else x + w + 150, y + 50, lab, big, "#fff" if w > 300 else OL)
COUNT = board(bar(180, 560, 700, "#3E9B3A", "২.১৩ কোটি — বাদ", 56) + bar(180, 670, 40, "#E53935", "৩.৬৫ লাখ — বাড়বে", 44), 300)
def bag(x, y):
    return (f'<path d="M{x-80},{y+80} q-20,-110 30,-140 h100 q50,30 30,140 z" fill="#C9A26B" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M{x-30},{y-60} l-15,-30 h90 l-15,30" fill="#C9A26B" stroke="{OL}" stroke-width="6"/>' + T(x + 5, y + 40, "₹", 90, OL))
CRORE = board(bag(280, 640) + T(650, 610, "বছরে বাড়তি আয়", 54, OL) + T(650, 720, "~₹১,১৫০ কোটি", 84, "#E53935"), 300)
GRAPH = board(T(535, 560, "২০১৪-র পর প্রথম বদল", 50, OL)
              + f'<rect x="260" y="660" width="140" height="80" fill="#9EC9F0" stroke="{OL}" stroke-width="6"/>'
              + f'<rect x="650" y="600" width="140" height="140" fill="#3B8FD9" stroke="{OL}" stroke-width="6"/>'
              + T(330, 645, "১৩ GW", 44, OL) + T(720, 685, "২৭ GW", 40, "#fff") + T(330, 770, "এখন", 34, "#555") + T(720, 770, "২০৩৫", 34, "#555")
              + f'<path d="M420,690 L620,640" stroke="#E53935" stroke-width="10" marker-end="none"/><path d="M600,625 L630,638 L605,662 Z" fill="#E53935"/>', 320)
PAISA = board(meter(270, 650, "৩০১") + T(650, 610, "৩০০-র ওপরে:", 56, OL) + T(650, 705, "ইউনিটে ~১৬–১৭ পয়সা", 54, "#E53935"), 300)
OPEN = board(bolt(250, 650, 0.9) + T(640, 615, "বাইরে থেকে কেনা", 58, OL) + T(640, 720, "খরচ কমবে?", 84, "#3B8FD9"), 300)
def lantern(x, y):
    return (f'<rect x="{x-35}" y="{y-80}" width="70" height="20" fill="{OL}"/><path d="M{x},{y-110} q-30,0 -30,30 M{x},{y-110} q30,0 30,30" stroke="{OL}" stroke-width="6" fill="none"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="50" ry="60" fill="#FFB347" stroke="{OL}" stroke-width="6"/><ellipse cx="{x}" cy="{y}" rx="16" ry="28" fill="#FFF3B0"/>'
            f'<rect x="{x-55}" y="{y+55}" width="110" height="22" fill="{OL}"/>')
DARK = (f'<g transform="translate(540,545) scale(0.78) translate(-540,-640)"><rect x="150" y="500" width="790" height="300" rx="34" fill="#000" opacity=".2"/>'
        f'<rect x="140" y="490" width="790" height="300" rx="34" fill="#1E2430" stroke="{OL}" stroke-width="8"/>' + lantern(290, 660)
        + T(640, 630, "লোডশেডিং", 84, "#FFB347") + T(640, 720, "আবার ফিরবে?", 56, "#fff") + '</g>')
VS = board(T(300, 650, "মামা", 100, "#E53935") + T(540, 640, "বনাম", 60, OL) + T(780, 650, "দাদু", 100, "#3B8FD9")
           + T(540, 740, "কমেন্ট করো · লাইক · ফলো", 50, OL), 280)
def two(mm, ma, dm, da="explain"):
    return [{"id": "mama", "x": 280, "scale": .68, "mood": mm, "arm": ma, "look": "right"}, {"id": "dadu", "x": 800, "scale": .68, "mood": dm, "arm": da, "look": "left"}]
spec = {
 "badge": "#মামা_বনাম_দাদু", "headline": ["৩০০ ইউনিট পেরোলেই", "বাড়তি মাশুল!"],
 "music": "music/curious__investigations.mp3", "music_volume": 0.08, "premade_speed": 1.0, "pause_scale": 0.6,
 "cast": {"mama": {"type": "uncle", "label": "পল্টু মামা"}, "dadu": {"type": "grandpa", "label": "দাদু"}, "tumpa": {"type": "daughter", "label": "টুম্পা"}},
 "scenes": [
  {"bg": "veranda", "zoom": [1.06, 1.0], "sfx": [{"type": "punch", "at": 0.05}], "chars": two("angry", "point", "neutral"),
   "props": [P(HOOK, -1, "line:1"), P(UNDER, "line:1")],
   "lines": [line(0), line(1, set={"dadu": {"mood": "smile"}, "mama": {"arm": "down"}})]},
  {"bg": "veranda", "zoom": [1.0, 1.06], "chars": two("angry", "up", "neutral"),
   "props": [P(HOME, -1, "line:1"), P(COUNT, "line:1")],
   "lines": [line(2), line(3, set={"mama": {"mood": "shock", "arm": "down"}})]},
  {"bg": "village", "zoom": [1.05, 1.0], "sfx": [{"type": "whoosh_real", "at": 0}], "chars": two("angry", "point", "neutral"),
   "props": [P(CRORE, -1, "line:1"), P(GRAPH, "line:1")],
   "lines": [line(4), line(5, set={"mama": {"mood": "worry", "arm": "down"}})]},
  {"bg": "village", "zoom": [1.0, 1.05], "sfx": [{"type": "pop_real", "at": 0.1}],
   "chars": [{"id": "mama", "x": 220, "scale": .66, "mood": "neutral", "look": "right"}, {"id": "tumpa", "x": 540, "scale": .66, "enter": "right", "mood": "worry", "arm": "explain"},
             {"id": "dadu", "x": 860, "scale": .66, "mood": "neutral", "look": "left"}],
   "props": [P(PAISA, -1, "line:1"), P(OPEN, "line:1", "line:2"), P(DARK, "line:2", "line:3"), P(VS, "line:3")],
   "lines": [line(6), line(7, set={"mama": {"mood": "angry", "arm": "point"}}), line(8, set={"dadu": {"arm": "explain"}, "mama": {"mood": "worry", "arm": "down"}}),
             line(9, bubble=False, set={"tumpa": {"mood": "happy", "arm": "up"}})]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
