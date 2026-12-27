"""H3 "পিকনিকের গ্রুপ" (Sun 27 Dec, last Sunday of the year = picnic day) — rules/hashi-series.md. Pattern: H1/H2/H4 spec makers.
Usage: python3 scripts/specs/H3-spec-maker.py <folder with l0.mp3 + l0.json …>  -> <folder>/cartoon.json"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import cartoon_reel as CR
W = os.path.abspath(sys.argv[1]) + "/"
OL = "#2B2B2B"; S = f'stroke="{OL}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"'
WHO = ["mama", "tumpa", "tumpa", "mama", "dadu", "mama", "dadu", "mama"]
words = [json.load(open(W + f"l{i}.json")) for i in range(len(WHO))]
def line(i, **k):
    return {"who": WHO[i], "text": " ".join(w["text"] for w in words[i]), "pace": "normal", "pause_before": 0, "pause_after": k.pop("after", 0.0),
            "audio": {"url": f"file://{W}l{i}.mp3", "words": words[i]}, **k}
def who(cid, mood, arm="down", x=540, scale=.95, **k): return {"id": cid, "x": x, "scale": scale, "mood": mood, "arm": arm, **k}
b = lambda a, c: f"burst:{a}:{c}"
g = lambda x, y, z, s, r=0: f'<g transform="translate({x},{y}) rotate({r}) scale({z})">{s}</g>'
T = lambda x, y, s, z, f=OL, a="middle": CR.txt(x, y, s, z, f, None, anchor=a)

# ---- picnic ground: winter sky, trees, banner, mat (floor y = 1300)
TREE = lambda x, s: g(x, 1000, s, f'<rect x="-22" y="-40" width="44" height="300" fill="#8A5A34" {S}/><circle cx="0" cy="-120" r="150" fill="#3E9B4F" {S}/><circle cx="-90" cy="-40" r="100" fill="#47A85A" {S}/><circle cx="95" cy="-50" r="105" fill="#47A85A" {S}/>')
PICNIC = (f'<rect width="1080" height="1300" fill="#BFE3F7"/><circle cx="880" cy="380" r="70" fill="#FFE27A"/>'
          f'<ellipse cx="230" cy="330" rx="120" ry="40" fill="#fff"/><ellipse cx="320" cy="310" rx="80" ry="40" fill="#fff"/>'
          f'<path d="M0,960 Q270,880 540,940 T1080,900 L1080,1300 L0,1300 Z" fill="#7BC96F" stroke="{OL}" stroke-width="6"/>'
          + TREE(90, .9) + TREE(1000, 1.0)
          + f'<path d="M600,470 L600,900 M1040,470 L1040,900" stroke="#6D4C41" stroke-width="14"/><path d="M600,480 Q820,530 1040,480 L1040,590 Q820,640 600,590 Z" fill="#FFF3C4" {S}/>'
          + T(820, 585, "পিকনিক ২০২৬", 64, "#C62828")
          + f'<rect y="1290" width="1080" height="630" fill="#6DB85F"/><rect y="1290" width="1080" height="14" fill="{OL}" opacity=".4"/>'
          + f'<path d="M80,1360 L1000,1360 L1060,1560 L20,1560 Z" fill="#E53935" {S}/>' + "".join(f'<path d="M{80 + i*115},1360 L{20 + i*130},1560" stroke="#FFD23F" stroke-width="14"/>' for i in range(1, 8)))
BG = {"type": "svg", "behind": True, "at": -1, "svg": PICNIC}
# ---- props
def flames(x, y, z=1.0):
    return g(x, y, z, f'<path d="M-90,0 Q-110,-90 -50,-150 Q-40,-80 0,-60 Q-10,-150 50,-200 Q60,-110 100,-90 Q120,-30 90,0 Z" fill="#FF7043" {S}/><path d="M-50,0 Q-60,-60 -20,-90 Q-10,-40 20,-40 Q20,-100 50,-120 Q70,-50 60,0 Z" fill="#FFD23F"/>')
CHULHA = (f'<path d="M-300,0 L-300,-150 L300,-150 L300,0 Z" fill="#C0583A" {S}/>' + "".join(f'<path d="M-300,{-y} L300,{-y}" stroke="{OL}" stroke-width="5"/>' for y in (50, 100))
          + "".join(f'<path d="M{x},-150 L{x},-100 M{x+50},-100 L{x+50},-50 M{x},-50 L{x},0" stroke="{OL}" stroke-width="5"/>' for x in (-220, -60, 100, 240)) + f'<path d="M-110,0 L-110,-80 Q0,-130 110,-80 L110,0 Z" fill="#3A2418" {S}/>' + flames(0, 0, .8))
HANDI = (f'<path d="M-300,-40 Q-330,240 -170,330 L170,330 Q330,240 300,-40 Z" fill="#B0BEC5" {S}/><path d="M-230,10 Q-240,200 -130,280" fill="none" stroke="#fff" stroke-width="22" opacity=".55"/>'
         f'<ellipse cx="0" cy="-40" rx="320" ry="60" fill="#90A4AE" {S}/><ellipse cx="0" cy="-36" rx="280" ry="42" fill="#8D3B1E" {S}/>'
         + "".join(f'<ellipse cx="{x}" cy="{y}" rx="46" ry="22" fill="#B5532B" {S}/>' for x, y in ((-160, -40), (-40, -30), (90, -45), (200, -30)))
         + f'<path d="M-320,-20 q-60,-20 -60,40 M320,-20 q60,-20 60,40" fill="none" stroke="{OL}" stroke-width="18"/>')
STEAM = "".join(f'<path d="M{x},-120 q-40,-60 0,-120 q40,-60 0,-120" fill="none" stroke="#fff" stroke-width="18" stroke-linecap="round" opacity=".85"/>' for x in (-150, 0, 150))
KHUNTI = f'<rect x="-16" y="-260" width="32" height="300" rx="16" fill="#8A5A34" {S}/><path d="M-70,-420 L70,-420 L56,-250 L-56,-250 Z" fill="#CFD8DC" {S}/>'
PLATE = lambda r=150: f'<ellipse cx="0" cy="0" rx="{r}" ry="{r*.42:.0f}" fill="#ECEFF1" {S}/><ellipse cx="0" cy="-4" rx="{r*.72:.0f}" ry="{r*.28:.0f}" fill="#CFD8DC" stroke="{OL}" stroke-width="5"/>'
PLATES = "".join(f'<g transform="translate({(i % 2) * 8 - 4},{-i * 26})">{PLATE(110)}</g>' for i in range(25))
MEAT = (f'<path d="M-110,-150 L110,-150 L130,90 Q0,130 -130,90 Z" fill="#F5F5F5" fill-opacity=".9" {S}/><ellipse cx="-30" cy="0" rx="60" ry="44" fill="#E57373" {S}/><ellipse cx="45" cy="30" rx="58" ry="40" fill="#EF5350" {S}/>'
        f'<path d="M-110,-150 L-150,-220 M110,-150 L150,-220" stroke="{OL}" stroke-width="10"/>')
MAMA_COOK = {"wear": ["cap", "muffler"], "top": "sweater", "top_c": "#1E88E5", "hold": g(0, 60, 1.0, KHUNTI)}
# ---- the group chat (phone) with the three excuses
PH = (f'<rect x="150" y="440" width="780" height="960" rx="70" fill="#263238" {S}/><rect x="185" y="520" width="710" height="840" rx="26" fill="#ECE5DD"/>'
      f'<rect x="185" y="520" width="710" height="130" rx="26" fill="#1E8E5A"/><rect x="185" y="600" width="710" height="50" fill="#1E8E5A"/>'
      f'<circle cx="260" cy="585" r="42" fill="#FFD23F" {S}/>' + T(260, 604, "২৫", 44) + T(325, 605, "পিকনিক গ্রুপ", 56, "#fff", "start"))
def msg(y, name, nc, text, icon):
    return (f'<rect x="215" y="{y}" width="650" height="190" rx="30" fill="#fff" {S}/>' + T(245, y + 58, name, 44, nc, "start")
            + T(245, y + 145, text, 62, OL, "start") + g(790, y + 105, 1.0, icon))
FEVER = f'<circle r="52" fill="#FFCC80" {S}/><circle cx="-18" cy="-8" r="7" fill="{OL}"/><circle cx="18" cy="-8" r="7" fill="{OL}"/><path d="M-16,26 q16,-12 32,0" fill="none" stroke="{OL}" stroke-width="6"/><rect x="18" y="8" width="58" height="14" rx="7" fill="#fff" stroke="{OL}" stroke-width="5" transform="rotate(-20)"/><circle cx="78" cy="-8" r="11" fill="#E53935"/>'
TUMMY = f'<circle r="52" fill="#C5E1A5" {S}/><path d="M-26,-12 l14,8 M26,-12 l-14,8" stroke="{OL}" stroke-width="7"/><path d="M-22,28 q8,-14 16,0 q8,14 16,0 q8,-14 16,0" fill="none" stroke="{OL}" stroke-width="6"/>'
PAW = f'<ellipse cx="0" cy="18" rx="34" ry="28" fill="#FFB74D" {S}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="#FFB74D" {S}/>' for x, y in ((-36, -18), (-12, -38), (14, -38), (38, -18)))
# ---- the cat's birthday (full screen)
CAT = (f'<path d="M-150,250 Q-200,40 -110,-40 L110,-40 Q200,40 150,250 Z" fill="#FFA726" {S}/><path d="M160,200 Q300,180 260,40" fill="none" stroke="{OL}" stroke-width="40" stroke-linecap="round"/><path d="M160,200 Q300,180 260,40" fill="none" stroke="#FFA726" stroke-width="26" stroke-linecap="round"/>'
       f'<circle cx="0" cy="-130" r="150" fill="#FFA726" {S}/><path d="M-140,-180 L-120,-330 L-40,-250 Z M140,-180 L120,-330 L40,-250 Z" fill="#FFA726" {S}/>'
       f'<path d="M-60,-150 l30,-18 M60,-150 l-30,-18" stroke="{OL}" stroke-width="10"/><circle cx="-50" cy="-120" r="20" fill="{OL}"/><circle cx="50" cy="-120" r="20" fill="{OL}"/><circle cx="-44" cy="-128" r="7" fill="#fff"/><circle cx="56" cy="-128" r="7" fill="#fff"/>'
       f'<path d="M-14,-80 L14,-80 L0,-64 Z" fill="#F06292" {S}/><path d="M0,-64 q-24,30 -50,10 M0,-64 q24,30 50,10" fill="none" stroke="{OL}" stroke-width="7"/>'
       f'<path d="M-70,-80 L-190,-100 M-70,-66 L-190,-56 M70,-80 L190,-100 M70,-66 L190,-56" stroke="{OL}" stroke-width="5"/>'
       f'<path d="M-90,-250 L0,-470 L90,-250 Z" fill="#7E57C2" {S}/><path d="M-60,-320 L60,-320 M-35,-390 L35,-390" stroke="#FFD23F" stroke-width="16"/><circle cx="0" cy="-480" r="26" fill="#FFD23F" {S}/>')
CAKE = (f'<rect x="-190" y="-120" width="380" height="200" rx="22" fill="#F8BBD0" {S}/><path d="M-190,-60 q32,40 64,0 q32,40 64,0 q32,40 64,0 q32,40 64,0 q32,40 64,0 q32,40 60,0" fill="none" stroke="#fff" stroke-width="18"/>'
        + "".join(f'<rect x="{x-10}" y="-200" width="20" height="80" fill="#4FC3F7" stroke="{OL}" stroke-width="5"/><path d="M{x},-200 q-16,-24 0,-44 q16,20 0,44 Z" fill="#FFB300" stroke="{OL}" stroke-width="4"/>' for x in (-100, 0, 100))
        + f'<ellipse cx="0" cy="84" rx="230" ry="30" fill="#ECEFF1" {S}/>')
CONFETTI = "".join(f'<rect x="{x}" y="{y}" width="26" height="14" rx="4" fill="{c}" transform="rotate({r},{x},{y})"/>' for x, y, c, r in
                   ((120, 620, "#E53935", 20), (300, 560, "#FFD23F", -30), (780, 600, "#43A047", 40), (960, 700, "#4FC3F7", -10), (160, 1180, "#FFD23F", 50), (940, 1200, "#E53935", -40), (520, 520, "#AB47BC", 15)))
# ---- 25 dadus with plates (the big gag), drawn once with the renderer's own person()
dst = CR.style_of({"type": "grandpa"}); dst["hold"] = g(0, -10, 1.0, PLATE(120))
def dadu_at(x, y, sc, face="left"):
    return f'<g transform="translate(0,{y - CR.FLOOR})">' + CR.person({"id": "d"}, dst, 0.4, x, sc, "stand", "happy", [128, -15], 0, (0, 0), face, 0, 0, 0, 0) + "</g>"
CROWD = "".join(dadu_at(130 + c * 205 + (r % 2) * 50 - 25, 860 + r * 125, .38 + r * .05, "left" if (c + r) % 2 else "right") for r in range(5) for c in range(5))

spec = {
 "headline": ["পিকনিকে 'যাব'", "বলেছিল ২৫ জন!"], "headline_until": 2.4, "tags": False, "flash": False, "caption_y": 1440,
 "music": W + "music.mp3", "music_volume": 0.12, "premade_speed": 1.0, "pause_scale": 0.10, "sfx": False,
 "cast": {"mama": {"type": "uncle"}, "dadu": {"type": "grandpa"}, "tumpa": {"type": "daughter"}},
 "scenes": [
  # 1: proud mama with a pot bigger than himself, a tower of 25 plates
  {"bg": "#BFE3F7", "zoom": [1.12, 1.2], "focus_y": 930, "punch": .1, "chars": [who("mama", "happy", [150, -15], 390, .86, **MAMA_COOK)],
   "props": [BG, {"type": "svg", "behind": True, "at": -1, "svg": g(780, 1300, 1.0, CHULHA) + g(780, 820, .78, HANDI)},
             {"type": "sway", "at": -1, "amp": 0, "deg": 3, "hz": .7, "cx": 780, "cy": 700, "svg": g(780, 760, 1.0, STEAM)},
             {"type": "svg", "behind": True, "at": -1, "svg": g(120, 1290, .9, PLATES)},
             {"type": "stamp", "at": "পঁচিশ", "text": "২৫ জন!", "x": 790, "y": 650, "size": 110, "rot": -8},
             {"type": "svg", "at": "মাংস", "cx": 620, "cy": 1180, "svg": g(560, 1230, .8, MEAT) + g(680, 1240, .8, MEAT) + g(800, 1250, .8, MEAT)},
             {"type": "stamp", "at": "মাংস", "text": "১০ কেজি", "x": 690, "y": 1050, "size": 78, "rot": 6, "color": "#6D4C41"}],
   "lines": [line(0, after=.1)]},
  # 2: tumpa, phone buzzing
  {"bg": "#BFE3F7", "zoom": [1.6, 1.75], "focus_y": 520, "punch": .2, "chars": [who("tumpa", "worry", "phone", 540, .95)],
   "props": [BG] + [{"type": "svg", "at": .05 + i * .28, "cx": x, "cy": y, "svg": f'<circle cx="{x}" cy="{y}" r="44" fill="#E53935" {S}/>' + T(x, y + 18, n, 52, "#fff")} for i, (x, y, n) in enumerate(((700, 520, "১"), (760, 430, "২"), (680, 360, "৩")))],
   "lines": [line(1, after=.1)]},
  # 3: the excuses arrive, then the cat's birthday party fills the screen
  {"bg": b("#1E8E5A", "#22A066"), "zoom": [1.0, 1.04], "focus_y": 900, "punch": .1, "chars": [],
   "props": [{"type": "svg", "behind": True, "at": -1, "svg": PH},
             {"type": "svg", "at": 0.0, "cx": 540, "cy": 780, "svg": msg(690, "রাজু", "#1565C0", "জ্বর এসেছে, সরি!", FEVER)},
             {"type": "svg", "at": 1.45, "cx": 540, "cy": 990, "svg": msg(900, "পিন্টু", "#AD1457", "পেট খারাপ ভাই!", TUMMY)},
             {"type": "svg", "at": 3.3, "cx": 540, "cy": 1200, "svg": msg(1110, "বাপি", "#E65100", "আজ বেড়ালের...", PAW)},
             {"type": "mg", "k": "scene", "at": "বেড়ালের", "scene_bg": b("#7E57C2", "#9575CD"), "title": "বেড়ালের জন্মদিন!", "title_size": 100,
              "items": [{"type": "svg", "at": 0, "cx": 540, "cy": 900, "svg": CONFETTI},
                        {"type": "sway", "at": 0, "amp": 0, "deg": 4, "hz": 1.6, "cx": 470, "cy": 1100, "svg": g(470, 900, 1.0, CAT)},
                        {"type": "svg", "at": .15, "cx": 790, "cy": 1180, "svg": g(800, 1180, .8, CAKE)}]}],
   "lines": [line(2, after=.15)]},
  # 4: 25 -> 0
  {"bg": "#BFE3F7", "zoom": [1.6, 1.7], "focus_y": 520, "punch": .25, "chars": [who("mama", "shock", "up", 540, .95, **MAMA_COOK)],
   "props": [BG, {"type": "mg", "k": "count", "at": 0.0, "from": 25, "to": 0, "dur": .9, "suffix": " জন", "color": "#FF5252", "title": "আসছে কে?!", "bar": True, "bg": ["#8E1B1B", "#A82424"]}],
   "lines": [line(3, after=.1)]},
  # 5: dadu with a huge plate
  {"bg": "#BFE3F7", "zoom": [1.3, 1.4], "focus_y": 720, "punch": .25, "chars": [who("dadu", "happy", [132, -15], 560, .95, hold=g(0, -10, 1.0, PLATE(190)))],
   "props": [BG, {"type": "stamp", "at": "আছি", "text": "১ জন!", "x": 820, "y": 520, "size": 100, "rot": 8, "color": "#2E7D32"}], "lines": [line(4, after=.1)]},
  # 6: mama shocked, the spatula falls
  {"bg": b("#C75B12", "#DE6E1E"), "zoom": [1.7, 1.85], "focus_y": 500, "punch": .3, "chars": [who("mama", "shock", "up", 540, .95, **{**MAMA_COOK, "hold": None})],
   "props": [{"type": "toss", "at": 0.05, "x": 330, "y": 330, "dx": 60, "dy": 1100, "rot": 200, "dur": .8, "scale": 1.0, "svg": KHUNTI},
             {"type": "stamp", "at": "কেজি", "text": "একা ১০ কেজি?!", "x": 540, "y": 1100, "size": 78, "rot": -6}], "lines": [line(5, after=.15)]},
  # 7: dadu proud -> 25 dadus in rows with plates
  {"bg": "#BFE3F7", "zoom": [1.5, 1.6], "focus_y": 560, "punch": .2, "chars": [who("dadu", "happy", [132, -15], 540, .95, hold=g(0, -10, 1.0, PLATE(190)))],
   "props": [BG, {"type": "mg", "k": "scene", "at": "পঁচিশ", "scene_bg": b("#FF8F00", "#FFA000"), "title": "দাদু × ২৫", "title_size": 130,
                   "items": [{"type": "sway", "at": 0, "amp": 6, "deg": 0, "hz": 2.2, "cx": 540, "cy": 1100, "svg": CROWD}]}],
   "lines": [line(6, after=.45)]},
  # 8: CTA
  {"bg": "#BFE3F7", "zoom": [1.0, 1.06], "focus_y": 900, "punch": .15,
   "chars": [who("tumpa", "happy", "phone", 230, .78), who("mama", "happy", [150, -15], 520, .82, **MAMA_COOK), who("dadu", "happy", [132, -15], 800, .8, face="right", hold=g(0, -10, 1.0, PLATE(170)))],
   "props": [BG, {"type": "stamp", "at": "পাঠাও", "text": "গ্রুপে পাঠাও!", "x": 540, "y": 470, "size": 96, "rot": -5, "color": "#1E8E5A"},
             {"type": "mg", "k": "cta", "at": "কমেন্টে", "bg": ["#1E8E5A", "#22A066"], "items": ["কমেন্টে নাম", "লাইক", "ফলো"], "step": .6}], "lines": [line(7)]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
