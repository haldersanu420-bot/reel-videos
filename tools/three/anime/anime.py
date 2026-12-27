"""Anime look for the Raybari family: 3D bodies with cel shading + ink outline, and a face that is DRAWN every frame (SVG) and projected on the 3D head.
A = Ani("tumpa", x, y, turn); A.pose(t, talk, mood, look, L, R, ...). Hand targets in body space: feet 0, hips 1.2, shoulders 1.98, chin 2.2, eyes 2.55. moods: see EYES."""
import sys, os; sys.path.insert(0, "/home/claude/rv/tools/three")
from lib3d import *
import people as PP, subprocess
from mathutils import Matrix
TMP = "/tmp/aniface"; os.makedirs(TMP, exist_ok=True); INK = "#1E1420"; LD = Vector((-.52, -.62, .60)).normalized()
_m = {}
def memo(k, f):
    if k not in _m: _m[k] = f()
    return _m[k]
def shift(c, f, tint=(.62, .52, .82)): return tuple(lin(c)[i]*(f+(1-f)*tint[i]*.55) for i in range(3))+(1,)
def emit(m, col):
    e = m.n.new("ShaderNodeEmission"); m.put(e.inputs[0], col); m.t.links.new(e.outputs[0], m.out.inputs[0])
def ndl(m):
    g = m.n.new("ShaderNodeNewGeometry"); d = m.n.new("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"; m.t.links.new(g.outputs["Normal"], d.inputs[0]); d.inputs[1].default_value = LD; return d.outputs["Value"], g
def rich(m, c, g, k=1.):
    n = m.sep(g.outputs["Normal"]); up = m.math("MULTIPLY", m.math("ADD", n[2], .35, clamp=True), .16*k); c = m.mix(up, c, m.mix(1., c, (1.9, 1.75, 1.5, 1), "MULTIPLY"))
    f = m.n.new("ShaderNodeLayerWeight"); f.inputs[0].default_value = .5; d = m.n.new("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"; m.t.links.new(g.outputs["Normal"], d.inputs[0]); d.inputs[1].default_value = Vector((.80, .25, .45)).normalized()
    return m.mix(m.math("MULTIPLY", m.math("MULTIPLY", step(m, f.outputs["Facing"], .62, .03), step(m, d.outputs["Value"], .45, .04)), .60*k), c, lin("#FFF3DC"))
def step(m, v, a, w=.02): return m.math("DIVIDE", m.math("SUBTRACT", v, a-w), 2*w, clamp=True)
def ink():
    def f():
        m = NT("ink"); g = m.n.new("ShaderNodeNewGeometry"); e = m.n.new("ShaderNodeEmission"); e.inputs[0].default_value = lin(INK); t = m.n.new("ShaderNodeBsdfTransparent"); x = m.n.new("ShaderNodeMixShader"); m.put(x.inputs[0], g.outputs["Backfacing"]); m.t.links.new(e.outputs[0], x.inputs[1]); m.t.links.new(t.outputs[0], x.inputs[2]); m.t.links.new(x.outputs[0], m.out.inputs[0]); return m.m
    return memo("ink", f)
def toon(col, sh=.55, at=.12, rim=.0, spec=0, pat=None, key=""):
    """two flat tones; pat(m) -> (factor, colour) draws a second colour (stripes, border)"""
    def f():
        m = NT("toon"); v, g = ndl(m); a, b = lin(col), shift(col, sh)
        if pat: q, c2 = pat(m); a = m.mix(q, a, lin(c2)); b = m.mix(q, b, shift(c2, sh))
        c = m.mix(step(m, v, at), b, a)
        if spec:
            h = m.n.new("ShaderNodeVectorMath"); h.operation = "DOT_PRODUCT"; m.t.links.new(g.outputs["Normal"], h.inputs[0]); h.inputs[1].default_value = (LD+Vector((0, -1, .1))).normalized(); c = m.mix(m.math("MULTIPLY", step(m, h.outputs["Value"], spec, .008), .85), c, (1, 1, 1, 1))
        emit(m, rich(m, c, g)); return m.m
    return memo(f"t{col}{sh}{at}{spec}{key}", f)
def hairm(col, hi, zc=.27):
    def f():
        m = NT("hair"); v, g = ndl(m); o = m.sep(m.coord()); c = m.mix(step(m, v, .10), shift(col, .45), lin(col)); wob = m.math("MULTIPLY", m.math("SINE", m.math("MULTIPLY", o[0], 46)), .028)
        band = m.math("SUBTRACT", .034, m.math("ABSOLUTE", m.math("SUBTRACT", m.math("ADD", o[2], wob), zc))); f_ = m.math("MULTIPLY", step(m, band, 0, .004), step(m, v, .18)); emit(m, rich(m, m.mix(f_, c, lin(hi)), g, .8)); return m.m
    return memo("h"+col+str(zc), f)
def outline(o, w=.011):
    if not o.data.materials: return o
    o.data.materials.append(ink()); s = o.modifiers.new("ink", "SOLIDIFY"); s.thickness = w; s.offset = 1; s.use_flip_normals = True; s.use_rim = False; s.material_offset = 1; return o
def every(parent, w=.011):
    for o in parent.children_recursive:
        if o.type == "MESH" and not o.name.startswith("pm") and not any(m.name == "ink" for m in o.modifiers): outline(o, w)
# ------------------------------------------------ the drawn face: 1024 px = 1.0 unit, centre = head centre
def eye(q, op, mood, look, st):
    """one eye, drawn for the viewer's right (q=1) and mirrored for the left; highlights stay on the same side"""
    big = st["eye"]; W = 98*big; H = 128*big*(1.0 if st["girl"] else .80); lx, ly = look[0]*20*q, -look[1]*18; ir = st["iris"]; o = max(.0, op); g = f'<g transform="translate({512+q*182},{556 if st["girl"] else 560}) scale({q},1)">'
    lash = 17 if st["girl"] else 13
    if mood == "happyclosed" or o < .13:
        d = -1 if mood == "happyclosed" else 1; y = 20
        g += f'<path d="M{-W*.95},{y} Q0,{y+d*W*.9} {W*1.0},{y-4*d}" fill="none" stroke="{INK}" stroke-width="{lash+2}" stroke-linecap="round"/>' + (f'<path d="M{W*.8},{y+d*14} l{W*.34},{-16 if d>0 else 6}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>' if st["girl"] else "")
        return g+"</g>"
    top = -H*(.10+.90*o); bot = H*.80; tilt = {"angry": 26, "sly": 14, "sad": -16, "cry": -16, "worry": -12}.get(mood, 0)
    shp = f"M{-W*.92},{top*.18+tilt} C{-W*.80},{top*1.02+tilt} {W*.30},{top*1.22-tilt*.3} {W*.98},{top*.30-tilt*.5} C{W*1.0},{bot*.55} {W*.45},{bot*1.02} {W*.05},{bot} C{-W*.55},{bot} {-W*.90},{bot*.55} {-W*.92},{top*.18+tilt} Z"
    k = .52 if mood == "shock" else 1; rx, ry = 66*big*k, (94 if st["girl"] else 76)*big*k; cx, cy = -4+lx, -2+ly; i = f"e{q}"
    g += f'<defs><clipPath id="c{i}"><path d="{shp}"/></clipPath><linearGradient id="g{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ir[0]}"/><stop offset=".5" stop-color="{ir[1]}"/><stop offset="1" stop-color="{ir[2]}"/></linearGradient></defs><path d="{shp}" fill="#fff"/><g clip-path="url(#c{i})">'
    g += f'<path d="M{-W*1.1},{top*1.3} H{W*1.1} V{top*.42} Q0,{top*.86} {-W*1.1},{top*.42} Z" fill="#C9C2E0"/>'
    g += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#g{i})" stroke="{INK}" stroke-width="8"/><ellipse cx="{cx}" cy="{cy-4}" rx="{rx*.42}" ry="{ry*.48}" fill="#160C18"/><path d="M{cx-rx*.62},{cy+ry*.42} Q{cx},{cy+ry*1.02} {cx+rx*.62},{cy+ry*.42} Q{cx},{cy+ry*.70} {cx-rx*.62},{cy+ry*.42} Z" fill="{ir[3]}" opacity=".9"/>'
    hx = -1*q; wob = 6 if mood in ("cry",) else 0
    g += f'<ellipse cx="{cx+hx*rx*.38}" cy="{cy-ry*.42}" rx="{rx*.34+wob}" ry="{ry*.27+wob}" fill="#fff"/><circle cx="{cx-hx*rx*.42}" cy="{cy+ry*.36}" r="{rx*.17+wob}" fill="#fff"/>' + (f'<ellipse cx="{cx}" cy="{bot-10}" rx="{W}" ry="22" fill="#BFE8FF" opacity=".9"/>' if mood == "cry" else "") + "</g>"
    g += f'<path d="M{-W*1.0},{top*.12+tilt+8} C{-W*.82},{top*1.06+tilt} {W*.30},{top*1.27-tilt*.3} {W*1.02},{top*.27-tilt*.5} L{W*1.20},{top*.42-tilt*.5} C{W*.55},{top*1.52-tilt*.3} {-W*.78},{top*1.34+tilt} {-W*1.0},{top*.12+tilt+8} Z" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    if st["girl"]: g += f'<path d="M{W*.98},{top*.34} l{W*.36},{-H*.16} l{-W*.16},{H*.24} Z M{W*1.0},{top*.10} l{W*.30},{-H*.03} l{-W*.22},{H*.13} Z" fill="{INK}"/><path d="M{-W*.55},{top*1.30-12+tilt} Q{W*.2},{top*1.50-14} {W*.86},{top*.95-14}" fill="none" stroke="#8A4A3C" stroke-width="6" stroke-linecap="round"/>'
    g += f'<path d="M{-W*.42},{bot+1} Q{W*.1},{bot+7} {W*.60},{bot*.80}" fill="none" stroke="{INK}" stroke-width="{7 if st["girl"] else 6}" stroke-linecap="round"/>'
    return g+"</g>"
BROW = dict(happy=(0, -8), happyclosed=(0, -12), neutral=(0, 0), sad=(-24, -6), worry=(-24, -10), cry=(-28, -8), angry=(30, 16), shock=(-8, -40), sly=(18, 6), sparkle=(-4, -22), proud=(10, -10))
def face_svg(path, st, mood, op, talk, look, t):
    b = ""; sk = st["shade"]
    for q in (-1, 1): b += f'<ellipse cx="{512+q*262}" cy="690" rx="66" ry="30" fill="#FF7F7A" opacity=".50"/>' + "".join(f'<path d="M{512+q*262-26+i*24},704 l12,-26" stroke="#E2504F" stroke-width="5" stroke-linecap="round" opacity=".75"/>' for i in range(3))
    if st["girl"]: b += f'<path d="M60,60 H964 V430 C900,330 860,470 800,300 C740,420 690,440 640,300 C590,430 540,430 500,320 C450,440 400,420 350,310 C300,460 200,440 170,330 C140,460 100,440 60,470 Z" fill="{sk}" opacity=".85"/>'
    elif not st.get("glasses"): b += f'<path d="M60,60 H964 V400 C900,380 870,420 800,330 C740,430 680,400 620,340 C560,430 500,400 440,340 C380,430 320,410 250,330 C180,430 120,400 60,420 Z" fill="{sk}" opacity=".85"/>'
    em = "neutral" if mood in ("happy", "sparkle", "proud") else mood
    for q in (-1, 1): b += eye(q, op, em if mood != "happyclosed" else mood, look, st)
    if mood == "sparkle":
        for q in (-1, 1): b += f'<path d="M0,-44 L10,-10 L44,0 L10,10 L0,44 L-10,10 L-44,0 L-10,-10 Z" fill="#FFF6B0" transform="translate({512+q*182+look[0]*20},{540}) scale(1.05)"/>'
    a, dy = BROW[mood]; w = st["bw"]
    for q in (-1, 1): b += f'<g transform="translate({512+q*186},{(352 if st["girl"] else 392 if not st.get("glasses") else 366)+dy}) scale({q},1) rotate({a*.8})"><path d="M-84,14 Q-10,-34 {92},4 Q-6,{-34+w} -84,{14+w*.55} Z" fill="{st["brow"]}" stroke="{st["brow"]}" stroke-width="{w*.35}" stroke-linejoin="round"/></g>'
    b += f'<path d="M520,664 l-16,30 l20,4 Z" fill="{sk}"/>' if st["girl"] else f'<path d="M524,628 l-26,60 q14,12 34,4 Z" fill="{sk}"/><path d="M498,690 q16,12 36,2" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    my = 776 if st["girl"] else 800; o = talk if mood != "shock" else max(.8, talk)
    if o > .1:
        w = 58+20*(1-o) if mood != "shock" else 66; h = (16+92*o)*(1.35 if mood == "shock" else 1)
        up = -10 if mood not in ("cry", "worry", "sad") else 14
        b += f'<defs><clipPath id="m"><path d="M{512-w},{my+up} Q512,{my+up*-.6} {512+w},{my+up} Q{512+w*.86},{my+h} 512,{my+h} Q{512-w*.86},{my+h} {512-w},{my+up} Z"/></clipPath></defs><path d="M{512-w},{my+up} Q512,{my+up*-.6} {512+w},{my+up} Q{512+w*.86},{my+h} 512,{my+h} Q{512-w*.86},{my+h} {512-w},{my+up} Z" fill="#8E1F33" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/><g clip-path="url(#m)"><rect x="{512-w}" y="{my-22}" width="{2*w}" height="{30+8*o}" fill="#fff"/><ellipse cx="512" cy="{my+h+4}" rx="{w*.72}" ry="{h*.42}" fill="#FF7C86"/></g>'
    elif mood in ("sad", "worry", "cry", "angry"): b += f'<path d="M472,{my+14} Q512,{my-16} 552,{my+14}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    elif mood in ("sly", "proud"): b += f'<path d="M466,{my+4} Q520,{my+18} 560,{my-20}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    else: b += f'<path d="M462,{my-6} Q512,{my+32} 562,{my-6}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
    if st.get("mus"):
        c = st["mus"]; y = 742-10*o; L = st["musL"]
        for q in (-1, 1): b += f'<g transform="translate(512,{y}) scale({q},1)"><path d="{L}" fill="{c}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/></g>'
    if mood in ("worry", "cry"): b += f'<path d="M842,{430+18*((t*1.2)%1)} q34,58 0,78 q-34,-20 0,-78 Z" fill="#A9E4FF" stroke="{INK}" stroke-width="7"/>'
    if mood == "cry":
        for q in (-1, 1): b += f'<path d="M{512+q*182-34},648 q{q*10},{150+10*math.sin(t*20)} {q*6},230 h54 q{q*8},-90 {q*-6},-230 Z" fill="#9EDCFF" opacity=".9" stroke="{INK}" stroke-width="5"/>'
    if st.get("glasses"):
        for q in (-1, 1): b += f'<circle cx="{512+q*182}" cy="560" r="138" fill="#DFF3FF" fill-opacity="{.92 if mood == "sly" else .16}" stroke="{INK}" stroke-width="15"/><circle cx="{512+q*182}" cy="560" r="138" fill="none" stroke="#8D6A3C" stroke-width="7"/><path d="M{512+q*182-84},{500} l70,-62 M{512+q*182-70},{540} l110,-98" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".85"/>'
        b += f'<path d="M466,548 Q512,520 558,548" fill="none" stroke="{INK}" stroke-width="15"/>'
    open(path+".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024">{b}</svg>'); subprocess.run(["rsvg-convert", "-w", "820", "-o", path, path+".svg"], check=True)
CAST = {
 "tumpa": dict(girl=1, skin="#FFDCC2", shade="#E8A68C", eye=1.20, iris=("#2A1240", "#7A2FC0", "#D77BFF", "#F7C9FF"), brow="#2A1A30", bw=13, hair=("#2B1B3A", "#8E6BD0"), top="#8E44E8", trim="#FFD24A", low="#F6ECFF", sc=.95),
 "mama": dict(girl=0, skin="#F0B98C", shade="#C97F58", eye=1.12, iris=("#1C0F0A", "#6B3410", "#D98A2B", "#FFD890"), brow="#1A1216", bw=26, hair=("#1F1A28", "#6D6A9A"), top="#1F7BF0", trim="#FFF1CF", low="#454B63", sc=1.03, mus="#1A1216", musL="M2,-4 C40,-26 96,-20 132,8 C158,28 190,14 196,-22 C214,26 178,66 126,56 C80,48 40,36 2,24 Z"),
 "dadu": dict(girl=0, skin="#F6C79E", shade="#D28E68", eye=1.0, iris=("#101A24", "#2F5E7A", "#7CC4E0", "#D6F4FF"), brow="#F7F7FB", bw=36, hair=("#EDEDF5", "#FFFFFF"), top="#FFF8E6", trim="#B3202A", low="#FFF8E6", sc=.96, glasses=1, mus="#FFFFFF", musL="M2,-10 C50,-34 110,-14 150,30 C166,48 176,70 190,92 C140,84 60,64 2,26 Z")}
class Ani:
    def __init__(s, kind, x=0, y=0, turn=0, gripL=False, gripR=False):
        s.kind = kind; k = s.k = CAST[kind]; s.x, s.y, s.turn, s.sc = x, y, math.radians(turn), k["sc"]; s.root = R = empty(kind, (x, y, 0)); R.scale = (s.sc,)*3; s.bod = b = empty("bod", (0, 0, 0), R); G = k["girl"]
        SK = toon(k["skin"], .62); s.id = f"{kind}{id(s)%9999}"; tr = toon(k["trim"]); uvp = lambda lo, hi, c: (lambda m: (m.math("MULTIPLY", m.math("GREATER_THAN", m.sep(m.coord("UV"))[1], lo), m.math("LESS_THAN", m.sep(m.coord("UV"))[1], hi)), c))
        # legs
        if kind == "dadu":
            P = [[((.27+.10*(1-v)+(.016+.012*(1-v))*math.sin(a*13))*math.cos(a), (.27+.10*(1-v)+(.016+.012*(1-v))*math.sin(a*13))*.85*math.sin(a), .16+1.10*v) for a in np.linspace(0, 6.2832, 104, endpoint=False)] for v in np.linspace(0, 1, 18)]; grid("dhoti", P, toon(k["low"], pat=uvp(0, .07, k["trim"]), key="d"), R)
        else:
            for q in (-1, 1): tube("leg", [(q*.145, 0, .08), (q*.15, .01, .55), (q*(.10 if G else .13), 0, 1.22)], [.08, .09, .10] if G else [.105, .12, .15], toon(k["low"]), R)
        for q in (-1, 1): ball("shoe", (q*.15, -.07, .065), .115, toon("#C0392B" if G else "#5A3524", spec=.985), R, s=(.80, 1.55, .62))
        # torso
        if kind == "tumpa": pr = [(.02, .74), (.40, .74), (.385, .80), (.30, 1.12), (.225, 1.42), (.245, 1.68), (.27, 1.88), (.17, 2.02), (.085, 2.07)]; bm = toon(k["top"], pat=uvp(.115, .215, k["trim"]), key="k")
        elif kind == "mama": pr = [(.02, 1.10), (.31, 1.10), (.335, 1.18), (.315, 1.45), (.325, 1.72), (.285, 1.90), (.17, 2.03), (.10, 2.08)]; bm = toon(k["top"], pat=uvp(.42, .54, k["trim"]), key="s")
        else: pr = [(.02, 1.12), (.32, 1.12), (.335, 1.2), (.32, 1.5), (.32, 1.75), (.29, 1.92), (.18, 2.04), (.10, 2.08)]; bm = toon(k["top"])
        s.rad = lambda z: float(np.interp(z, [p[1] for p in pr[1:]], [p[0] for p in pr[1:]])); lathe("body", pr, bm, b, sy=.72); tube("neck", [(0, 0, 1.98), (0, -.01, 2.28)], [.085, .08] if G else [.11, .105], toon(k["shade"], .8), b); front = lambda x, z, o=.01: (x, -.72*math.sqrt(max(0, s.rad(z)**2-x*x))-o, z)
        s.rib = None
        if kind == "mama":
            O = toon("#FF9A1F"); PP.ring("m1", (0, -.01, 2.03), .185, .165, .068, O, b, tilt=.03, wob=.012); PP.ring("m2", (0, -.02, 2.12), .17, .16, .065, O, b, tilt=.05, wob=-.01); PP.ring("hem", (0, 0, 1.12), .315, .225, .035, toon("#1459B8"), b); s.rib = s.ribbon(b, O)
        if kind == "tumpa":
            for i in range(4): ball("bt", front(0, 1.92-i*.07), .016, tr, b, seg=14)
            D = toon("#FF5C8A"); s.rib = s.ribbon(b, D); PP.ring("dup", (0, 0, 2.02), .175, .14, .04, D, b, tilt=.05, wob=.015)
        if kind == "dadu":
            for z in np.linspace(1.25, 1.85, 5): ball("bt", front(0, z), .018, toon("#8A6A45"), b, s=(1, .5, 1), seg=14)
            P = [[((np.interp(1.98-.62*v-.04*math.sin(a*2)*v, [1.3, 1.6, 1.85, 1.98, 2.1], [.44, .42, .37, .29, .2])+.012*math.sin(a*17)*v)*math.cos(a), .80*(np.interp(1.98-.62*v, [1.3, 1.6, 1.85, 1.98, 2.1], [.44, .42, .37, .29, .2])+.012*math.sin(a*17)*v)*math.sin(a)+.01, 2.05-.66*v-.04*math.sin(a*2)*v) for a in np.radians(np.linspace(-64, 244, 80))] for v in np.linspace(1, 0, 24)]
            m = grid("shawl", P, toon("#9C4A22", pat=lambda m: (m.math("LESS_THAN", m.math("FRACT", m.math("MULTIPLY", m.sep(m.coord("UV"))[0], 15)), .16), "#F2CE8A"), key="sh"), b, wrap=False)
        # head
        s.head = empty("head", (0, 0, 2.14), R); hc = s.hc = empty("hc", (0, -.02, .48), s.head); zs = [.48, .455, .40, .30, .18, .05, -.08, -.20, -.30, -.38, -.435, -.465, -.475]; W = [0, .13, .25, .36, .415, .425, .41, .355, .27, .175, .095, .04, 0]; Df = [0, .12, .23, .32, .365, .38, .375, .355, .33, .29, .235, .20, .17]; Db = [0, .13, .26, .37, .42, .42, .37, .26, .13, .02, -.06, -.12, -.17]
        if not G: W = [0, .13, .25, .36, .415, .43, .425, .39, .325, .245, .155, .07, 0]
        q_ = np.linspace(0, 1, 60); f_ = lambda a: spline(np.array([[i, v, 0] for i, v in enumerate(a)]), 60)[:, 1]; Z, W_, F_, B_ = f_(zs), f_(W), f_(Df), f_(Db); al = np.linspace(0, 6.2832, 80, endpoint=False)
        P = [[(w*math.copysign(abs(math.cos(a))**.92, math.cos(a)), (fr if math.sin(a) < 0 else bk)*math.copysign(abs(math.sin(a))**.9, math.sin(a)), z) for a in al] for z, w, fr, bk in list(zip(Z, np.maximum(W_, 0), F_, B_))[::-1]]
        m = NT("face"); v, g = ndl(m); base = m.mix(step(m, v, -.02), lin(k["shade"]), lin(k["skin"])); o = m.sep(m.coord()); cv = m.n.new("ShaderNodeCombineXYZ"); m.put(cv.inputs[0], m.math("ADD", o[0], .5)); m.put(cv.inputs[1], m.math("ADD", o[2], .5)); im = s.im = m.n.new("ShaderNodeTexImage"); im.extension = "CLIP"; m.t.links.new(cv.outputs[0], im.inputs[0]); fr = m.math("LESS_THAN", o[1], -.02)
        s.fn = f"{TMP}/{s.id}.png"; face_svg(s.fn, k, "neutral", 1, 0, (0, 0), 0); im.image = bpy.data.images.load(s.fn); emit(m, m.mix(m.math("MULTIPLY", im.outputs[1], fr), base, im.outputs[0])); grid("faceM", P, m.m, hc)
        for q in (-1, 1): ball("ear", (q*.425, .03, -.07), .085, SK, hc, s=(.45, .8, 1.15), seg=24)
        s._hair(hc, kind, k)
        s.arm = []
        for q, gp in ((-1, gripL), (1, gripR)):
            ar = [.095, .092, .08, .068, .066] if G else [.105, .105, .098, .084, .08]; s.ar = ar; Pq, _, _ = PP.tubeP([(q*.2, 0, 1.9), (q*.32, 0, 1.7), (q*.36, -.05, 1.4), (q*.36, -.1, 1.2)], ar); oa = grid("arm", Pq, toon(k["top"]) if kind != "dadu" else toon(k["top"]), b); c = PP.ring("cuf", (0, 0, 0), ar[-1]*.86, ar[-1]*.86, .022, tr if G else toon("#1459B8") if kind == "mama" else toon(k["top"]), b, seg=12, n=32); h = PP.hand(b, gp, 1 if q < 0 else -1, SK); h.scale = (.70 if G else .86,)*3; s.arm.append((q, oa, c, h, gp))
        every(R, .010); s.pose(0)
    def ribbon(s, b, mat):
        o = grid("rib", s.ribP(0), mat, b, wrap=False); return o
    def ribP(s, t):   # scarf tail flying in the wind
        P = []; sg = 1 if s.kind == "mama" else -1; L = .95 if s.kind == "mama" else 1.15
        for v in np.linspace(0, 1, 26):
            a = v*4.2-t*7; cx = sg*(.12+L*v*.80); cy = .14+.10*v+.09*v*math.sin(a+.8); cz = 2.03+.05*math.sin(a)*v-.42*v*v*(1 if sg > 0 else .8); w = .085+.03*v; P.append([(cx-sg*.25*w*u, cy+.05*u*math.cos(a), cz+w*u) for u in np.linspace(-1, 1, 7)])
        return np.array(P)
    def _hair(s, hc, kind, k):
        H = hairm(*k["hair"]) if kind != "dadu" else toon("#F1F1F8", .70); sp = lambda pts, w, f=.5, n=26: tube("lock", pts, w, H, hc, seg=14, n=n, flat=f, caps=True)
        if kind == "tumpa":
            P = [[((.462)*math.sin(t)*math.cos(a), (.455)*math.sin(t)*math.sin(a)+.02, .06+.462*math.cos(t)) for a in np.linspace(0, 6.2832, 72, endpoint=False) for t in [v*np.interp(-math.sin(a), [-1, 0, .5, 1], [2.3, 1.75, 1.05, .72])+.001]] for v in np.linspace(0, 1, 26)]; grid("cap", P, H, hc)
            for i, (x, w, l) in enumerate(((-.33, .085, -.03), (-.21, .09, .10), (-.09, .085, .06), (.03, .085, .12), (.15, .09, .05), (.26, .085, .10), (.35, .07, -.02))): sp([(x*.45, -.18, .50), (x*.85, -.385+.12*abs(x), .37), (x*1.05, -.435+.30*abs(x), .22), (x*1.12+.035, -.425+.34*abs(x), l)], [.05, w, w*.75, .004], .45)
            for q in (-1, 1): sp([(q*.30, -.16, .42), (q*.44, -.19, .15), (q*.445, -.20, -.18), (q*.40, -.235, -.52), (q*.43, -.24, -.70)], [.05, .085, .075, .05, .004], .5, 40); sp([(q*.34, -.02, .36), (q*.475, -.04, .0), (q*.49, -.02, -.42), (q*.45, -.05, -.95)], [.06, .10, .10, .004], .55, 40)
            for i in range(7): x = -.36+.12*i; sp([(x*.8, .26, .3), (x*1.12, .38, -.1), (x*1.25, .37, -.7), (x*1.42+.03*math.sin(i*2.1), .34, -1.28-.1*(i % 2))], [.10, .13, .12, .004], .6, 44)
            sp([(0, -.02, .50), (.04, -.06, .62), (.14, -.10, .66), (.20, -.13, .58)], [.03, .03, .022, .003], .6)
            for q, r in ((0, .055), (1, .045), (2, .045), (3, .045), (4, .045), (5, .045)): ball("fl", (.36+(.055*math.cos(q*1.2566) if q else 0), -.255-(.02 if not q else 0), .27+(.055*math.sin(q*1.2566) if q else 0)), r if q else .03, toon("#FF4F7B") if q else toon("#FFE27A"), hc, seg=16)
            for q in (-1, 1): ball("er", (q*.43, -.03, -.19), .028, toon("#FFD24A", spec=.97), hc, seg=16)
        if kind == "mama":
            C = toon("#A3182F", .55, pat=lambda m: (m.math("LESS_THAN", m.math("ABSOLUTE", m.math("SUBTRACT", m.sep(m.coord())[2], .33)), .032), "#FFC83A"), key="c"); P = [[(.468*math.sin(t)*math.cos(a), .465*math.sin(t)*math.sin(a)+.03, .06+.50*math.cos(t)) for a in np.linspace(0, 6.2832, 72, endpoint=False) for t in [v*np.interp(-math.sin(a), [-1, 0, 1], [1.95, 1.62, 1.12])+.001]] for v in np.linspace(0, 1, 24)]; grid("cap", P, C, hc)
            rp = []
            for a in np.linspace(0, 6.2832, 73): t = np.interp(-math.sin(a), [-1, 0, 1], [1.95, 1.62, 1.12]); q = np.array([.468*math.sin(t)*math.cos(a), .465*math.sin(t)*math.sin(a)+.03, .06+.50*math.cos(t)]); n = np.array([math.cos(a), math.sin(a), 0]); rp.append([q+.048*(math.cos(z)*n+math.sin(z)*np.array([0, 0, 1])) for z in np.linspace(0, 6.2832, 14, endpoint=False)])
            grid("rim", rp, toon("#C2243E"), hc); 
            for i in range(40): d = rng.normal(size=3); d /= np.linalg.norm(d); d[2] = abs(d[2])*.9-.25; tube("pm", [(0, .03, .62), tuple(np.array([0, .03, .62])+d*.09), tuple(np.array([0, .03, .62])+d*.155)], [.03, .035, .003], toon("#FFC83A"), hc, seg=8, n=8)
            for x, w, l, dx in ((-.30, .075, .10, -.05), (-.17, .085, .12, -.07), (-.03, .085, .09, -.05), (.11, .085, .13, .06), (.24, .08, .10, .08), (.33, .06, .04, .07)): sp([(x*.9, -.33+.25*abs(x), .285), (x*1.0, -.425+.30*abs(x), .24), (x+dx, -.45+.32*abs(x+dx), l)], [.05, w, .004], .45)
            for q in (-1, 1): sp([(q*.40, -.07, .22), (q*.445, -.11, .02), (q*.43, -.17, -.17)], [.06, .06, .003], .5); [sp([(q*.34, .16, .12), (q*(.44+.03*i), .16, -.02-.10*i), (q*(.55-.03*i), .12, -.05-.16*i)], [.08, .07, .003], .6) for i in range(3)]
        if kind == "dadu":
            for q in (-1, 1): [sp([(q*.06, -.385, .17), (q*(.18+.03*i), -.40, .215+.03*i), (q*(.36+.04*i), -.30, .17+.07*i)], [.03, .042, .003], .6) for i in range(3)]
            for q in (-1, 1):
                for j, (y, z, dx, dz) in enumerate(((-.05, .22, .20, .20), (.02, .12, .26, .10), (.06, .0, .27, -.02), (.05, -.12, .22, -.14), (.16, .2, .22, .24), (.2, .05, .25, .02))): sp([(q*.36, y, z), (q*(.42+dx*.4), y+.03, z+dz*.5), (q*(.42+dx), y+.05, z+dz)], [.09, .085, .003], .65)
    def pose(s, t, talk=0., mood="happy", look=(0, 0), L=None, R=None, head=(0, 0, 0), lean=0, hop=0, rotL=None, rotR=None, blink=True):
        ph = dict(tumpa=.6, mama=0, dadu=1.5)[s.kind]; sq = 1+.008*math.sin(t*4+ph)+.012*talk; s.bod.scale = (2-sq, 2-sq, sq); s.bod.rotation_euler = (0, lean, 0); s.root.location = (s.x, s.y, hop); s.root.rotation_euler = (0, 0, s.turn)
        s.head.location = (math.sin(lean)*2.1, 0, 2.14+(sq-1)*2); s.head.rotation_euler = (head[0]+.03*math.sin(t*3.6+ph)-.04*talk, head[1]+lean*.5+.045*math.sin(t*2.3+ph), head[2]+look[0]*.18+.04*math.sin(t*1.7+ph))
        bk = max(0, 1-abs(((t+ph) % 2.9)-2.2)/.09) if blink and mood not in ("shock", "happyclosed") else 0; op = {"sly": .62, "sad": .8, "angry": .85, "shock": 1.12, "cry": .9}.get(mood, 1)*(1-bk)
        s.n = getattr(s, "n", 0)+1; fn = f"{TMP}/{s.id}_{s.n%4}.png"; face_svg(fn, s.k, mood, op, talk, look, t); s.im.image.filepath = fn; s.im.image.reload()
        if s.rib: s.rib.data.vertices.foreach_set("co", s.ribP(t).reshape(-1).astype(np.float32)); s.rib.data.update()
        for (q, ob, cu, h, gp), T_, rot in zip(s.arm, (L, R), (rotL, rotR)):
            sh = .235 if s.k["girl"] else .265; T_ = np.array(T_ if T_ is not None else (q*.40, -.08, 1.12), float)+np.array([.006*math.sin(t*3+q), 0, .012*math.sin(t*4+ph)]); S0 = np.array([q*sh, 0, 1.90]); d = T_-S0; ln = np.linalg.norm(d)
            if ln > .98: T_ = S0+d*.98/ln; ln = .98
            mid = (S0+T_)/2; be = math.sqrt(max(0, .50**2-(ln/2)**2)); ax = d/ln; w = np.array([q*.8, .25, -.75]); w = w-ax*ax.dot(w); w /= np.linalg.norm(w)+1e-6; el = mid+w*be
            P, Q, Tn = PP.tubeP([(q*sh*.62, 0, 1.90), S0+(el-S0)*.2, S0+(el-S0)*.82, el*.7+T_*.3, T_-(T_-el)/np.linalg.norm(T_-el)*.04], s.ar); ob.data.vertices.foreach_set("co", P.reshape(-1).astype(np.float32)); ob.data.update(); f = Vector(Tn[-1]); cu.location = Vector(Q[-1]); cu.rotation_euler = f.to_track_quat("Z", "Y").to_euler(); h.location = Vector(Q[-1])+f*(.085 if gp else .035)
            if rot is not None: h.rotation_euler = rot
            elif gp: h.rotation_euler = (0, 0, 0)
            else:
                z = Vector((-q*.35, 0, 1)) if abs(f.z) < .8 else Vector((-q, -.35, 0)); z = (z-f*z.dot(f)).normalized(); h.rotation_euler = Matrix((f, z.cross(f), z)).transposed().to_euler()
    def hold(s, side, ob): ob.parent = s.arm[0 if side == "L" else 1][3]; return ob
