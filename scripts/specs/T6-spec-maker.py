"""T6 ইউরোপের চুক্তি — FIRST reel in "এডিটিং v2" (rules/torko-series.md §4a). Copy this file for T7, T8…:
change TXT/WHO, the scenes and the mg cutaways. Usage: python3 scripts/specs/T6-spec-maker.py <folder with l0.mp3, l1.mp3 …> → <folder>/cartoon.json"""
import json, os, re, subprocess, sys
W = os.path.abspath(sys.argv[1]) + "/"
OL = "#2B2B2B"
TXT = ["ইউরোপের গাড়িতে শুল্ক একশো দশ থেকে দশ শতাংশ! আমাদের গাড়ি কোম্পানির কী হবে?",
       "ধাপে ধাপে কমবে বটে। আর আমাদের নব্বই শতাংশ রপ্তানি ইউরোপে বিনা শুল্কে ঢুকবেক!",
       "ইউরোপের দুধ-ঘি এসে আমাদের চাষিকে মারবে না তো?",
       "দুধ, মুরগি আর অনেক ফসল চুক্তির বাইরে রাখা হয়েছে। চাষির ভয় নেই বটে!",
       "আর আমাদের জামাকাপড়, জুতো? ইউরোপে শুল্ক একেবারে শূন্য!",
       "চাষি বাঁচল, কারিগর জিতল — তাহলে তো ভারতেরই লাভ বেশি!",
       "তুমি কার দলে — মামা না দাদু? কমেন্টে লেখো, লাইক আর ফলো করো!"]
WHO = ["mama", "dadu", "mama", "dadu", "tumpa", "mama", "tumpa"]

def words(i):
    """Word times without paid transcription: split the clip at its pauses, match pauses to sentence ends, share time by letters."""
    f = W + f"l{i}.mp3"
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
    e = subprocess.run(["ffmpeg", "-i", f, "-af", "silencedetect=n=-35dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([-\d.]+)", e)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)] + [d]
    sil = list(zip(st, en))
    a = sil[0][1] if sil and sil[0][0] <= 0.05 else 0.0
    b = sil[-1][0] if sil and sil[-1][1] >= d - 0.06 else d
    mid = sorted((s for s in sil if s[0] > a + 0.2 and s[1] < b - 0.2), key=lambda s: s[0] - s[1])
    sents = [s.split() for s in re.split(r"(?<=[।!?—])\s+", TXT[i])]
    ln = lambda ws: sum(len(w) + 1 for w in ws)
    cuts = sorted(mid[:len(sents) - 1])
    if len(cuts) < len(sents) - 1:
        sents, cuts = [TXT[i].split()], []
    seg = list(zip([a] + [c[1] for c in cuts], [c[0] for c in cuts] + [b]))
    out = []
    for ws, (x, y) in zip(sents, seg):
        t = x
        for w in ws:
            q = (y - x) * (len(w) + 1) / ln(ws)
            out.append({"text": w, "start": round(t, 3), "end": round(t + q, 3)}); t += q
    return out

def line(i, **k):   # no "bubble": the caption already shows the words
    return {"who": WHO[i], "text": TXT[i], "pace": "normal", "pause_before": 0, "pause_after": 0.0,
            "audio": {"url": f"file://{W}l{i}.mp3", "words": words(i)}, **k}
def who(cid, mood, arm="down", x=540, scale=.95, **k): return {"id": cid, "x": x, "scale": scale, "mood": mood, "arm": arm, **k}
def cut(at, until=None, **k):
    d = {"type": "mg", "at": at, **k}
    if until: d["until"] = until
    return d
S = f'stroke="{OL}" stroke-width="7" stroke-linejoin="round"'
CAR = (f'<g><path d="M-190,30 L-170,-20 L-95,-32 L-50,-88 L70,-88 L120,-30 L180,-16 L190,30 Z" fill="#E53935" {S}/>'
       f'<path d="M-72,-36 L-38,-74 L2,-74 L2,-36 Z M20,-74 L62,-74 L94,-36 L20,-36 Z" fill="#BEE7FA" {S}/>'
       + "".join(f'<circle cx="{x}" cy="34" r="36" fill="#333" {S}/><circle cx="{x}" cy="34" r="14" fill="#ddd"/>' for x in (-105, 108)) + '</g>')
SHIRT = f'<path d="M-40,-80 Q0,-50 40,-80 L95,-50 L72,0 L50,-12 L50,85 L-50,85 L-50,-12 L-72,0 L-95,-50 Z" fill="#8E44AD" {S}/><path d="M0,-58 L0,80" stroke="#fff" stroke-width="6" stroke-dasharray="4 18" stroke-linecap="round"/>'
SHOE = f'<path d="M-85,-50 L-25,-50 L0,-12 Q75,-4 92,34 L92,50 L-88,50 Z" fill="#8D5524" {S}/><rect x="-90" y="42" width="184" height="20" rx="8" fill="#F5E6C8" {S}/><path d="M-15,-32 L-40,-18 M2,-12 L-22,4" stroke="#fff" stroke-width="7" stroke-linecap="round"/>'
BOX = f'<rect x="-65" y="-60" width="130" height="120" rx="10" fill="#D9A55B" {S}/><path d="M-65,-20 L65,-20 M0,-60 L0,-20" stroke="{OL}" stroke-width="6"/>'
CAN = f'<path d="M-70,-70 Q-90,-30 -90,0 L-90,130 Q0,165 90,130 L90,0 Q90,-30 70,-70 Z" fill="#CFD8DC" {S}/><rect x="-55" y="-125" width="110" height="60" rx="10" fill="#B0BEC5" {S}/><ellipse cx="0" cy="-125" rx="62" ry="18" fill="#fff" {S}/>' \
      f'<text x="0" y="70" font-family="Hind Siliguri" font-weight="700" font-size="84" fill="{OL}" text-anchor="middle">দুধ</text>'
RED, BLUE, GRN, ORG = ["#8E1B1B", "#A82424"], ["#173A8C", "#1F4AAE"], ["#146B3A", "#1A8449"], ["#C75B12", "#DE6E1E"]
b = lambda c: f"burst:{c[0]}:{c[1]}"
spec = {
 "headline": ["ইউরোপের সঙ্গে চুক্তি!", "জিতল কে?"], "headline_until": 2.2, "tags": False, "flash": False, "caption_y": 1400,
 "music": "music/funny__scheming-weasel.mp3", "music_volume": 0.2, "music_duck": "light", "premade_speed": 1.0, "pause_scale": 0.12, "sfx_gap": 0.9, "max_sfx": 18,
 "cast": {"mama": {"type": "uncle", "label": "পল্টু মামা"}, "dadu": {"type": "grandpa", "label": "দাদু"}, "tumpa": {"type": "daughter", "label": "টুম্পা"}},
 "scenes": [
  {"bg": b(RED), "zoom": [1.85, 2.05], "focus_y": 400, "punch": .25, "sfx": [{"type": "punch", "at": 0.05}], "chars": [who("mama", "angry", "up")],
   "props": [cut("শুল্ক", "আমাদের", k="count", bg=BLUE, title="ইউরোপের গাড়ি", icon=CAR, **{"from": 110, "to": 10}, dur=1.5, sub="আমদানি শুল্ক, ধাপে ধাপে")], "lines": [line(0)]},
  {"bg": "village", "zoom": [1.3, 1.42], "focus_y": 780, "punch": .15, "chars": [who("dadu", "smile", "explain")],
   "props": [cut("আমাদের", k="flow", bg=GRN, title="ভারতের রপ্তানি", left="ভারত", right="ইউরোপ", icons=[SHIRT, BOX, SHOE], big="৯০%", sub="বিনা শুল্কে!")], "lines": [line(1)]},
  {"bg": b(ORG), "zoom": [1.05, 1.2], "focus_y": 860, "punch": .3, "chars": [who("mama", "shock", "down", 330, .85)],
   "props": [{"type": "svg", "cx": 800, "cy": 900, "at": "দুধ", "svg": f'<g transform="translate(800,900) scale(1.7)">{CAN}</g>'}], "lines": [line(2)]},
  {"bg": "veranda", "zoom": [1.95, 2.15], "focus_y": 400, "punch": .15, "chars": [who("dadu", "smile", "explain")],
   "props": [cut("দুধ,", "চাষির", k="list", bg=BLUE, title="চুক্তির বাইরে", items=[["দুধ", True], ["মুরগি", True], ["অনেক ফসল", True]], step=.55)], "lines": [line(3)]},
  {"bg": b(["#6A1B9A", "#7B28AD"]), "zoom": [1.8, 1.95], "focus_y": 400, "punch": .2, "chars": [who("tumpa", "happy", "up")],
   "props": [cut("ইউরোপে", k="zero", bg=ORG, title="ইউরোপে ঢুকতে", icons=[SHIRT, SHOE], stamp="শুল্ক ০%", stamp_at=.7, sfx="slap")], "lines": [line(4)]},
  {"bg": b(["#FF9933", "#FFB061"]), "zoom": [1.8, 2.05], "focus_y": 400, "punch": .3, "sfx": [{"type": "victory", "at": "ভারতেরই"}], "chars": [who("mama", "happy", "up")],
   "props": [cut("চাষি", "তাহলে", k="list", bg=GRN, title="হিসেব কী বলছে?", items=[["চাষি বাঁচল", True], ["কারিগর জিতল", True]], step=.75, sfx="ding")], "lines": [line(5)]},
  {"bg": b(RED), "zoom": [1.0, 1.08], "focus_y": 900, "punch": .2, "chars": [who("mama", "angry", "point", 270, .82, look="right", face="right"), who("dadu", "smile", "explain", 810, .82, look="left")],
   "props": [{"type": "svg", "cx": 540, "cy": 560, "at": 0.0, "svg": f'<circle cx="540" cy="560" r="105" fill="#FFD23F" {S}/><text x="540" y="595" font-family="Hind Siliguri" font-weight="700" font-size="92" fill="{OL}" text-anchor="middle">VS</text>'},
             cut("কমেন্টে", k="cta", bg=BLUE, items=["কমেন্ট করো", "লাইক", "ফলো"], step=.55, sfx="pop_real")], "lines": [line(6)]},
 ]}
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False, indent=1)
