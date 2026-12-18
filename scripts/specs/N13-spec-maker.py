import json, math, random
# নিশির ডাক পর্ব ১৩ "ছাইয়ে দাদুর আংটি" — evening producer 18 Dec 2026. Audio files live in the work folder (not the repo).
# Needs music/sfx/ring_ting.ogg (self-made). ring()/hand()/hood()/wrap()/quilt() copied from N12-spec-maker.py.
W = "/home/claude/work-n13/"
OL = "#2B2B2B"; SK = "#E2AE85"; PALE = "#B4C9C4"; DT = 1 / 12
def P(svg, **k): return {"type": "svg", "cx": 0, "cy": 0, "svg": svg, "at": -1, **k}
def B(svg, **k): return P(svg, behind=True, **k)
def anim(fn, dur, front=False): return [(P if front else B)(fn(i * DT, i), at=round(i * DT, 4) if i else -1, until=round((i + 1) * DT, 4)) for i in range(int(dur / DT) + 1)]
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
def hood(x, s, c, h=675):
    return f'<g transform="translate({x},{1300-h*s}) scale({s})"><path d="M-250,620 Q-285,120 -165,-40 Q-100,-165 0,-165 Q100,-165 165,-40 Q285,120 250,620 Z" fill="{c}" stroke="{OL}" stroke-width="9"/></g>'
def wrap(x, s, c1, c2, h=675):
    return (f'<g transform="translate({x},{1300-h*s}) scale({s})"><path d="M-250,800 Q-290,250 -180,90 Q-110,150 0,165 Q110,150 180,90 Q290,250 250,800 Z" fill="{c1}" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-150,120 Q-40,300 60,800 M150,125 Q80,260 -30,420 M-215,300 Q-190,500 -200,790 M215,300 Q190,500 200,790" fill="none" stroke="{c2}" stroke-width="10"/></g>')
BED = (f'<rect x="90" y="640" width="760" height="560" rx="46" fill="#6E4326" stroke="{OL}" stroke-width="10"/><rect x="130" y="684" width="680" height="480" rx="30" fill="#85532F"/>'
       f'<rect x="190" y="760" width="560" height="330" rx="90" fill="#EFE6D6" stroke="{OL}" stroke-width="8"/>')
def quilt(top=1130):
    return (f'<path d="M-60,{top+70} Q180,{top-40} 470,{top} T1140,{top+40} V1990 H-60 Z" fill="#8E2F3F" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M-60,{top+120} Q180,{top+10} 470,{top+50} T1140,{top+90}" fill="none" stroke="#E9C46A" stroke-width="16"/>'
            + "".join(f'<path d="M{x},{top+170+((x//150)%2)*46} l36,36 l-36,36 l-36,-36 Z" fill="#E9C46A" opacity=".8"/>' for x in range(40, 1080, 150))
            + "".join(f'<path d="M{x},{top+330+((x//150)%2)*46} l36,36 l-36,36 l-36,-36 Z" fill="#5E1B2A"/>' for x in range(110, 1080, 150)))
# ---- scene 1: foggy dawn courtyard, cold ash, the ring in it
DAWN = ('<defs><linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A3556"/><stop offset="1" stop-color="#7C8AA8"/></linearGradient>'
        '<radialGradient id="ash" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#9C9A98"/><stop offset=".7" stop-color="#6E6C6A"/><stop offset="1" stop-color="#4A4036" stop-opacity="0"/></radialGradient></defs>'
        '<rect x="-60" y="-60" width="1200" height="1260" fill="url(#dk)"/>'
        + "".join(f'<g fill="#3A4466" opacity="{o}"><rect x="{x-10}" y="{y}" width="20" height="{1180-y}"/><ellipse cx="{x}" cy="{y}" rx="150" ry="110"/><ellipse cx="{x-90}" cy="{y+60}" rx="90" ry="70"/><ellipse cx="{x+90}" cy="{y+50}" rx="100" ry="70"/></g>'
                  for x, y, o in ((170, 640, .55), (930, 560, .7)))
        + '<path d="M-60,1000 Q300,960 560,990 T1140,970 V1200 H-60 Z" fill="#2E3650"/>'
        '<rect x="-60" y="1130" width="1200" height="860" fill="#4A3F36"/><path d="M-60,1130 H1140" stroke="#221B15" stroke-width="8"/>'
        + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="9" fill="#3A302A"/>' for x, y, r in ((200, 1330, 60), (900, 1420, 80), (760, 1560, 70), (300, 1620, 80)))
        + '<ellipse cx="540" cy="1250" rx="250" ry="70" fill="url(#ash)"/>'
        + "".join(f'<path d="M{x},{y} l{dx},{dy}" stroke="{c}" stroke-width="8" stroke-linecap="round"/>' for x, y, dx, dy, c in
                  ((420, 1250, 40, -14, "#2A2420"), (600, 1232, 50, 10, "#3B3129"), (480, 1275, -36, 6, "#2A2420"), (650, 1262, 30, -18, "#8E6527"), (380, 1230, 30, 8, "#C99A45"))))
def fog(t, i, y0=900, n=3):
    return "".join(f'<ellipse cx="{(x + t * sp) % 1500 - 200:.0f}" cy="{y0 + k * 170}" rx="520" ry="70" fill="#FFFFFF" opacity="{op}"/>'
                   for k, (x, sp, op) in enumerate(((100, 22, .2), (800, -18, .26), (400, 15, .22))[:n]))
def smoke(t):
    p = " ".join(f"{'M' if k == 0 else 'L'}{560 + math.sin(t * 1.6 + k * .55) * (6 + k * 3):.0f},{1225 - k * 40}" for k in range(12))
    return f'<path d="{p}" fill="none" stroke="#D8DCE6" stroke-width="7" stroke-linecap="round" opacity=".35"/>'
def tumpahand(t, i, grab=1.2, lift=1.7, end=3.7):
    """টুম্পার হাত from bottom-right: reaches into the ash, lifts the ring, flinches (hot)."""
    if t < grab: k = t / grab; hx, hy = 900 - 300 * k, 1700 - 430 * k; holds = False
    elif t < lift: hx, hy = 600, 1270; holds = True
    else:
        k = min(1, (t - lift) / (end - lift)); hx, hy = 600 + 40 * k, 1270 - 230 * k; holds = True
    sh = math.sin(t * 40) * 6 if t > lift and t < lift + .5 else 0          # flinch: it is hot
    g = .55 + .35 * math.sin(t * 6)
    r = "" if holds else ring(560, 1236, 1.6, g)
    held = ring(hx - 40 + sh, hy - 80, 1.5, g) if holds else ""
    arm = (f'<path d="M{hx+90+sh:.0f},{hy+110:.0f} L{hx+420:.0f},{hy+560:.0f}" stroke="{OL}" stroke-width="150" stroke-linecap="round"/>'
           f'<path d="M{hx+90+sh:.0f},{hy+110:.0f} L{hx+420:.0f},{hy+560:.0f}" stroke="#B5455F" stroke-width="132" stroke-linecap="round"/>')
    return r + arm + hand(hx + sh, hy, .62, 150 if not holds else 160, 1, col=SK, curl=.05 if not holds else .35, fade=False) + held
def yard(dur, start_ring=True):
    def f(t, i):
        return fog(t, i, 760, 2) + smoke(t) + (tumpahand(t, i) if start_ring else ring(560, 1236, 1.6, .55 + .35 * math.sin(t * 6)))
    return [B(DAWN)] + anim(f, dur) + anim(lambda t, i: fog(t + 7, i, 1180, 3), dur)
# ---- room at dawn
WIN = ('<rect x="760" y="380" width="260" height="300" fill="#8FA6D6"/><rect x="760" y="380" width="260" height="300" fill="#FFFFFF" opacity=".25"/>'
       f'<path d="M890,380 V680 M760,530 H1020" stroke="{OL}" stroke-width="10"/><rect x="760" y="380" width="260" height="300" fill="none" stroke="#6B4A2E" stroke-width="22"/>'
       '<path d="M760,690 L1020,690 L1130,1300 L520,1300 Z" fill="#9DB4FF" opacity=".10"/>')
ASH = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#D9D6D0" stroke="#6E6A66" stroke-width="3" opacity="{o}" transform="rotate({a},{x},{y})"/>'
              for x, y, rx, ry, o, a in ((330, 1095, 64, 26, .95, -10), (420, 1140, 52, 20, .9, 8), (530, 1110, 44, 18, .85, -4), (585, 1170, 56, 20, .8, 12), (470, 1200, 76, 16, .75, 0), (300, 1180, 40, 14, .8, 20)))
ASH += '<path d="M395,1080 l48,-12" stroke="#C99A45" stroke-width="8" stroke-linecap="round"/><path d="M548,1128 l30,10" stroke="#2A2420" stroke-width="7" stroke-linecap="round"/>'
GC = ("#8E8A86", "#66625F")
def room_dadu(x=430, s=1.0, ash=True):
    return [B(WIN), B(BED), B(hood(x, s, GC[1])), P(wrap(x, s, *GC))] + ([P(ASH)] if ash else []) + [P(quilt(1250))]
BAREHAND = P(hand(640, 1080, 1.0, 6, -1, col=SK, back=True, mark=True, curl=.05, fade=False))
def heldring(t, i): return ring(395, 1010 + math.sin(t * 3) * 4, 1.0, .5 + .35 * math.sin(t * 5))
def tumpa_palm(t, i): return hand(395, 1060 + math.sin(t * 3) * 4, .55, 175, 1, col=SK, curl=.2, fade=False)
def fallring(t, i, t0):
    if t < t0: return hand(110, 1110, .6, 175, 1, col=SK, curl=.2, fade=False) + ring(110, 1060, 1.1, .4 + .3 * math.sin(t * 5))
    k = min(1, (t - t0) / .35)
    return hand(110, 1110 + 30 * k, .6, 175 - 25 * k, 1, col=SK, curl=.2, fade=False) + ring(110 + 30 * k, 1060 + 500 * k * k, 1.1, .3)
def words(lst): return [{"text": t, "start": s, "end": e} for t, s, e in lst]
def line(who, text, f, w, pb=0, pa=0.05, **k):
    return {"who": who, "text": text, "pace": "normal", "pause_before": pb, "pause_after": pa, "audio": {"url": "file://" + W + f, "words": w}, **k}
L1 = words([("ছাই", .24, .56), ("ঠান্ডা…", .64, 1.84), ("আংটিটা", 1.92, 2.32), ("এখনো", 2.4, 2.72), ("গরম!", 2.8, 3.68)])
L2 = words([("দাদু,", .16, 1.04), ("রাতে", 1.2, 1.52), ("উঠোনে", 1.6, 1.92), ("গিয়েছিলে?", 1.96, 2.8)])
L3 = words([("আমার", .16, .48), ("চাদরে…", .56, 1.44), ("উঠোনের", 1.76, 2.24), ("ছাই?", 2.32, 2.96)])
L4 = words([("কাল", .16, .4), ("রাতে…", .48, 1.2), ("আমিও", 1.52, 1.92), ("সাড়া", 1.96, 2.16), ("দিয়েছি…", 2.24, 3.04)])
GY = {"dark": 0.42, "glow": [560, 1200], "glow_color": "#9DB4FF"}
GR = {"dark": 0.46, "glow": [880, 540], "glow_color": "#9DB4FF"}
dadu = lambda m, l, x=430, s=1.0: [{"id": "dadu", "x": x, "scale": s, "pose": "sit", "mood": m, "look": l}]
spec = {"tags": False, "music": "music/suspense__night-vigil.mp3", "music_volume": 0.08, "ambience": "amb_night", "ambience_volume": 0.11,
 "premade_speed": 1.0, "pause_scale": 0.5, "sfx_volume": 1.0, "max_sfx": 7, "sfx_gap": 0.4,
 "cast": {"dadu": {"type": "grandpa"}, "tumpa": {"type": "daughter"}}, "grade": GY,
 "scenes": [
  {"bg": "#1A2036", "zoom": [1.0, 1.12], "focus_y": 1200, "sfx": [{"type": "ring_ting", "at": 0}],
   "chars": [], "props": yard(4.3), "lines": [line("tumpa", "ছাই ঠান্ডা… আংটিটা এখনো গরম!", "l1.mp3", L1)]},
  {"bg": "room", "zoom": [1.0, 1.08], "focus_y": 950, "grade": GR, "sfx": [{"type": "door_open", "at": 0.05}],
   "chars": dadu("worry", "left", 640) + [{"id": "tumpa", "x": 250, "scale": .95, "pose": "stand", "mood": "worry", "look": "right"}],
   "props": [B(WIN), B(BED), B(hood(640, 1.0, GC[1])), P(wrap(640, 1.0, *GC)), P(quilt(1250))] + [P(tumpa_palm(0, 0) + heldring(0, 0))],
   "lines": [line("tumpa", "দাদু, রাতে উঠোনে গিয়েছিলে?", "l2.mp3", L2)]},
  {"bg": "room", "zoom": [1.05, 1.22], "focus_y": 1150, "grade": GR, "sfx": [{"type": "swoosh", "at": 0.15}, {"type": "whoosh_real", "at": 1.6}],
   "chars": dadu("shock", "down"), "props": room_dadu(),
   "lines": [line("dadu", "আমার চাদরে… উঠোনের ছাই?", "l3.mp3", L3)]},
  {"bg": "room", "zoom": [1.15, 1.32], "focus_y": 820, "grade": GR, "sfx": [{"type": "clock_creepy", "at": 0.0}, {"type": "ring_ting", "at": 3.45}],
   "chars": dadu("worry", "right"), "props": room_dadu(ash=False) + anim(lambda t, i: fallring(t, i, 3.3), 4.2),
   "lines": [line("dadu", "কাল রাতে… আমিও সাড়া দিয়েছি…", "l4.mp3", L4, 0.35, 0.3)]},
  {"bg": "#1A2036", "zoom": [1.12, 1.12], "focus_y": 1200, "chars": [], "props": yard(1.8, False), "hold": 0.7, "lines": []}
 ]}
for s in spec["scenes"]: s["dim"] = 0.35
json.dump(spec, open(W + "cartoon.json", "w"), ensure_ascii=False); print("ok")
