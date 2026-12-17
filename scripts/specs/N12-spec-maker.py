import json, math, random
# নিশির ডাক পর্ব ১২ — evening producer 17 Dec 2026. Audio files live in the work folder (not the repo).
# Needs music/sfx/fire_crackle.ogg (self-made). Everything that moves (flames, hands) = "behind" props swapped 12x per second.
W = "/home/claude/work-n12/"
OL = "#2B2B2B"; SK = "#E2AE85"; PALE = "#B4C9C4"; DT = 1 / 12
def P(svg, **k): return {"type": "svg", "cx": 0, "cy": 0, "svg": svg, "at": -1, **k}
def B(svg, **k): return P(svg, behind=True, **k)
def anim(fn, dur): return [B(fn(i * DT, i), at=round(i * DT, 4) if i else -1, until=round((i + 1) * DT, 4)) for i in range(int(dur / DT) + 1)]
# ---- courtyard
YARD = ('<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A2150"/><stop offset="1" stop-color="#3C4A86"/></linearGradient>'
        '<radialGradient id="pool" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FF9A3C" stop-opacity="0.85"/><stop offset="1" stop-color="#FF9A3C" stop-opacity="0"/></radialGradient>'
        '<filter id="bl" x="-40%" y="-60%" width="180%" height="220%"><feGaussianBlur stdDeviation="24"/></filter></defs>'
        '<rect x="-60" y="-60" width="1200" height="1260" fill="url(#sk)"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#DDE6FF"/>' for x, y in ((480, 210), (610, 330), (760, 190), (900, 300), (1010, 220), (560, 480), (980, 470)))
        + "".join(f'<g fill="#121838" opacity="{o}"><rect x="{x-9}" y="{y}" width="18" height="{1180-y}"/>'
                  + "".join(f'<path d="M{x},{y} q{dx*.5},{-abs(dx)*.5} {dx},{dy} q{-dx*.4},{-dy*.3-20} {-dx},{-dy}"/>' for dx, dy in ((-150, 70), (150, 70), (-110, 130), (110, 130), (-60, -40), (60, -40))) + '</g>'
                  for x, y, o in ((470, 520, .7), (960, 470, .8)))
        + '<path d="M-60,1010 Q300,950 560,1000 T1140,970 V1200 H-60 Z" fill="#0D1230"/>'
        '<rect x="-60" y="1130" width="1200" height="860" fill="#4A3524"/><path d="M-60,1130 H1140" stroke="#20160E" stroke-width="8"/>'
        + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="9" fill="#34241A"/>' for x, y, r in ((480, 1330, 60), (900, 1390, 80), (640, 1450, 50), (1010, 1260, 46), (760, 1540, 70), (300, 1600, 80))))
def fire(cx, by, s, t, i, jump=0.0):
    r = random.Random(i * 7 + 3)
    def tongue(x, w, h, c):
        lean = math.sin(t * 9 + x * .05) * 16 + r.uniform(-9, 9); h *= r.uniform(.86, 1.12) * (1 + jump)
        return f'<path d="M{x-w},0 C{x-w*1.1},{-h*.45} {x-w*.2+lean*.4},{-h*.5} {x+lean},{-h} C{x+w*.35+lean*.4},{-h*.55} {x+w*1.15},{-h*.4} {x+w},0 Z" fill="{c}"/>'
    f = "".join(tongue(x, w, h, "#F2641E") for x, w, h in ((-92, 44, 120), (-38, 54, 205), (28, 58, 235), (88, 44, 140)))
    f += "".join(tongue(x, w, h, "#FFB02E") for x, w, h in ((-56, 34, 110), (-6, 44, 165), (52, 36, 125)))
    f += "".join(tongue(x, w, h, "#FFF0A8") for x, w, h in ((-18, 24, 78), (26, 24, 84)))
    em = "".join(f'<circle cx="{math.sin(k*2.1+t*3)*80+k*13-50:.0f}" cy="{-((t*210+k*83)%430)-60:.0f}" r="{3+k%3}" fill="#FFC44D" opacity="{1-((t*210+k*83)%430)/470:.2f}"/>' for k in range(8))
    straw = "".join(f'<path d="M{-150+k*25},{12+(k%3)*8} L{-60+k*18+r.uniform(-2,2):.0f},{-26-(k%4)*9}" stroke="{("#C99A45","#8E6527","#E3BC66")[k%3]}" stroke-width="9" stroke-linecap="round"/>' for k in range(13))
    return (f'<ellipse cx="{cx}" cy="{by+30}" rx="{430*s}" ry="{120*s}" fill="url(#pool)" opacity="{.75+.2*math.sin(t*17):.2f}"/>'
            f'<g transform="translate({cx},{by}) scale({s})"><ellipse cx="0" cy="18" rx="180" ry="30" fill="#1B120B"/>{straw}{f}{em}</g>')
def star(x, y, r, o): return f'<path d="M{x},{y-r} L{x+r*.16},{y-r*.16} L{x+r},{y} L{x+r*.16},{y+r*.16} L{x},{y+r} L{x-r*.16},{y+r*.16} L{x-r},{y} L{x-r*.16},{y-r*.16} Z" fill="#FFFFFF" opacity="{o:.2f}"/>'
def ring(x, y, s=1.0, glint=0.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-31" y="-11" width="62" height="22" rx="9" fill="#EDF2F6" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-3" rx="23" ry="20" fill="#E3142B" stroke="#EDF2F6" stroke-width="7"/><ellipse cx="0" cy="-3" rx="27" ry="24" fill="none" stroke="{OL}" stroke-width="3"/><ellipse cx="-7" cy="-10" rx="7" ry="5" fill="#FFB3BC"/>'
            + (star(16, -18, 58 * glint, glint * .8) if glint > .05 else "") + '</g>')
def hand(cx, cy, s, rot, m=1, col=PALE, back=False, curl=0.0, rg=0, glint=0.0, mark=False, fade=True, sx=1.0, long=1.0, wrist="#0D1230"):
    """open hand, fingers up. m=-1 mirrors. rg=1 puts দাদুর আংটি on the ring finger."""
    F = ((-62, -17, 150), (-21, -5, 190), (21, 5, 178), (60, 16, 132))
    out = []; fw = 42 if col == SK else 35
    uid = f"w{int(cx)}{int(cy)}{m}"
    if fade: out.append(f'<defs><linearGradient id="{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs><path d="M-50,60 L50,60 L44,250 L-44,250 Z" fill="url(#{uid})"/>')
    th = "M-62,62 Q-128,28 -136,-46"
    out.append(f'<path d="{th}" fill="none" stroke="{OL}" stroke-width="54" stroke-linecap="round"/>')
    for k, (x, a, L) in enumerate(F):
        L = L * long * (1 - curl * (.28 + .1 * math.sin(k * 1.9)))
        tip = (x + math.sin(math.radians(a)) * L, -30 - math.cos(math.radians(a)) * L)
        seg = f'M{x},0 L{tip[0]:.1f},{tip[1]:.1f}'
        nail = f'<ellipse cx="{tip[0]:.1f}" cy="{tip[1]-2:.1f}" rx="11" ry="15" fill="{"#F7EDE6" if col == SK else "#4A5A57"}" stroke="{OL}" stroke-width="3" transform="rotate({a},{tip[0]:.1f},{tip[1]:.1f})"/>' if back else ""
        creases = "" if back else "".join(f'<path d="M{x+math.sin(math.radians(a))*L*q-14:.1f},{-30-math.cos(math.radians(a))*L*q:.1f} h28" stroke="{OL}" stroke-opacity=".35" stroke-width="4"/>' for q in (.35, .68))
        out.append(f'<path d="{seg}" stroke="{OL}" stroke-width="{fw+14}" stroke-linecap="round"/><path d="{seg}" stroke="{col}" stroke-width="{fw}" stroke-linecap="round"/>{nail}{creases}')
        if k == 2 and (rg or mark):
            px, py = x + math.sin(math.radians(a)) * L * .34, -30 - math.cos(math.radians(a)) * L * .34
            out.append(("R", px, py, a))
    palm = f'<path d="M-84,-20 Q-92,60 -62,112 Q0,142 62,112 Q92,60 84,-20 Q0,-52 -84,-20 Z" fill="{col}" stroke="{OL}" stroke-width="8"/>'
    flat = [o for o in out if isinstance(o, str)]; rr = [o for o in out if not isinstance(o, str)]
    body = "".join(flat) + palm + f'<path d="{th}" fill="none" stroke="{col}" stroke-width="40" stroke-linecap="round"/>'
    body += "".join(f'<path d="M{x},-6 L{x+math.sin(math.radians(a))*34:.0f},{-34}" stroke="{col}" stroke-width="{fw}"/>' for x, a, L in F)
    body += ('<path d="M-40,20 l-6,44 M-4,14 l0,50 M32,20 l5,44" stroke="#2B2B2B" stroke-opacity=".3" stroke-width="5" stroke-linecap="round"/>' if back else
             '<path d="M-58,30 Q-10,10 56,34 M-50,62 Q0,36 30,84" fill="none" stroke="#2B2B2B" stroke-opacity=".4" stroke-width="5" stroke-linecap="round"/>')
    for _, px, py, a in rr:
        body += (f'<g transform="translate({px:.1f},{py:.1f}) rotate({a})">' + (ring(0, 0, 1.0, glint) if rg else f'<rect x="-22" y="-13" width="44" height="26" rx="6" fill="#FBE3CF"/><path d="M-21,-13 h42 M-21,13 h42" stroke="#B5794F" stroke-width="5"/>') + '</g>')
    return f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot:.1f}) scale({s*m*sx:.3f},{s:.3f})">{body}</g>'
def yardfire(cx, by, s, jump=lambda t: 0):
    def f(t, i):
        c = .5 + .5 * math.sin(t * 2.2 - 1.2); bob = math.sin(t * 1.9) * 7
        return (hand(cx - 128*s, by - 285*s + bob, 1.0*s, -9 + 3*math.sin(t*1.5), 1, curl=c, long=1.12)
                + hand(cx + 128*s, by - 285*s - bob, 1.0*s, 9 - 3*math.sin(t*1.5), -1, curl=1-c, long=1.12) + fire(cx, by, s*.95, t, i, jump(t)))
    return f
# ---- wraps / bedding
def hood(x, s, c, h=675):
    return f'<g transform="translate({x},{1300-h*s}) scale({s})"><path d="M-250,620 Q-285,120 -165,-40 Q-100,-165 0,-165 Q100,-165 165,-40 Q285,120 250,620 Z" fill="{c}" stroke="{OL}" stroke-width="9"/></g>'
def wrap(x, s, c1, c2, h=675):
    return (f'<g transform="translate({x},{1300-h*s}) scale({s})"><path d="M-250,800 Q-290,250 -180,90 Q-110,150 0,165 Q110,150 180,90 Q290,250 250,800 Z" fill="{c1}" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-150,120 Q-40,300 60,800 M150,125 Q80,260 -30,420 M-215,300 Q-190,500 -200,790 M215,300 Q190,500 200,790" fill="none" stroke="{c2}" stroke-width="10"/></g>')
def houseside(cut):   # house wall with a barred window (hole), টুম্পা stands behind it
    return (f'<path fill-rule="evenodd" d="M-60,-60 H{cut} V1180 H-60 Z M34,590 H336 V1010 H34 Z" fill="#7A5F55" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-60,1060 H{cut} V1400 H-60 Z" fill="#5B3F35" stroke="{OL}" stroke-width="7"/><path d="M{cut-9},-60 V1400" stroke="#FFA654" stroke-width="10" opacity=".75"/>'
            f'<path d="M16,572 H354 V1028 H16 Z" fill="none" stroke="{OL}" stroke-width="46"/><path d="M16,572 H354 V1028 H16 Z" fill="none" stroke="#8A5A34" stroke-width="32"/>'
            + "".join(f'<rect x="{x}" y="590" width="13" height="422" fill="#3D3F49" stroke="{OL}" stroke-width="4"/>' for x in (80, 284)))
INW = '<rect x="0" y="590" width="370" height="430" fill="#3A2C4A"/>'
def scene_yard(dur):
    return [B(YARD), B(INW), B(hood(186, .7, "#7D2E46", 735))] + anim(yardfire(705, 1225, 1.12), dur) + [P(wrap(186, .7, "#B5455F", "#7D2E46", 735)), P(houseside(392))]
# ---- inside
def page(cx, cy, s, rot, grip=True):
    f = "".join(f'<rect x="{-236+(i%2)*8}" y="{-62+i*54}" width="128" height="52" rx="26" fill="{SK}" stroke="{OL}" stroke-width="7"/><ellipse cx="{-128+(i%2)*8}" cy="{-36+i*54}" rx="13" ry="11" fill="#F8DCC6"/>' for i in range(4)) if grip else ""
    rg = f'<g transform="translate(-190,74) rotate(90)">{ring(0,0,1.12,.0)}</g>' if grip else ""
    return (f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s})"><path d="M-170,-210 L150,-222 L166,-150 L140,-96 L170,-30 L146,40 L172,120 L150,214 L-160,206 Z" fill="#E9D49A" stroke="{OL}" stroke-width="8"/>'
            '<path d="M-60,60 q60,-40 110,20 q-40,60 -110,-20" fill="#C9A860" opacity="0.6"/>'
            + "".join(f'<path d="M-95,{y} q20,-16 40,0 t40,0 t40,0 {"t40,0 t26,0" if k % 2 else "t34,0"}" fill="none" stroke="#5B3A22" stroke-width="7" stroke-linecap="round"/>' for k, y in enumerate(range(-150, 170, 46))) + f + rg + '</g>')
GL = [770, 1020, 470, 730]
WINGLOW = ('<defs><radialGradient id="wg" cx="0.5" cy="1" r="1"><stop offset="0" stop-color="#FFA53C" stop-opacity=".95"/><stop offset="1" stop-color="#FF7A1E" stop-opacity=".1"/></radialGradient></defs>')
def winfire(t, i):
    o = .62 + .22 * math.sin(t * 15) * math.sin(t * 6.1) + .1 * ((i * 7) % 5) / 5
    return WINGLOW + f'<rect x="774" y="474" width="242" height="252" fill="url(#wg)" opacity="{o:.2f}"/><path d="M895,470 V730 M770,600 H1020" stroke="{OL}" stroke-width="8"/>' + f'<path d="M760,740 L1030,740 L1130,1300 L500,1300 Z" fill="#FFA53C" opacity="{o*.13:.3f}"/>'
BED = (f'<rect x="90" y="640" width="760" height="560" rx="46" fill="#6E4326" stroke="{OL}" stroke-width="10"/><rect x="130" y="684" width="680" height="480" rx="30" fill="#85532F"/>'
       f'<rect x="190" y="760" width="560" height="330" rx="90" fill="#EFE6D6" stroke="{OL}" stroke-width="8"/>')
def quilt(top=1130):
    return (f'<path d="M-60,{top+70} Q180,{top-40} 470,{top} T1140,{top+40} V1990 H-60 Z" fill="#8E2F3F" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M-60,{top+120} Q180,{top+10} 470,{top+50} T1140,{top+90}" fill="none" stroke="#E9C46A" stroke-width="16"/>'
            + "".join(f'<path d="M{x},{top+170+((x//150)%2)*46} l36,36 l-36,36 l-36,-36 Z" fill="#E9C46A" opacity=".8"/>' for x in range(40, 1080, 150))
            + "".join(f'<path d="M{x},{top+330+((x//150)%2)*46} l36,36 l-36,36 l-36,-36 Z" fill="#5E1B2A"/>' for x in range(110, 1080, 150)))
# ---- scene 3: from the window
IN3 = (f'<path fill-rule="evenodd" d="M-60,-60 H1140 V1990 H-60 Z M250,400 H1010 V1290 H250 Z" fill="#3A3157" stroke="{OL}" stroke-width="9"/>'
       f'<path d="M232,382 H1028 V1308 H232 Z" fill="none" stroke="{OL}" stroke-width="50"/><path d="M232,382 H1028 V1308 H232 Z" fill="none" stroke="#8A5A34" stroke-width="36"/>'
       + "".join(f'<rect x="{x}" y="400" width="15" height="890" fill="#3D3F49" stroke="{OL}" stroke-width="4"/>' for x in (410, 930)))
def ringfire(tr):
    def f(t, i):
        k = max(0, min(1, (t - tr + .45) / .4)); a = math.cos(math.pi * k); back = a < 0     # the hand turns over
        g = max(0, 1 - abs(t - tr - .25) / .45) if t > tr - .1 else 0; g = max(g, .35 + .25 * math.sin(t * 8)) if back else 0
        j = max(0, 1 - abs(t - tr) / .35) * .35
        return (hand(860, 935, .95, 12, -1, curl=.5 + .4*math.sin(t*2), long=1.1)
                + fire(730, 1270, 1.25, t, i, j)
                + hand(665, 800 + 8*math.sin(t*2), 1.45, -4, 1, curl=.12 + .08*math.sin(t*2.6), long=1.1, back=back, rg=1 if back else 0, glint=g, sx=max(.08, abs(a))))
    return f
def words(lst): return [{"text": t, "start": s, "end": e} for t, s, e in lst]
def line(who, text, f, w, pb=0, pa=0.05, **k):
    return {"who": who, "text": text, "pace": "normal", "pause_before": pb, "pause_after": pa, "audio": {"url": "file://" + W + f, "words": w}, **k}
L1 = words([("সবাই", .26, .8), ("তো", .88, .98), ("লেপে…", 1.04, 1.95), ("আগুন", 2.2, 2.64), ("পোহায়", 2.68, 2.98), ("কে?", 3.04, 3.32)])
L2 = words([("চতুর্থ", .16, .64), ("ডাকের", .72, 1.12), ("পর…", 1.24, 1.66), ("ও", 2.02, 2.16), ("উঠোনে", 2.24, 2.56), ("আসে।", 2.64, 3.02)])
L3 = words([("দাদু…", .18, .8), ("ওই", 1.3, 1.44), ("হাতে", 1.52, 1.76), ("তোমার", 1.78, 2.04), ("আংটি!", 2.08, 2.58)])
L4 = words([("আংটিটা", .16, .72), ("তো…", .8, 1.3), ("আমার", 1.66, 2.0), ("হাতেই", 2.04, 2.32), ("ছিল…", 2.4, 2.75)])
GY = {"dark": 0.36, "glow": [540, 980], "glow_color": "#FFB347"}
GR = {"dark": 0.40, "glow": [780, 700], "glow_color": "#FFB347"}
dadu = lambda m, l, x=430, s=1.0: [{"id": "dadu", "x": x, "scale": s, "pose": "sit", "mood": m, "look": l}]
GC = ("#8E8A86", "#66625F")
def slip(t, i):   # page falls out of his hand
    k = min(1, t / 1.0); return page(250 - 60*k, 1010 + 330*k*k, .62, -12 - 40*k, False)
TR = 1.98
spec = {"tags": False, "music": "music/suspense__darkest-child.mp3", "music_volume": 0.08, "ambience": "amb_night", "ambience_volume": 0.12,
 "premade_speed": 1.0, "pause_scale": 0.5, "sfx_volume": 1.0, "max_sfx": 7, "sfx_gap": 0.4,
 "cast": {"dadu": {"type": "grandpa"}, "tumpa": {"type": "daughter"}, "bablu": {"type": "son"}}, "grade": GY,
 "scenes": [
  {"bg": "#0F1228", "zoom": [1.0, 1.1], "focus_y": 1050, "sfx": [{"type": "fire_crackle", "at": 0}],
   "chars": [{"id": "tumpa", "x": 186, "scale": .7, "pose": "stand", "mood": "shock", "look": "right"}], "props": scene_yard(4.4),
   "lines": [line("tumpa", "সবাই তো লেপে… আগুন পোহায় কে?", "l1.mp3", L1)]},
  {"bg": "night", "zoom": [1.0, 1.12], "focus_y": 900, "grade": GR, "sfx": [{"type": "swoosh", "at": 1.75}],
   "chars": dadu("worry", "down"), "props": anim(winfire, 4.2) + [B(BED), B(hood(430, 1.0, GC[1])), P(wrap(430, 1.0, *GC)), P(quilt(1150)), P(page(650, 985, 1.0, 5))],
   "lines": [line("dadu", "চতুর্থ ডাকের পর… ও উঠোনে আসে।", "l2.mp3", L2)]},
  {"bg": "#0F1228", "zoom": [1.0, 1.16], "focus_y": 900, "grade": {"dark": 0.44, "glow": [640, 900], "glow_color": "#FFB347"}, "sfx": [{"type": "fire_crackle", "at": 0}, {"type": "boom", "at": "আংটি"}],
   "chars": [{"id": "bablu", "x": 190, "scale": 1.0, "pose": "stand", "mood": "shock", "look": "right"}], "props": [B(YARD)] + anim(ringfire(TR), 4.2) + [B(IN3), B(hood(190, 1.0, "#24506E", 735)), P(wrap(190, 1.0, "#3B7597", "#24506E", 735))],
   "lines": [line("bablu", "দাদু… ওই হাতে তোমার আংটি!", "l3.mp3", L3)]},
  {"bg": "night", "zoom": [1.04, 1.2], "focus_y": 900, "grade": GR, "sfx": [{"type": "whoosh_real", "at": 0.1}, {"type": "fire_crackle", "at": 1.6}],
   "chars": dadu("shock", "down"), "props": anim(winfire, 4.6) + [B(BED), B(hood(430, 1.0, GC[1])), P(wrap(430, 1.0, *GC)), 
      P(f'<path d="M700,1120 L735,1330" stroke="{OL}" stroke-width="122" stroke-linecap="round"/><path d="M700,1120 L735,1330" stroke="{SK}" stroke-width="106" stroke-linecap="round"/><path d="M720,1200 L765,1420" stroke="{OL}" stroke-width="186"/><path d="M721,1208 L765,1420" stroke="#8E8A86" stroke-width="168"/>'),
      P(hand(690, 1010, 1.25, 6, -1, col=SK, back=True, mark=True, curl=.05, fade=False)), P(quilt(1270)), P(page(205, 1235, .56, -38, False))],
   "lines": [line("dadu", "আংটিটা তো… আমার হাতেই ছিল…", "l4.mp3", L4, 0.4)]},
  {"bg": "#0F1228", "zoom": [1.03, 1.0], "focus_y": 1050, "sfx": [{"type": "fire_crackle", "at": 0}],
   "chars": [{"id": "tumpa", "x": 186, "scale": .7, "pose": "stand", "mood": "shock", "look": "right"}], "props": scene_yard(1.6), "hold": 0.05, "lines": []}
 ]}
for s in spec["scenes"]: s["dim"] = 0.3
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False); print("ok")
