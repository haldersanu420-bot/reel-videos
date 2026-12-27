"""The Raybari family in 3D. P = Person("dadu", x=.6, y=0, turn=-10); then every frame P.pose(t, talk=0..1, mood="happy", look=(x,z), L=(x,y,z), R=(x,y,z)).
Hand targets are in body space for a 1.0-size person: feet z=0, shoulders z=1.42, face z=2.1, front = -y, the viewer's left = -x. L = viewer's left hand."""
from lib3d import *
import lib3d as L_
_m = {}
def memo(k, f):
    if k not in _m: _m[k] = f()
    return _m[k]
def skin(col, col2):
    def f():
        S = NT("skin"); c = S.coord(); pc = S.mix(S.math("MULTIPLY", S.noise(6), .5), lin(col), lin(col2))
        def near(p, r):
            n = S.n.new("ShaderNodeVectorMath"); n.operation = "DISTANCE"; S.put(n.inputs[0], c); n.inputs[1].default_value = p
            return S.math("POWER", S.math("SUBTRACT", 1, S.math("DIVIDE", n.outputs["Value"], r), clamp=True), 1.3)
        bl = S.math("ADD", near((.27, -.34, -.09), .2), near((-.27, -.34, -.09), .2)); pc = S.mix(S.math("MULTIPLY", bl, .7), pc, lin("#DE5B45"))
        return S.set(Base_Color=pc, Roughness=.46, Subsurface_Weight=.18, Subsurface_Radius=(.1, .04, .02), Subsurface_Scale=.4, Coat_Weight=.08, Normal=S.bump(S.noise(70, 4), .1, .01))
    return memo("skin"+col, f)
def cloth(col, col2=None, stripes=0, border=None, wr=.5):
    """cotton: fine weave + soft wrinkles; stripes = vertical stripes (UV u); border=(v0, colour) below v0"""
    def f():
        C = NT("cloth"); uv = C.sep(C.coord("UV")); c = lin(col)
        if col2 and stripes: c = C.mix(C.math("LESS_THAN", C.math("FRACT", C.math("MULTIPLY", uv[0], stripes)), .14), c, lin(col2))
        if border: 
            c = C.mix(C.math("LESS_THAN", uv[1], border[0]), c, lin(border[1])); c = C.mix(C.math("LESS_THAN", C.math("ABSOLUTE", C.math("SUBTRACT", uv[1], border[0]*1.35)), border[0]*.12), c, lin(border[1]))
        wv = C.math("MULTIPLY", C.math("SINE", C.math("MULTIPLY", uv[0], 700)), C.math("SINE", C.math("MULTIPLY", uv[1], 330)))
        c = C.mix(C.math("MULTIPLY", C.noise(4), .22), c, C.mix(1., c, (.62, .62, .66, 1), "MULTIPLY"))
        return C.set(Base_Color=c, Roughness=.88, Sheen_Weight=.1, Normal=C.bump(wv, .22, .006, C.bump(C.noise(3.4, 2, dist=.8), wr, .07)))
    return memo(f"cl{col}{col2}{stripes}{border}{wr}", f)
def hairmat(col, hi):
    def f():
        H = NT("hair"); uv = H.coord("UV"); mp = H.n.new("ShaderNodeMapping"); H.t.links.new(uv, mp.inputs[0]); mp.inputs["Scale"].default_value = (70, 1.6, 1); n = H.noise(1.0, 4, mp.outputs[0], .6)
        return H.set(Base_Color=H.mix(H.ramp(n, [(.35, (0, 0, 0, 1)), (.7, (1, 1, 1, 1))]), lin(col), lin(hi)), Roughness=.5, Normal=H.bump(n, .85, .035))
    return memo("hair"+col, f)
def eyemat():
    def f():
        E = NT("eye"); o = E.sep(E.coord()); r = E.math("SQRT", E.math("ADD", E.math("POWER", o[0], 2), E.math("POWER", o[2], 2))); r = E.math("ADD", r, E.math("GREATER_THAN", o[1], 0))
        return E.set(Base_Color=E.ramp(E.math("MULTIPLY", r, 8), [(0, (.004, .003, .002, 1)), (.21, (.004, .003, .002, 1)), (.24, lin("#4A2511")), (.40, lin("#7A4420")), (.455, lin("#24120A")), (.49, lin("#F8F4EE"))]), Roughness=.08, Coat_Weight=1., Coat_Roughness=.02)
    return memo("eye", f)
def steel(name="steel", col="#DDE0E3", rough=.24):
    def f():
        m = NT(name); co = m.coord(); mp = m.n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (2, 2, 90); m.t.links.new(co, mp.inputs[0]); br = m.noise(3, 3, mp.outputs[0])
        return m.set(Base_Color=lin(col), Metallic=1., Roughness=m.math("ADD", rough-.06, m.math("MULTIPLY", br, .14)), Normal=m.bump(br, .06, .006, m.bump(m.noise(5.5, 1), .28, .05)))
    return memo(name+col, f)
def wood(a="#6B3B19", b="#A9682F", sc=9):
    def f():
        m = NT("wood"); w = m.n.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = sc; w.inputs["Distortion"].default_value = 5; w.inputs["Detail"].default_value = 3; m.t.links.new(m.coord(), w.inputs[0])
        return m.set(Base_Color=m.mix(w.outputs[1], lin(a), lin(b)), Roughness=.6, Normal=m.bump(w.outputs[1], .3, .01))
    return memo("wood"+a+b, f)
def M(name, col, *a, **k): return memo("p"+name+col, lambda: plain(name, col, *a, **k))
def ring(name, c, rx, ry, r, mat, parent, tilt=0, seg=20, n=72, wob=0):
    P = []
    for i in range(n+1):
        a = 2*math.pi*i/n; e = np.array([math.cos(a), math.sin(a), 0]); q = np.array([rx*e[0], ry*e[1], tilt*e[1]+wob*math.sin(3*a)])
        P.append([q+r*(math.cos(b)*e+math.sin(b)*np.array([0, 0, 1])) for b in np.linspace(0, 2*math.pi, seg, endpoint=False)])
    return grid(name, P, mat, parent, loc=c)
def hairtube(name, path, rad, parent, mat, n=700, ln=.35, loc=(0, 0, 0)):
    tube(name, path, [r*.8 for r in rad], mat, parent, seg=16, loc=loc); q = spline(path, 200); V = []; F = []
    for i in range(n):
        t0 = random.uniform(-.05, .9); a = random.uniform(0, 6.283); k = random.uniform(.75, 1.12); b = 4*i; pts = []
        for t in (max(0, t0), min(1, t0+ln*random.uniform(.6, 1))):
            j = int(t*199); r = np.interp(t, np.linspace(0, 1, len(rad)), rad)*k; pts.append(q[j]+np.array([0, -abs(math.cos(a))*r, math.sin(a)*r]))
        d = np.array([0, .3, 1])*.0045; pts[1] = pts[1]+rng.normal(size=3)*.006; V += [pts[0]-d, pts[0]+d, pts[1]+d*.3, pts[1]-d*.3]; F.append((b, b+1, b+2, b+3))
    return obj(name+"h", V, F, mat, parent, smooth=False, loc=loc)
def tubeP(path, rad, seg=24, n=36):
    q = spline(path, n); r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(rad)), rad); T = np.gradient(q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    u = np.cross(T[0], [0, 1., .01]); u /= np.linalg.norm(u); a = np.linspace(0, 2*math.pi, seg, endpoint=False); rows = []
    for i in range(n):
        u = u-T[i]*u.dot(T[i]); u /= np.linalg.norm(u); w = np.cross(T[i], u); rows.append(q[i]+r[i]*(np.outer(np.cos(a), u)+np.outer(np.sin(a), w)))
    return np.array(rows), q, T
def hand(parent, grip, s, SK):
    h = empty("hand", (0, 0, 0), parent)
    if grip:   # a fist round a vertical stick at the hand's origin (local z = stick)
        ball("palm", (.055*s, .045, 0), .095, SK, h, s=(.8, .85, 1))
        for k in range(4):
            z = .075-k*.05; tube("fin", [(.09*s, 0, z), (.05*s, -.085, z), (-.03*s, -.09, z-.004), (-.07*s, -.04, z-.006)], [.03, .031, .03, .026], SK, h, seg=16, n=18)
        tube("thumb", [(.06*s, -.05, .1), (.0, -.09, .12), (-.045*s, -.08, .125)], [.033, .033, .027], SK, h, seg=16, n=14)
    else:      # open hand, fingers along local +x, thumb +z
        ball("palm", (.05, 0, 0), .1, SK, h, s=(1, .5, .85))
        for k, a in enumerate((.42, .16, -.08, -.32)):
            d = np.array([math.cos(a), 0, math.sin(a)]); o = np.array([.05, 0, 0]); tube("fin", [o+d*.06, o+d*.14+np.array([0, -.012, 0]), o+d*(.215-.012*abs(k-1))+np.array([0, -.004, 0])], [.032, .031, .024], SK, h, seg=16, n=14)
        tube("thumb", [(.03, -.02, .05), (.07, -.05, .12), (.10, -.05, .17)], [.034, .033, .026], SK, h, seg=16, n=14)
    return h
SK1 = ("#C98755", "#B87043"); SK2 = ("#D99A6C", "#C98257"); SK3 = ("#E0A277", "#CF8A60")
KINDS = {
 "mama":  dict(sk=SK1, hair="cap", mus="#17120F", brow="#17120F", top="sweater", col="#1769D2", sc=1.0),
 "dadu":  dict(sk=SK2, hair="bald", mus="#F3F0EA", brow="#E9E5DD", glasses=1, top="shirt", col="#F6F0DF", low="dhoti", shawl="#8C4A22", sc=.97),
 "tumpa": dict(sk=SK3, hair="long", brow="#1A1310", top="kurti", col="#7B3FC4", trim="#F2C04A", low="#EFE3FA", girl=1, sc=.93),
 "ma":    dict(sk=SK3, hair="bun", brow="#1A1310", top="saree", col="#C9202F", trim="#E9B33A", girl=1, bindi=1, sc=.97),
 "baba":  dict(sk=SK1, hair="short", mus="#17120F", brow="#17120F", top="shirt", col="#EE8A17", low="#3B3F63", sc=1.02),
 "bablu": dict(sk=SK3, hair="short", brow="#1A1310", top="tee", col="#1E9E6A", low="#2F4F86", sc=.76, shoe="#F1F1F1", kid=1)}
class Person:
    def __init__(s, kind, x=0, y=0, turn=0, gripL=False, gripR=False, scale=None, wear=()):
        k = s.k = KINDS[kind]; s.kind = kind; SK = skin(*k["sk"]); s.root = empty(kind, (x, y, 0)); s.turn = math.radians(turn); s.root.rotation_euler = (0, 0, s.turn); s.sc = k["sc"] if scale is None else scale; s.root.scale = (s.sc,)*3
        s.bod = empty("bod", (0, 0, 0), s.root); s.x, s.y = x, y; b = s.bod; R = s.root; WHITE = M("teeth", "#F7F1E4", .25, coat=.5)
        prof = [(.02, .66), (.36, .66), (.43, .74), (.45, .95), (.42, 1.2), (.37, 1.42), (.26, 1.57), (.14, 1.62)]; s.rad = lambda z: float(np.interp(z, [p[1] for p in prof[1:]], [p[0] for p in prof[1:]]))
        top = k["top"]; low = k.get("low", "#4A4D57"); SH = M("shoe", k.get("shoe", "#5B2F16"), .32, bump=.15, bscale=60, coat=.3)
        # legs / skirt / dhoti
        if low == "dhoti" or top == "saree":
            dh = low == "dhoti"; mt = cloth("#F8F3E4", border=(.05, "#B3202A"), wr=.7) if dh else cloth(k["col"], border=(.085, k["trim"]), wr=.7); P = []
            for i, z in enumerate(np.linspace(.13 if dh else .035, .8, 26)):
                f = 1-i/25; row = []
                for a in np.linspace(0, 2*math.pi, 120, endpoint=False):
                    fr = max(0, -math.sin(a)); pl = (.022+.03*fr)*f**.5*math.sin(a*(17 if dh else 22)+.6*math.sin(z*5)); r = (.36+(.05 if dh else .11)*f)+pl; row.append((r*math.cos(a), r*.86*math.sin(a), z+.02*f*math.sin(a*3)))
                P.append(row)
            grid("skirt", P, mt, R)
            for q in (-1, 1): ball("foot", (q*.17, -.17, .055), .13, SK, R, s=(.8, 1.35, .5)); ball("sandal", (q*.17, -.17, .022), .145, SH, R, s=(.84, 1.35, .2)); tube("strap", [(q*.17-.1, -.2, .05), (q*.17, -.22, .125), (q*.17+.1, -.2, .05)], [.022, .022], SH, R, seg=10, n=16)
        else:
            if top == "sweater":
                PT = NT("pant"); w = PT.n.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = 26; w.bands_direction = "DIAGONAL"; PT.t.links.new(PT.coord(), w.inputs[0]); mt = PT.set(Base_Color=PT.mix(w.outputs[1], lin("#3E4149"), lin("#565A64")), Roughness=.9, Normal=PT.bump(w.outputs[1], .35, .008), Sheen_Weight=.1)
            else: mt = cloth(low, wr=.6)
            for q in (-1, 1): tube("leg", [(q*.17, 0, .1), (q*.175, .01, .4), (q*.15, 0, .85)], [.135, .15, .19], mt, R); ball("shoe", (q*.19, -.09, .09), .16, SH, R, s=(.82, 1.45, .62)); ball("sole", (q*.19, -.09, .035), .165, M("sole", "#22170F", .8), R, s=(.84, 1.45, .25))
        # top
        if top == "sweater":
            mt = memo("kn"+k["col"], lambda: knit("kn", k["col"], 42, 17, band=(.98, 1.1, "#F1E4C6"))); s.armM = memo("kn2"+k["col"], lambda: knit("kn2", k["col"], 14, 13)); cuff = memo("cuff"+k["col"], lambda: knit("cuff", "#0F4FA8", 6, 40)); lathe("body", prof, mt, b, sy=.82); ring("hem", (0, 0, .72), .405, .33, .062, cuff, b)
            O = memo("org", lambda: knit("org", "#EE8A17", 9, 44)); O2 = memo("org2", lambda: knit("org2", "#EE8A17", 10, 13)); ring("muf1", (0, -.01, 1.55), .27, .25, .1, O, b, tilt=.05, wob=.012); ring("muf2", (0, -.02, 1.66), .25, .24, .095, O, b, tilt=.03, wob=-.012)
            s.muf = empty("muf", (.13, -.3, 1.56), b); tube("tail", [(0, 0, .02), (.03, -.075, -.12), (.055, -.105, -.35), (.075, -.11, -.62)], [.105, .115, .12, .125], O2, s.muf, flat=.26)
            for i in range(11): tube("fr", [(-.03+i*.021, -.11, -.62), (-.03+i*.021+random.uniform(-.01, .01), -.115, -.74)], [.011, .008], M("pom", "#F2B62F", .95), s.muf, seg=8, n=6)
        else:
            mt = cloth(k["col"], border=(.2, k["trim"]) if top == "kurti" else None); s.armM = cloth(k["col"]); cuff = cloth(k.get("trim", k["col"]))
            pr = [(.02, .42), (.47, .42), (.47, .5), (.44, .75), (.41, .95), (.40, 1.2), (.355, 1.42), (.25, 1.57), (.13, 1.63)] if top == "kurti" else prof
            if top == "kurti": s.rad = lambda z: float(np.interp(z, [p[1] for p in pr[1:]], [p[0] for p in pr[1:]]))
            if top == "saree": mt = cloth("#D9932B", wr=.3); s.armM = mt; cuff = cloth("#C9202F")
            lathe("body", pr, mt, b, sy=.82); front = lambda x, z, o=.012: (x, -.82*math.sqrt(max(0, s.rad(z)**2-x*x))-o, z)
            tube("neck", [(0, 0, 1.5), (0, 0, 1.75)], [.14, .13], SK, b)
            if top == "shirt":
                tube("placket", [front(0, z, -.012) for z in np.linspace(.68, 1.55, 14)], [.035]*2, cloth(k["col"]), b, flat=.5)
                for z in np.linspace(.8, 1.45, 5): ball("btn", front(0, z, .013), .02, M("btn", "#FFFFFF" if k["col"] != "#F6F0DF" else "#8A6A45", .25, coat=.6), b, s=(1, .4, 1), seg=16)
                for q in (-1, 1): tube("col", [(q*.02, -.235, 1.56), (q*.13, -.2, 1.63), (q*.19, -.04, 1.67), (q*.1, .13, 1.69), (0, .16, 1.69)], [.03, .055, .05, .045, .045], cloth(k["col"]), b, flat=.45)
                cube("pocket", front(.17, 1.18, .004), (.17, .02, .18), cloth(k["col"]), b, bev=.008, rot=(-.08, 0, .38))
            if top == "kurti":
                ring("nk", (0, -.01, 1.6), .165, .15, .022, cuff, b, tilt=.03)
                for i in range(7): ball("em", front(0, 1.52-i*.06, .004), .018, M("gold", "#F2C04A", .3, 1), b, seg=14)
            if top == "tee": ring("nk", (0, -.01, 1.6), .165, .15, .025, cloth("#0F6E47"), b, tilt=.02); [ball("star", front(0, 1.17, .012), .13, M("ye", "#FFD23F", .6), b, s=(1, .15, 1))]
            if top == "saree":
                P = []   # pallu: a wide pleated band from the viewer's-right hip across to the viewer's-left shoulder, then down the back
                for v in np.linspace(0, 1, 34):
                    row = []
                    for u in np.linspace(0, 1, 40):
                        a = math.radians(-20-150*v+(u-.5)*(80-34*v)); z = .72+.93*v**.9+(u-.5)*.34*(1-v*.65)*(1 if v < 1 else 0); z = min(z, 1.66); r = s.rad(min(z, 1.57))+.03+.012*math.sin(u*28)
                        row.append((r*math.cos(a), r*.84*math.sin(a), z))
                    P.append(row)
                Pm = NT("pallu"); uv = Pm.sep(Pm.coord("UV")); ed = Pm.math("GREATER_THAN", Pm.math("ABSOLUTE", Pm.math("SUBTRACT", uv[0], .5)), .41); dots = Pm.math("GREATER_THAN", Pm.math("MULTIPLY", Pm.math("SINE", Pm.math("MULTIPLY", uv[0], 60)), Pm.math("SINE", Pm.math("MULTIPLY", uv[1], 70))), .8)
                pm = Pm.set(Base_Color=Pm.mix(Pm.math("MAXIMUM", ed, dots), lin(k["col"]), lin(k["trim"])), Roughness=.6, Sheen_Weight=.15, Normal=Pm.bump(Pm.noise(3.4, 2), .4, .05)); m = grid("pallu", P, pm, b, wrap=False).modifiers.new("t", "SOLIDIFY"); m.thickness = .02
                ring("waist", (0, 0, .76), .40, .335, .05, cloth(k["col"]), b)
            if k.get("shawl"):
                sm = cloth(k["shawl"], "#E3C48F", 14, wr=.8); P = []
                for v in np.linspace(0, 1, 26):
                    row = []
                    for a in np.radians(np.linspace(-62, 242, 80)):
                        z = 1.66-.62*v-.05*math.sin(a*2)*v; r = np.interp(z, [.9, 1.2, 1.42, 1.57, 1.68], [.56, .53, .47, .34, .22])+.014*math.sin(a*19)*v; row.append((r*math.cos(a)*1.06, r*.9*math.sin(a)+.01, z))
                    P.append(row)
                m = grid("shawl", P[::-1], sm, b, wrap=False).modifiers.new("t", "SOLIDIFY"); m.thickness = .035
        # head
        s.head = empty("head", (0, -.02, 1.6 if top == "sweater" else 1.66), R); s.hz = s.head.location.z; hc = s.hc = empty("hc", (0, 0, .5), s.head); f_ = (.93, .9, .98) if not k.get("girl") else (.9, .88, .96); ball("face", (0, 0, 0), .5, SK, hc, s=f_, seg=64)
        if k["hair"] == "cap" or "cap" in wear: s._cap(hc)
        else: s._hair(hc, k["hair"], f_, SK)
        s.eyes, s.lids, s.brows = [], [], []; er = .122 if not (k.get("girl") or k.get("kid")) else .134
        for q in (-1, 1):
            c = (q*.165, -.338, .085); s.eyes.append(ball("eye", c, er, eyemat(), hc, seg=48))
            lid = lambda b0, b1, r: [[(r*math.cos(a), -r*math.sin(a)*math.cos(z), r*math.sin(a)*math.sin(z)) for z in np.linspace(b0, b1, 16)] for a in np.linspace(.02, math.pi-.02, 28)]
            u = grid("lidU", lid(.68, 2.6, er*1.07), SK, hc, wrap=False, loc=c); lo = grid("lidL", lid(-2.6, -.8, er*1.06), SK, hc, wrap=False, loc=c); s.lids.append(u)
            for o in (u, lo): m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = .01
            if k.get("girl"): tube("lash", [(er*1.09*math.cos(a), -er*1.09*math.sin(a)*math.cos(.68), er*1.09*math.sin(a)*math.sin(.68)) for a in np.linspace(.15, math.pi-.15, 12)], [.004, .011, .012, .004] if q > 0 else [.004, .012, .011, .004], M("lash", "#0E0A08", .5), u, seg=8, n=30); tube("wingl", [(q*er*1.0, -er*.45, er*.32), (q*er*1.28, -er*.3, er*.62)], [.011, .002], M("lash", "#0E0A08", .5), u, seg=8, n=8)
            b_ = empty("br", (q*.165, -.44, .262), hc); s.brows.append(b_); g = k.get("girl") or k.get("kid"); bp = [(-q*.10, .0, .005), (-q*.03, -.012, .028), (q*.06, .004, .026), (q*.125, .05, -.028)]
            if g: tube("brow", bp, [.007, .013, .011, .003], M("bh", k["brow"], .45), b_, seg=12, n=24, loc=(0, -.012, 0))
            else: hairtube("brow", bp, [.02, .028, .024, .007], b_, M("bh", k["brow"], .45), n=350)
            if k.get("mus"):
                w = kind == "dadu"; pts = [(q*.005, -.5, -.125), (q*.1, -.505, -.15), (q*.2, -.46, -.19), (q*.26, -.415, -.205)] if w else [(q*.005, -.5, -.125), (q*.1, -.505, -.15), (q*.2, -.46, -.165), (q*.285, -.40, -.115), (q*.315, -.385, -.045)] if kind == "mama" else [(q*.005, -.495, -.135), (q*.09, -.495, -.15), (q*.17, -.465, -.17), (q*.215, -.44, -.185)]
                hairtube("mus", pts, [.04, .062, .055, .014] if w else [.036, .052, .046, .026, .006] if kind == "mama" else [.03, .04, .032, .008], hc, M("mh", k["mus"], .45), n=900)
            ball("wing", (q*.058, -.475, -.055), .036 if g else .045, SK, hc)
        g = k.get("girl") or k.get("kid"); ball("nose", (0, -.492, -.035), .058 if g else .083, SK, hc, s=(1, .95, .92))
        if k.get("bindi"): ball("bindi", (0, -.452, .215), .03, M("bindi", "#D3121F", .35), hc, s=(1, .3, 1), seg=20)
        if k.get("girl"):
            for q in (-1, 1): ball("ear2", (q*.475, -.05, -.17), .035, M("gold", "#F2C04A", .3, 1), hc, seg=20)
        if k.get("glasses"):
            G = M("frame", "#3A2A1C", .3, coat=.6)
            for q in (-1, 1):
                r = ring("gl", (0, 0, 0), .165, .165, .014, G, hc, seg=12); r.rotation_euler = (math.pi/2, 0, 0); r.location = (q*.172, -.5, .075); tube("arm", [(q*.337, -.5, .1), (q*.45, -.25, .1), (q*.475, .02, .07)], [.011, .011], G, hc, seg=8)
            tube("br_", [(-.03, -.505, .1), (0, -.52, .115), (.03, -.505, .1)], [.013, .013], G, hc, seg=8, n=10)
        mz = -.262 if k.get("mus") else -.215; s.mz = mz; my = -.372 if k.get("mus") else -.392; s.mo = mo = empty("mo", (0, my, mz), hc); lipm = M("lip", "#A95543" if not k.get("girl") else "#C2404A", .4, sss=.15)
        ball("mouth", (0, 0, 0), .1, M("mouth", "#3A0B0E", .55), mo, s=(1.15, .42, .8)); ball("tong", (0, -.022, -.04), .06, M("tongue", "#D2525A", .3, sss=.2, coat=.4), mo, s=(1.1, .5, .55)); ball("teeth", (0, -.018, .055), .075, WHITE, mo, s=(1.05, .42, .3))
        P = []
        for i in range(65):
            a = 2*math.pi*i/64; e = np.array([math.cos(a)*.118, 0, math.sin(a)*.083]); P.append([e+.016*(math.cos(z)*np.array([math.cos(a), 0, math.sin(a)])+math.sin(z)*np.array([0, -1, 0])) for z in np.linspace(0, 6.283, 12, endpoint=False)])
        grid("lip", P, lipm, mo); s.sm = {}
        for nme, c in (("up", 1), ("down", -1)): 
            o = tube("sm"+nme, [(x_, -.02+1.1*x_*x_, c*4.2*(x_*x_-.006)) for x_ in np.linspace(-.12, .12, 9)], [.006, .017, .019, .017, .006], M("lipline", "#6E2B22", .5), hc, seg=12, n=24, loc=(0, my-.045, mz+.0)); s.sm[nme] = o
        # arms (re-shaped every frame)
        s.arm = []
        for q, gp in ((-1, gripL), (1, gripR)):
            P, _, _ = tubeP([(q*.26, 0, 1.4), (q*.45, 0, 1.2), (q*.48, -.05, .95), (q*.45, -.1, .75)], [.15, .145, .13, .1]); o = grid("arm", P, s.armM, b); c = ring("cuf", (0, 0, 0), .083, .083, .034, cuff, b); h = hand(b, gp, 1 if q < 0 else -1, SK); s.arm.append((q, o, c, h, gp))
        s.pose(0)
    def _cap(s, hc):
        CAP = memo("capm", lambda: knit("cap", "#97192B", 52, 21, band=(.42, .485, "#F3B72E"))); RIM = memo("rimm", lambda: knit("rim", "#A81F33", 5, 60)); th0 = .86; op = lambda p: th0*(1+.05*np.sin(p)); R = .565
        pt = lambda p, t: np.array([R*math.sin(t)*math.cos(p), -R*math.cos(t)*.97, R*math.sin(t)*math.sin(p)*1.04]); grid("cap", [[pt(p, op(p)+(math.pi-.002-op(p))*k) for p in np.linspace(0, 2*math.pi, 96, endpoint=False)] for k in np.linspace(0, 1, 40)], CAP, hc); rp = []
        for p in np.linspace(0, 2*math.pi, 97):
            q = pt(p, op(p)); n1 = q/np.linalg.norm(q); n2 = np.array([math.cos(p), .75, math.sin(p)]); n2 = n2-n1*n1.dot(n2); n2 /= np.linalg.norm(n2); rp.append([q+.052*(math.cos(b)*n1+math.sin(b)*n2) for b in np.linspace(0, 2*math.pi, 20, endpoint=False)])
        grid("rim", rp, RIM, hc); fuzz("pom", (0, 0, .66), .14, M("pom", "#F2B62F", .95), hc, n=5000)
    def _hair(s, hc, kind, f, SK):
        for q in (-1, 1): ball("ear", (q*.47, .02, .0), .105, SK, hc, s=(.55, .8, 1.1)); ball("earin", (q*.505, -.01, .0), .06, skin("#B9694A", "#A85A3E"), hc, s=(.5, .7, 1.1))
        if kind == "bald":
            H = hairmat("#CFCBC4", "#FFFFFF")
            for q in (-1, 1):
                for (y, z, r) in ((-.12, .2, .1), (-.02, .26, .12), (.12, .24, .14), (.24, .1, .15), (.3, -.06, .14)): ball("tuft", (q*math.sqrt(max(.02, .235-y*y-z*z*.9)), y, z), r, H, hc, s=(.55, 1, 1.05)); fuzz("tf", (q*math.sqrt(max(.02, .235-y*y-z*z*.9)), y, z), r*1.05, H, hc, n=420, ln=.4, w=.007)
            ball("bk", (0, .2, .0), .4, H, hc, s=(1.05, .85, .8)); return
        H = hairmat("#120D0B", "#4A352A"); part = kind in ("long", "bun"); P = []
        for i, v in enumerate(np.linspace(0, 1, 44)):
            row = []
            for a in np.linspace(0, 2*math.pi, 128, endpoint=False):
                fr = -math.sin(a); side = abs(math.cos(a))
                lim = np.interp(fr, [-1, -.2, .25, .6, .85, 1], [2.15, 2.0, 1.55, 1.12, .9, .84]) if not part else np.interp(fr, [-1, -.2, .3, .65, .9, 1], [2.2, 2.05, 1.62, 1.18, .82, .62])
                if kind == "short": lim += .07*math.sin(a*9)*max(0, fr)
                t = .001+v*lim; r = .5*(1.13 if not part else 1.10)+(.02*math.sin(a*11+3*v) if kind == "short" else .006*math.sin(a*23)); r = r if v < .93 else .5*.98+(r-.49)*math.sqrt(max(0, 1-((v-.93)/.07)**2))
                p = np.array([r*f[0]*math.sin(t)*math.cos(a), r*f[1]*math.sin(t)*math.sin(a)+.02, r*f[2]*math.cos(t)+(.035*max(0, math.cos(t)) if kind == "short" else 0)])
                if part and p[1] < .1 and p[2] > 0: p *= 1-.05*math.exp(-(p[0]/.022)**2)
                row.append(p)
            P.append(row)
        grid("hair", P, H, hc)
        if kind == "short":   # soft side-swept front
            for i in range(6): a = -.30+i*.115; tube("lock", [(a-.12, -.16, .53), (a, -.37, .475-.12*abs(a)), (a+.13, -.44, .37-.25*abs(a+.05))], [.05, .085, .03], H, hc, seg=18, n=22, flat=.55)
        if kind == "long":
            for q in (-1, 1):
                for j in range(4): tube("lock", [(q*(.40+.02*j), -.12+.12*j, .2), (q*(.50+.015*j), -.13+.12*j, -.1), (q*(.47-.01*j), -.2+.12*j, -.45), (q*(.40-.02*j), -.24+.13*j, -.82-.03*(j % 2))], [.07, .095, .1, .02], H, hc, seg=18, n=40, flat=.75)
            tube("back", [(0, .3, .2), (0, .42, -.2), (0, .38, -.6), (0, .34, -.86)], [.3, .38, .34, .2], H, hc, flat=.4)
        if kind == "bun":
            ball("bun", (0, .16, .56), .19, H, hc, s=(1.1, 1, .85)); ring("bunr", (0, .12, .46), .13, .12, .035, M("flower", "#FFF7E8", .7), hc)
            for i in range(15): a = i*.419; ball("fl", (.17*math.cos(a), .13+.15*math.sin(a), .455), .036, M("flower", "#FFF7E8", .7), hc, seg=12)
    MOOD = dict(happy=(0, -.08, "up", .012), smile=(0, -.08, "up", 0), neutral=(.06, 0, "up", 0), sad=(.25, -.38, "down", 0), worry=(.0, -.34, "down", .02), angry=(.3, .42, "down", -.045), shock=(-.32, 0, None, .075), sly=(.5, .16, "up", 0), sleepy=(.85, 0, "down", 0), cry=(.45, -.5, "down", .01), proud=(.3, .05, "up", .02))
    def pose(s, t, talk=0., mood="happy", look=(0, 0), L=None, R=None, head=(0, 0, 0), lean=0, hop=0, rotL=None, rotR=None, x=None, y=None, turn=None, alive=1.):
        """head = extra (nod, tilt, turn) radians; look = eyes (-1..1, -1..1); L/R = hand targets; rotL/rotR = euler of the hand (needed for grip hands holding sticks)."""
        ph = {"mama": 0, "dadu": 1.7, "tumpa": 3.1, "ma": 4.4, "baba": 5.2, "bablu": 2.4}[s.kind]; li, br, sm, up = s.MOOD[mood]; a = alive
        sq = 1+a*(.011*math.sin(t*4.2+ph)+.028*talk); s.bod.scale = (2-sq, 2-sq, sq); s.bod.rotation_euler = (0, lean, 0); s.root.location = (s.x if x is None else x, s.y if y is None else y, hop); s.root.rotation_euler = (0, 0, s.turn if turn is None else math.radians(turn))
        s.head.location = (math.sin(lean)*1.6, -.02, s.hz+(sq-1)*1.5); s.head.rotation_euler = (head[0]-.03+a*(.05*math.sin(t*3.9+ph)-.05*talk), head[1]+lean*.6+a*.055*math.sin(t*2.6+ph), head[2]+look[0]*.22+a*.05*math.sin(t*1.9+ph))
        bk = max(0, 1-abs(((t+ph) % 2.7)-2.3)/.08) if mood != "shock" else 0
        for u in s.lids: u.rotation_euler = (min(1.15, max(li, 0)+1.1*bk) + min(li, 0) - .08*talk, 0, 0)
        for q, b in zip((-1, 1), s.brows): b.location.z = .262+up+.03*talk; b.rotation_euler = (0, -q*br, 0)
        for e in s.eyes: e.rotation_euler = (.05-look[1]*.35, 0, .04+look[0]*.42)
        o = max(talk, .75 if mood == "shock" else 0); s.mo.scale = ((1.0-.14*o if mood != "shock" else .8), 1, .26+1.05*o); s.mo.location.z = s.mz-.03*o; op = o > .09
        for ob in s.mo.children: ob.hide_render = not op
        for n_, ob in s.sm.items(): ob.hide_render = op or n_ != sm
        for (q, ob, cu, h, gp), T_, rot in zip(s.arm, (L, R), (rotL, rotR)):
            T_ = np.array(T_ if T_ is not None else (q*.52, -.1, .72), float)+a*np.array([.006*math.sin(t*3+q), 0, .012*math.sin(t*4.2+ph)]); S0 = np.array([q*.31, 0, 1.42]); d = T_-S0; ln = np.linalg.norm(d)
            if ln > .92: T_ = S0+d*.92/ln; ln = .92
            mid = (S0+T_)/2; be = math.sqrt(max(0, .47**2-(ln/2)**2)); ax = d/np.linalg.norm(d); w = np.array([q*.8, .25, -.75]); w = w-ax*ax.dot(w); w /= np.linalg.norm(w)+1e-6; el = mid+w*be
            P, Q, Tn = tubeP([(q*.2, 0, 1.40), S0+np.array([q*.06, 0, -.02])+(el-S0)*.18, S0+(el-S0)*.75, el*.6+T_*.4, T_-(T_-el)/np.linalg.norm(T_-el)*.05], [.13, .15, .135, .12, .098]); ob.data.vertices.foreach_set("co", P.reshape(-1).astype(np.float32)); ob.data.update()
            f = Vector(Tn[-1]); cu.location = Vector(Q[-1]); cu.rotation_euler = f.to_track_quat("Z", "Y").to_euler(); wr = Vector(Q[-1])+f*.03; h.location = wr+(f*.09 if gp else f*.03)
            if rot is not None: h.rotation_euler = rot
            elif gp: h.rotation_euler = (0, 0, 0)
            else:
                z = Vector((-q*.35, 0, 1))if abs(f.z) < .8 else Vector((-q, -.35, 0)); z = (z-f*z.dot(f)).normalized(); y_ = z.cross(f); from mathutils import Matrix
                h.rotation_euler = Matrix((f, y_, z)).transposed().to_euler()
        if hasattr(s, "muf"): s.muf.rotation_euler = (.03*math.sin(t*5), .05*math.sin(t*4), 0)
    def hold(s, side, ob): ob.parent = s.arm[0 if side == "L" else 1][3]; return ob
    def bbox(s): return [(s.root.location.x+dx*s.sc, s.root.location.y+dy*s.sc, z*s.sc) for dx in (-.95, .95) for dy in (-.6, .4) for z in (-.02, 2.95)]
