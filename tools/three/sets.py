"""Places and things in 3D. Each set returns an update(t) function (fire, steam...) to call every frame.
picnic(stove, plates, mat, banner) - field()  - room(wall) - uthon()  |  props: trunk, gur_pot, plate, phone, calendar, stick, table"""
from lib3d import *
import people as PP
from PIL import Image, ImageDraw, ImageFont
import os; FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "fonts", "HindSiliguri-Bold.ttf")
SX, SY = .9, .62
def text_img(path, w, h, lines, bg="#FFF1C9", fg="#C4161C", border="#D8262B", size=200):
    """Bengali text drawn to a picture (Blender's own text cannot join Bengali letters). lines = [(text, y, size, colour)] or a string"""
    im = Image.new("RGB", (w, h), bg); d = ImageDraw.Draw(im)
    if border: d.rectangle([12, 12, w-13, h-13], outline=border, width=12)
    for tx, y, z, c in ([(lines, h/2+8, size, fg)] if isinstance(lines, str) else lines): d.text((w/2, y), tx, font=ImageFont.truetype(FONT, z, layout_engine=ImageFont.Layout.RAQM), fill=c, anchor="mm")
    im.save(path); return path
def picmat(path, rough=.8, glow=0):
    m = NT("pic"); t = m.n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(path); t.image.reload(); m.t.links.new(m.coord("UV"), t.inputs[0]); m.set(Base_Color=t.outputs[0], Roughness=rough)
    if glow: m.set(Emission_Color=t.outputs[0], Emission_Strength=glow)
    return m.m
def _soot(name, col="#C9CDD2", soot=False, rough=.24):
    m = NT(name); co = m.coord(); s_ = m.sep(co); n1 = m.noise(3.2, 3); col = lin(col)
    st = m.noise(1.0, 3, vec=None); 
    mp = m.n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (2, 2, 90); m.t.links.new(co, mp.inputs[0]); br = m.noise(3, 3, mp.outputs[0])
    if soot:
        f = m.math("SUBTRACT", 1, m.math("DIVIDE", m.math("SUBTRACT", s_[2], m.math("MULTIPLY", n1, .28)), .42), clamp=True); col = m.mix(f, col, lin("#15110E")); ro = m.math("ADD", rough, m.math("MULTIPLY", f, .5))
        me = m.math("SUBTRACT", 1, m.math("MULTIPLY", f, .8))
    else: ro, me = m.math("ADD", rough-.06, m.math("MULTIPLY", br, .14)), 1.0
    return m.set(Base_Color=col, Metallic=me, Roughness=ro, Normal=m.bump(br, .06, .006, m.bump(m.noise(5.5, 1), .28, .05)))
def brick(i):
    m = NT("brick%d" % i); a, b_ = [("#B4492B", "#8C3520"), ("#A33F25", "#7A2C1A"), ("#C25A36", "#96402A")][i]
    return m.set(Base_Color=m.mix(m.ramp(m.noise(9, 5), [(.35, (0, 0, 0, 1)), (.65, (1, 1, 1, 1))]), lin(a), lin(b_)), Roughness=.92, Normal=m.bump(m.noise(30, 6), .7, .025))

def _stove():
    STEEL, WOOD = PP.steel(), PP.wood(); POT = _soot("pot", "#D3D6DA", True); BR = [brick(i) for i in range(3)]; MORT = plain("mort", "#8F8577", .95, bump=.6, bscale=30)
    # ---------- stove, fire, pot
    SX, SY = .9, .62; BH = .135; r0 = 0
    for r_ in range(4):
        for side in ("f", "b", "l", "r"):
            L_ = 1.5 if side in "fb" else 1.0; x = -L_/2-(.15 if r_ % 2 else 0)
            while x < L_/2:
                a, b = max(x, -L_/2), min(x+.29, L_/2); x += .3; mid = (a+b)/2
                if b-a < .05 or (side == "f" and r_ < 3 and abs(mid) < .3): continue
                z = .07+r_*BH+rng.normal()*.002; j = rng.normal(size=2)*.006
                cc = {"f": (SX+mid, SY-.5+j[0], z), "b": (SX+mid, SY+.5, z), "l": (SX-.72, SY+mid, z), "r": (SX+.72, SY+mid, z)}[side]
                cube("b", cc, (b-a, .16, BH-.016) if side in "fb" else (.16, b-a, BH-.016), BR[random.randrange(3)], bev=.014, rot=(0, 0, j[1]*2))
    for q, sz in (((SX-.5, SY-.5, .27), (.44, .13, .53)), ((SX+.5, SY-.5, .27), (.44, .13, .53)), ((SX, SY-.5, .475), (.6, .13, .1)), ((SX-.72, SY, .27), (.13, 1, .53)), ((SX, SY+.5, .27), (1.4, .13, .53))): cube("m", q, sz, MORT, bev=0)
    FM = NT("fire"); fz = FM.sep(FM.coord())[2]; em = FM.n.new("ShaderNodeEmission"); FM.put(em.inputs[0], FM.ramp(FM.math("ADD", FM.math("MULTIPLY", fz, 2.2), FM.math("MULTIPLY", FM.math("SUBTRACT", FM.noise(7), .5), .5)), [(0, lin("#FFE27A")), (.25, lin("#FFB01E")), (.55, lin("#FF5A08")), (1, lin("#C81E02"))])); em.inputs[1].default_value = 1.5; FM.t.links.new(em.outputs[0], FM.out.inputs[0]); flames = []
    for i in range(13):
        x = -.24+.04*i+rng.normal()*.01; h = .2+.24*(1-abs(x)/.3)*random.uniform(.7, 1.1); f = lathe("fl", [(.005, -.02), (.05, .03), (.062, .1), (.04, h*.55), (.018, h*.8), (.002, h)], FM.m, None, seg=16, n=24, loc=(SX+x, SY-.35+rng.normal()*.09, .04)); flames.append((f, random.random()*6))
    for i in range(4): tube("log", [(SX-.2+.13*i, SY-.85+.05*i, .05), (SX-.05+.03*i, SY-.1, .07+.02*(i % 2))], [.042, .045], WOOD, None, seg=14)
    fl = bpy.data.lights.new("fl", "POINT"); fl.color = (1, .42, .1); fl.energy = 30; fl.shadow_soft_size = .12; fo = bpy.data.objects.new("fl", fl); fo.location = (SX, SY-.62, .3); bpy.context.scene.collection.objects.link(fo)
    PZ = .53; pr = [(.02, 0), (.4, .0), (.62, .1), (.78, .36), (.82, .66), (.79, .9), (.80, .98), (.88, 1.0), (.89, 1.03), (.84, 1.045), (.76, 1.0), (.75, .8), (.7, .6)]
    lathe("pot", pr, POT, None, seg=96, n=130, loc=(SX, SY, PZ))
    for s in (-1, 1): tube("hd", [(s*.8, 0, .74), (s*1.0, -.02, .8), (s*1.0, -.02, .93), (s*.8, 0, .92)], [.03, .032, .03], STEEL, None, loc=(SX, SY, PZ), seg=16)
    CU = NT("curry"); n_ = CU.noise(5, 5, dist=1.2); CURRY = CU.set(Base_Color=CU.ramp(n_, [(.3, lin("#5E1606")), (.5, lin("#A32F0B")), (.68, lin("#DE6A12"))]), Roughness=.12, Coat_Weight=.6, Normal=CU.bump(CU.noise(14, 4), .5, .03))
    lathe("curry", [(.001, .99), (.3, .985), (.6, .97), (.77, .95)], CURRY, None, sm=False, loc=(SX, SY, PZ))
    MT = NT("meat"); MEAT = MT.set(Base_Color=MT.ramp(MT.noise(7, 6), [(.3, lin("#4A1A0A")), (.55, lin("#8A3513")), (.75, lin("#B9541C"))]), Roughness=.3, Coat_Weight=.5, Normal=MT.bump(MT.noise(12, 7), .9, .05))
    BONE = plain("bone", "#F0E2C4", .45, bump=.2); POTA = plain("potato", "#E2A32A", .35, sss=.1, bump=.2, coat=.5); LEAF = plain("cori", "#3E8B22", .5)
    def lump(c, r, mat):
        o = ball("lump", c, r, mat, None, s=(1.25, .95, .8), seg=32, rot=tuple(rng.random(3)*3)); me = o.data
        ph_ = rng.random(3)*6
        for v in me.vertices: v.co *= 1+.13*math.sin(v.co.x*17/r*.12+ph_[0])*math.cos(v.co.y*15/r*.12+ph_[1])+.06*math.sin(v.co.z*40/r*.12+ph_[2])
        return o
    for i in range(30):
        a = i*2.399; r = .67*math.sqrt((i+.5)/30); hh = .1*(1-(r/.7)**2)
        lump((SX+r*math.cos(a), SY+r*math.sin(a), PZ+1.0+hh), random.uniform(.095, .135), POTA if i % 5 == 2 else MEAT)
    for i in range(4):
        a = -2.3+i*.5; q = Vector((SX+.42*math.cos(a), SY+.42*math.sin(a), PZ+1.08)); tube("bn", [(0, 0, 0), (.05*(i-1.5), -.04, .13), (.08*(i-1.5), -.06, .2)], [.024, .02, .024], BONE, None, loc=q, seg=12); 
        for d in (-1, 1): ball("bk", q+Vector((.08*(i-1.5)+d*.018, -.06, .21)), .028, BONE)
    for i in range(130):
        a = random.random()*6.283; r = .7*math.sqrt(random.random()); cube("co", (SX+r*math.cos(a), SY+r*math.sin(a), PZ+1.1+.09*(1-(r/.7)**2)), (.035, .022, .004), LEAF, bev=0, rot=tuple(rng.random(3)*1.2))
    # steam: soft noise cards
    SM = NT("steam"); uv = SM.coord("UV"); mp = SM.n.new("ShaderNodeMapping"); SM.t.links.new(uv, mp.inputs[0]); mp.inputs["Scale"].default_value = (2.2, 1.6, 1); nz = SM.noise(2.0, 5, mp.outputs[0], .55, 1.4); s_ = SM.sep(uv)
    ed = SM.math("MULTIPLY", SM.math("SINE", SM.math("MULTIPLY", s_[0], math.pi)), SM.math("MULTIPLY", SM.math("POWER", SM.math("SUBTRACT", 1, s_[1]), 1.1), SM.math("MULTIPLY", s_[1], 7, clamp=True)))
    al = SM.math("MULTIPLY", SM.math("MULTIPLY", SM.math("SUBTRACT", nz, .44, clamp=True), 4.5, clamp=True), SM.math("MULTIPLY", ed, .62), clamp=True); em = SM.n.new("ShaderNodeEmission"); em.inputs[0].default_value = (1, .98, .95, 1); em.inputs[1].default_value = 1.0; tr = SM.n.new("ShaderNodeBsdfTransparent"); mx = SM.n.new("ShaderNodeMixShader"); SM.put(mx.inputs[0], al); SM.t.links.new(tr.outputs[0], mx.inputs[1]); SM.t.links.new(em.outputs[0], mx.inputs[2]); SM.t.links.new(mx.outputs[0], SM.out.inputs[0])
    so = grid("steam", [[(SX-.75+1.5*u, SY-.25, PZ+1.08+1.5*v) for u in (0, 1)] for v in (0, 1)], SM.m, wrap=False, smooth=False); so.visible_shadow = False; so.visible_glossy = False; so.visible_diffuse = False
    def up(t):
        for o, k in flames: o.scale = (1+.12*math.sin(t*17+k), 1, 1+.22*math.sin(t*13+k*2)); o.rotation_euler = (.1*math.sin(t*11+k), .13*math.sin(t*9+k), 0)
        fl.energy = 30+7*math.sin(t*19)+4*math.sin(t*31); mp.inputs["Location"].default_value = (.05*t, -.55*t, .15*t)
    return up
def _plates():
    STEEL = PP.steel()
    # ---------- 25 plates
    tower = []
    for i in range(25):
        o = lathe("pl", [(.002, .012), (.2, .012), (.235, .03), (.27, .058), (.305, .06), (.31, .052), (.285, .046), (.24, .012), (.2, -.002), (.002, -.002)], STEEL, None, seg=72, n=50, loc=(-1.17+.02*math.sin(i*1.9), .36+.015*math.cos(i*2.3), .03+i*.066)); o.rotation_euler = (rng.normal()*.012, rng.normal()*.012, i); tower.append(o)
def _ground(mat, stove):
    # ---------- ground, grass, mat, trees, banner
    GR = NT("ground"); GROUND = GR.set(Base_Color=GR.mix(GR.noise(1.5, 5), lin("#3C6B1C"), lin("#5E8F2A")), Roughness=1)
    obj("g", [(-60, -8, 0), (60, -8, 0), (60, 90, 0), (-60, 90, 0)], [(0, 1, 2, 3)], GROUND, smooth=False)
    GB = NT("blade"); oi = GB.n.new("ShaderNodeNewGeometry"); GRASS = GB.set(Base_Color=GB.ramp(GB.math("ADD", GB.math("MULTIPLY", oi.outputs["Random Per Island"], .7), GB.math("MULTIPLY", GB.noise(1.2), .3)), [(0, lin("#3F7A1B")), (.5, lin("#6BA62D")), (1, lin("#B2C24E"))]), Roughness=.55, Subsurface_Weight=0)
    n = 110000; x = rng.uniform(-3.4, 3.4, n); y = -2.7+10.5*rng.random(n)**1.7
    ok = ~((np.abs(x) < 1.62) & (y > -2.45) & (y < -.72) & mat) & ~((np.abs(x-SX) < .8) & (np.abs(y-SY) < .58) & stove); x, y = x[ok], y[ok]; n = len(x)
    h = rng.uniform(.05, .15, n)*(1+.4*np.sin(x*3)*np.cos(y*2.3)); a = rng.uniform(0, 6.283, n); w_ = .009*(1+np.clip(y, 0, 9)*.12); dx, dy = np.cos(a)*w_, np.sin(a)*w_; lx, ly = rng.normal(0, .035, n), rng.normal(0, .035, n)
    V = np.empty((n, 5, 3)); V[:, 0] = np.stack([x-dx, y-dy, 0*x], 1); V[:, 1] = np.stack([x+dx, y+dy, 0*x], 1); V[:, 2] = np.stack([x+dx*.7+lx*.4, y+dy*.7+ly*.4, h*.6], 1); V[:, 3] = np.stack([x-dx*.7+lx*.4, y-dy*.7+ly*.4, h*.6], 1); V[:, 4] = np.stack([x+lx, y+ly, h], 1)
    i = np.arange(n)*5; F = np.concatenate([np.stack([i, i+1, i+2], 1), np.stack([i, i+2, i+3], 1), np.stack([i+3, i+2, i+4], 1)]); obj("grass", V.reshape(-1, 3), F.tolist(), GRASS, smooth=False)
def _mat():
    MA = NT("mat"); uv = MA.sep(MA.coord("UV")); st = MA.math("FRACT", MA.math("MULTIPLY", uv[0], 9)); wv = MA.math("MULTIPLY", MA.math("SINE", MA.math("MULTIPLY", uv[0], 900)), MA.math("SINE", MA.math("MULTIPLY", uv[1], 420)))
    col = MA.mix(MA.math("LESS_THAN", st, .14), lin("#C41A1E"), lin("#F5B92B")); col = MA.mix(MA.math("GREATER_THAN", MA.math("ABSOLUTE", MA.math("SUBTRACT", uv[1], .5)), .45), col, lin("#F3E3BD")); MAT = MA.set(Base_Color=MA.mix(MA.math("MULTIPLY", MA.noise(40), .3), col, (.1, .02, .02, 1)), Roughness=.95, Normal=MA.bump(wv, .6, .012), Sheen_Weight=.06)
    gx, gy = np.linspace(-1.6, 1.6, 90), np.linspace(-2.42, -.76, 50); P = [[(x_, y_, .05+.013*math.sin(x_*5+y_*2)+.01*math.sin(y_*8)) for x_ in gx] for y_ in gy]; m_ = grid("mat", P, MAT, None, wrap=False).modifiers.new("t", "SOLIDIFY"); m_.thickness = .025
def _trees(items):
    LF = NT("leaf"); g_ = LF.n.new("ShaderNodeNewGeometry"); LEAVES = LF.set(Base_Color=LF.ramp(g_.outputs["Random Per Island"], [(0, lin("#255E1C")), (.6, lin("#4C9029")), (1, lin("#8DBB3C"))]), Roughness=.5)
    BARK = plain("bark", "#5F4127", .95, bump=.9, bscale=14, vary=.5)
    def tree(x, y, s):
        tube("tr", [(x, y, 0), (x+.05*s, y, .9*s), (x-.04*s, y, 1.9*s)], [.17*s, .12*s, .09*s], BARK); V = []; F = []
        for cx, cz, r in ((0, 2.5, .95), (-.7, 2.1, .7), (.7, 2.15, .72), (.15, 3.1, .65)):
            ball("in", (x+cx*s, y, cz*s), r*s*.86, plain("dk", "#1F4A17", 1), seg=20); m = int(2600*r); d = rng.normal(size=(m, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
            for e in d:
                if e[1] > .35: continue
                q = np.array([x+cx*s, y, cz*s])+e*r*s*rng.uniform(.84, 1.08); u = np.cross(e+rng.normal(size=3)*.5, rng.normal(size=3)); u /= np.linalg.norm(u); v_ = np.cross(u, e+rng.normal(size=3)*.4); v_ /= np.linalg.norm(v_); k = .075*s; b = len(V); V += [q-u*k, q+v_*k*.5, q+u*k, q-v_*k*.5]; F.append((b, b+1, b+2, b+3))
        obj("lv", V, F, LEAVES, smooth=False)
    for x_, y_, s_ in items: tree(x_, y_, s_)
def _banner():
    WHITE = PP.M("teeth", "#F7F1E4", .25, coat=.5)
    im = Image.new("RGB", (1400, 380), "#FFF1C9"); d = ImageDraw.Draw(im); ft = ImageFont.truetype(FONT, 215, layout_engine=ImageFont.Layout.RAQM); d.rectangle([14, 14, 1385, 365], outline="#D8262B", width=12); d.text((700, 200), "পিকনিক ২০২৬", font=ft, fill="#C4161C", anchor="mm"); im.save("/tmp/banner3d.png")
    BN = NT("banner"); ti = BN.n.new("ShaderNodeTexImage"); ti.image = bpy.data.images.load("/tmp/banner3d.png"); BN.t.links.new(BN.coord("UV"), ti.inputs[0]); BAN = BN.set(Base_Color=ti.outputs[0], Roughness=.9, Normal=BN.bump(BN.noise(120), .2, .004))
    P = [[(.0+1.75*u, 2.3+.09*math.sin(u*9+v), 2.42+.52*v-.16*math.sin(math.pi*u)) for u in np.linspace(0, 1, 60)] for v in np.linspace(0, 1, 14)]; ban = grid("ban", P, BAN, wrap=False)
    BAM = plain("bam", "#C8A24B", .45, bump=.2, bscale=20, vary=.4)
    for px in (-.04, 1.8): tube("pole", [(px, 2.33, 0), (px+.02, 2.33, 3.15)], [.035, .03], BAM)
    FC = [plain("f%d" % i, c_, .85) for i, c_ in enumerate(("#E3342B", "#F5B92B", "#1E9E52", "#1F74D8", "#E2559B"))]
    for i in range(19):
        x_ = -3+i*.33; z_ = 3.42+.22*math.cos((x_+.2)*1.5); obj("fg", [(x_, 3.2, z_), (x_+.26, 3.2, z_+.01), (x_+.13, 3.17, z_-.3)], [(0, 1, 2)], FC[i % 5], smooth=False)
    tube("rope", [(-3+.33*i, 3.2, 3.42+.22*math.cos((-3+.33*i+.2)*1.5)) for i in range(20)], [.009, .009], WHITE, seg=6, n=80)
TREES = ((-2.1, 5.2, 1.1), (2.7, 6.0, 1.25), (.2, 11, 1.2), (-4, 12, 1.5), (4.2, 13, 1.5))
def picnic(stove=True, plates=True, mat=True, banner=True):
    import studio as ST; ST.sun(); up = _stove() if stove else (lambda t: None)
    if plates: _plates()
    _ground(mat, stove); _trees(TREES)
    if mat: _mat()
    if banner: _banner()
    return up
def wallpic(path, x, z, w, h, y=1.93):
    grid("fr", [[(x-w/2, y-.02, z-h/2), (x+w/2, y-.02, z-h/2)], [(x-w/2, y-.02, z+h/2), (x+w/2, y-.02, z+h/2)]], picmat(path), wrap=False, smooth=False); cube("frb", (x, y+.0, z), (w+.12, .03, h+.12), PP.wood("#4A2A14", "#7A4A24"), bev=.012)
def room(wall="#F2C879", dado="#2E8C7A"):
    """winter morning room: lime-washed wall, red polished floor, window with sun, wooden shelf with steel tins"""
    import studio as ST
    W = NT("wall"); o = W.sep(W.coord()); c = W.mix(W.math("LESS_THAN", o[2], 1.05), lin(wall), lin(dado)); c = W.mix(W.math("LESS_THAN", W.math("ABSOLUTE", W.math("SUBTRACT", o[2], 1.05)), .025), c, lin("#F8F0DC")); c = W.mix(W.math("MULTIPLY", W.noise(2.2, 6), .3), c, W.mix(1., c, (.72, .68, .62, 1), "MULTIPLY")); WM = W.set(Base_Color=c, Roughness=.9, Normal=W.bump(W.noise(9, 7), .35, .03))
    F = NT("floor"); F.set(Base_Color=F.mix(F.noise(3, 5), lin("#8E2015"), lin("#B53524")), Roughness=F.math("ADD", .16, F.math("MULTIPLY", F.noise(6), .22)), Coat_Weight=.4, Normal=F.bump(F.noise(4, 3), .06, .02))
    obj("fl", [(-6, -8, 0), (6, -8, 0), (6, 2, 0), (-6, 2, 0)], [(0, 1, 2, 3)], F.m, smooth=False); obj("wl", [(-6, 2, 0), (6, 2, 0), (6, 2, 6), (-6, 2, 6)], [(0, 1, 2, 3)], WM, smooth=False)
    cube("sk", (0, 1.98, .07), (12, .05, .14), PP.M("skirt", "#6A1810", .4), bev=.01); G = PP.wood("#2F6B4A", "#4C9468"); wx, wz = 1.15, 2.55
    cube("wo", (wx, 1.97, wz), (1.12, .1, 1.42), G); cube("wg", (wx, 1.915, wz), (.92, .02, 1.22), PP.M("sky", "#CFEBFA", .2, Emission_Color=lin("#CFEBFA"), Emission_Strength=1.6), bev=0)
    for i in range(5): tube("bar", [(wx-.36+.18*i, 1.88, wz-.62), (wx-.36+.18*i, 1.88, wz+.62)], [.014, .014], PP.M("iron", "#2B2B2B", .5, 1), seg=10, n=4)
    for q in (-1, 1): cube("sh", (wx+q*.78, 1.86, wz), (.42, .045, 1.34), G, rot=(0, 0, -q*.35))
    cube("shelf", (-1.05, 1.82, 2.62), (1.25, .32, .05), PP.wood()); TIN = [PP.steel(), PP.steel("brass", "#D9A441"), PP.steel("cop", "#C9764A")]
    for i in range(5): h = .2+.05*(i % 3); lathe("tin", [(.002, 0), (.09, 0), (.095, .02), (.095, h), (.085, h+.03), (.02, h+.05), (.015, h+.075), (.002, h+.08)], TIN[i % 3], sm=False, loc=(-1.52+.235*i, 1.8, 2.645))
    ST.light("AREA", (2.6, -2.5, 4.4), (-.2, .5, 1.2), 300, 1.6, (1, .88, .68)); ST.light("AREA", (-3, -6, 3), (0, 0, 1.6), 260, 3, (.95, .95, 1)); ST.light("AREA", (-1.5, 1.5, 4.6), (0, -.2, 1.8), 110, 1.2, (1, .85, .6)); return lambda t: None
def uthon():
    """courtyard: mud house with thatched roof, swept clay ground, grass edge, trees"""
    import studio as ST; ST.sun(); _trees(((-3.4, 7.5, 1.4), (3.6, 9, 1.6), (.4, 12, 1.5))); C = NT("clay"); C.set(Base_Color=C.mix(C.noise(2.5, 6), lin("#B98452"), lin("#D3A270")), Roughness=.95, Normal=C.bump(C.noise(7, 8), .5, .03)); obj("g", [(-40, -8, 0), (40, -8, 0), (40, 60, 0), (-40, 60, 0)], [(0, 1, 2, 3)], C.m, smooth=False)
    W = NT("mud"); o = W.sep(W.coord()); c = W.mix(W.math("LESS_THAN", o[2], -.62), W.mix(W.noise(3, 6), lin("#D9A066"), lin("#EBBE86")), lin("#6E3B20")); W.set(Base_Color=c, Roughness=.95, Normal=W.bump(W.noise(5, 8), .6, .05)); hx, hy = .75, 4.0; cube("house", (hx, hy, 1.15), (3.6, 2, 2.3), W.m, bev=.05)
    cube("dr", (hx-.75, hy-1.02, .85), (.72, .06, 1.6), PP.wood("#3F2512", "#6B4222")); cube("drf", (hx-.75, hy-1.0, .88), (.86, .06, 1.74), PP.wood("#23483A", "#2F6B4A")); cube("wn", (hx+.7, hy-1.01, 1.3), (.6, .06, .62), PP.M("dk2", "#1D1510", .8)); 
    for i in range(4): tube("wb", [(hx+.5+.13*i, hy-1.06, 1.0), (hx+.5+.13*i, hy-1.06, 1.6)], [.018, .018], PP.wood(), seg=8, n=4)
    TH = NT("thatch"); g = TH.n.new("ShaderNodeNewGeometry"); TH.set(Base_Color=TH.ramp(g.outputs["Random Per Island"], [(0, lin("#8A6A35")), (.5, lin("#C09A52")), (1, lin("#E3C67F"))]), Roughness=.9); V = []; F = []; n = 14000; u = rng.uniform(-2.15, 2.15, n); v = rng.random(n); 
    for i in range(n):
        y = hy-1.45+v[i]*1.6; z = 2.1+v[i]*1.35; l = rng.uniform(.25, .5); dx = rng.normal()*.05; b = 4*i; V += [(hx+u[i]-.013, y, z), (hx+u[i]+.013, y, z), (hx+u[i]+dx+.008, y-l*.76, z-l*.62+rng.normal()*.02), (hx+u[i]+dx-.008, y-l*.76, z-l*.62)]; F.append((b, b+1, b+2, b+3))
    obj("th", V, F, TH.m, smooth=False); obj("thb", [(hx-2.15, hy-1.5, 2.02), (hx+2.15, hy-1.5, 2.02), (hx+2.15, hy+.2, 3.45), (hx-2.15, hy+.2, 3.45)], [(0, 1, 2, 3)], PP.M("thb", "#7A5C2E", .95), smooth=False); return lambda t: None
# ---- things (all return the object; place with .location, or person.hold("L", thing))
def plate(r=.31): k = r/.31; return lathe("pl", [(.002*k, .012), (.2*k, .012), (.235*k, .03), (.27*k, .058), (.305*k, .06), (.31*k, .052), (.285*k, .046), (.24*k, .012), (.2*k, -.002), (.002*k, -.002)], PP.steel(), seg=72, n=50)
def gur_pot(s=1.):
    C = NT("terra"); C.set(Base_Color=C.mix(C.noise(4, 5), lin("#A9502A"), lin("#C9703F")), Roughness=.8, Normal=C.bump(C.noise(18, 5), .3, .02)); e = empty("gur"); lathe("p", [(.002, 0), (.14, 0), (.25, .1), (.28, .22), (.22, .35), (.15, .4), (.16, .43), (.2, .46), (.19, .475), (.15, .45)], C.m, e)
    G = NT("gur"); G.set(Base_Color=G.mix(G.noise(5), lin("#7A3206"), lin("#C46A12")), Roughness=.08, Coat_Weight=1., Subsurface_Weight=.2, Normal=G.bump(G.noise(9), .2, .02)); lathe("g", [(.002, .47), (.08, .465), (.155, .44)], G.m, e, sm=False)
    for i in range(3): a = i*2.2+.4; tube("drip", [(.17*math.cos(a), .17*math.sin(a), .47), (.215*math.cos(a), .215*math.sin(a), .45), (.225*math.cos(a), .225*math.sin(a), .36), (.265*math.cos(a), .265*math.sin(a), .27-.04*i)], [.03, .034, .024, .032], G.m, e, seg=12, n=20)
    e.scale = (s,)*3; return e
def trunk():
    """rusty tin trunk with a lid that opens: returns (whole, lid); lid.rotation_euler = (-angle, 0, 0)"""
    R = NT("rust"); n = R.ramp(R.noise(4.5, 8, dist=.6), [(.42, (0, 0, 0, 1)), (.58, (1, 1, 1, 1))]); R.set(Base_Color=R.mix(n, lin("#2F5F58"), R.mix(R.noise(16, 6), lin("#6B2E10"), lin("#B5622A"))), Metallic=.35, Roughness=.7, Normal=R.bump(R.noise(24, 8), .55, .02)); I = PP.steel("iron2", "#8C7A64", .5); e = empty("trunk"); w, d, h = 1.5, .85, .62
    for c, z in (((0, -d/2, h/2), (w, .04, h)), ((0, d/2, h/2), (w, .04, h)), ((-w/2, 0, h/2), (.04, d, h)), ((w/2, 0, h/2), (.04, d, h)), ((0, 0, .03), (w, d, .05))): cube("s", c, z, R.m, e, bev=.012)
    lid = empty("lid", (0, d/2, h+.01), e); P = [[(x, -d/2-(d/2+.025)*math.cos(a), .17*math.sin(a)**.6+.0) for a in np.linspace(.02, math.pi-.02, 24)] for x in np.linspace(-w/2-.025, w/2+.025, 20)]; m = grid("ld", P, R.m, lid, wrap=False).modifiers.new("t", "SOLIDIFY"); m.thickness = .03
    for q in (-1, 1): obj("ls", [(q*(w/2+.02), -d/2-(d/2+.025)*math.cos(a), .17*math.sin(a)**.6) for a in np.linspace(.02, math.pi-.02, 24)], [tuple(range(24))], R.m, lid, smooth=False)
    for x in (-w/2+.1, 0, w/2-.1): cube("bd", (x, -d/2-.025, h/2), (.07, .02, h), I, e, bev=.006)
    for x in (-w/2+.07, w/2-.07):
        for z in (.08, h-.08):
            for k in (-.035, .035): ball("rv", (x+.03+k, -d/2-.04, z), .017, I, e, seg=10)
    lock = empty("lock", (0, -d/2-.07, h-.12), e); cube("lk", (0, 0, -.05), (.17, .06, .17), PP.steel("brass", "#D9A441"), lock, bev=.03); tube("sh", [(-.05, 0, .03), (-.05, 0, .11), (0, 0, .15), (.05, 0, .11), (.05, 0, .03)], [.016, .016], PP.steel(), lock, seg=12); ball("kh", (0, -.035, -.05), .022, PP.M("dk2", "#1D1510", .8), lock, s=(1, .4, 1.6), seg=12); return e, lid, lock
def phone(img, w=1.5):
    """big smartphone standing up; img = 9:16 picture of the screen (draw it with rsvg-convert)"""
    h = w*16/9; e = empty("phone"); cube("ph", (0, .04, 0), (w+.14, .1, h+.2), PP.M("pb", "#16191D", .25, coat=1.), e, bev=.045); grid("sc", [[(-w/2, -.018, -h/2), (w/2, -.018, -h/2)], [(-w/2, -.018, h/2), (w/2, -.018, h/2)]], picmat(img, .25, .35), e, wrap=False, smooth=False); return e
def card(img, w, h):
    """flat paper/board with a picture or Bengali text: price tag, calendar page, note"""
    e = empty("card"); cube("cb", (0, .012, 0), (w, .02, h), PP.M("paper", "#FFF9EA", .9), e, bev=.004); grid("cs", [[(-w/2, 0, -h/2), (w/2, 0, -h/2)], [(-w/2, 0, h/2), (w/2, 0, h/2)]], picmat(img), e, wrap=False, smooth=False); return e
def handi():
    """the big cooking pot, empty; origin = centre of the bottom"""
    e = empty("handi"); pr = [(.02, 0), (.4, .0), (.62, .1), (.78, .36), (.82, .66), (.79, .9), (.80, .98), (.88, 1.0), (.89, 1.03), (.84, 1.045)]; pi_ = [(.845, 1.045), (.765, 1.0), (.755, .9), (.785, .66), (.745, .37), (.59, .13), (.38, .04), (.002, .035)]; lathe("pot", pr, _soot("pot2", "#D3D6DA", True), e, seg=96, n=120)
    I_ = NT("inner"); o_ = I_.sep(I_.coord()); f_ = I_.math("MULTIPLY", I_.math("SUBTRACT", 1, I_.math("DIVIDE", I_.math("ADD", o_[2], I_.math("MULTIPLY", I_.noise(4, 4), .5)), .72), clamp=True), 2.2, clamp=True); I_.set(Base_Color=I_.mix(f_, lin("#D9DCDF"), lin("#B4511B")), Metallic=I_.math("SUBTRACT", .75, I_.math("MULTIPLY", f_, .75)), Roughness=.42, Normal=I_.bump(I_.noise(6, 3), .3, .04)); lathe("poti", pi_, I_.m, e, seg=96, n=100)
    for q in (-1, 1): tube("hd", [(q*.8, 0, .74), (q*1.0, -.02, .8), (q*1.0, -.02, .93), (q*.8, 0, .92)], [.03, .032, .03], PP.steel(), e, seg=16)
    return e
def bone(s=1.):
    e = empty("bone"); B = PP.M("bone", "#F0E2C4", .45, bump=.2); tube("b", [(0, 0, -.16), (0, .01, 0), (0, 0, .16)], [.034, .026, .034], B, e, seg=16)
    for z in (-1, 1):
        for q in (-1, 1): ball("k", (q*.032, 0, z*.18), .045, B, e, seg=16)
    e.scale = (s,)*3; return e
def thermometer():
    e = empty("th"); tube("t", [(0, 0, 0), (0, -.30, .05)], [.020, .020], PP.M("tg", "#F4F8FA", .12, coat=1.), e, seg=14); tube("r", [(0, -.02, .012), (0, -.22, .045)], [.0215, .0215], PP.M("tr", "#E0202B", .3), e, seg=14, flat=.6); ball("tip", (0, -.31, .052), .026, PP.M("tr", "#E0202B", .3), e, seg=16); return e
def suitcase():
    e = empty("suit"); L_ = PP.M("lea", "#8A3B1E", .45, bump=.5, bscale=30, coat=.2); D_ = PP.M("lea2", "#4A1E10", .5); cube("s", (0, 0, .30), (.52, .22, .42), L_, e, bev=.05)
    for x in (-.15, .15): cube("st", (x, 0, .30), (.05, .235, .43), D_, e, bev=.008); cube("bk", (x, -.125, .34), (.07, .02, .05), PP.steel("brass", "#D9A441"), e, bev=.006)
    tube("h", [(-.09, 0, .51), (-.08, 0, .60), (.08, 0, .60), (.09, 0, .51)], [.018, .018], D_, e, seg=12)
    for x in (-.18, .18): ball("w", (x, 0, .05), .05, PP.M("whl", "#1C1C1C", .4), e, s=(1, .5, 1), seg=20)
    return e
def cat(hat=True):
    """orange party cat with real fur; returns (whole, head, tail, arms) - arms[0]/[1] = left/right paw empties"""
    e = empty("cat"); F_ = PP.M("fur0", "#D9781F", .9); W_ = PP.M("fur1", "#FFF1DC", .9); SO = PP.strandmat("#E8872A", .5); SW = PP.strandmat("#FFF4E2", .5); SD = PP.strandmat("#A8500F", .5)
    def fur(c, r, s, n, ln, par, skip=None):
        P1, P2, P3 = [], [], []
        while len(P1)+len(P2)+len(P3) < n:
            d = rng.normal(size=3); d /= np.linalg.norm(d); p = np.array(c)+d*r*np.array(s)
            if skip and skip(p, d): continue
            g = d*.55+np.array([d[0]*.2, .10, -.75]); g /= np.linalg.norm(g); l = ln*rng.uniform(.7, 1.2); q = [p+(d*.45*(1-u)+g*u)*l*u+rng.normal(size=3)*.003*u for u in np.linspace(0, 1, 5)]; belly = r < .07 or d[1] < -.55 and abs(d[0]) < .5 and d[2] < .35; st = math.sin(p[2]*34+abs(p[0])*9) > .72 and not belly
            (P2 if belly else P3 if st else P1).append(q)
        for P, m in ((P1, SO), (P2, SW), (P3, SD)):
            if P: PP.strands("fur", P, .0032, m, par)
    ball("body", (0, 0, .42), .30, F_, e, s=(1, .85, 1.25)); fur((0, 0, .42), .30, (1, .85, 1.25), 5200, .07, e)
    for q in (-1, 1): ball("foot", (q*.15, -.12, .06), .10, W_, e, s=(.85, 1.35, .65)); fur((q*.15, -.12, .06), .10, (.85, 1.35, .65), 500, .03, e)
    h = empty("chead", (0, -.03, .86), e); ball("hd", (0, 0, .10), .29, F_, h, s=(1.08, .92, .92)); eye_ = lambda p, d: any((p[0]-q*.12)**2+(p[2]-.13)**2 < .0068 and d[1] < 0 for q in (-1, 1)) or (abs(p[0]) < .05 and -.02 < p[2] < .06 and d[1] < -.6); fur((0, 0, .10), .29, (1.08, .92, .92), 5200, .055, h, eye_)
    for q in (-1, 1):
        tube("er", [(q*.17, .0, .28), (q*.215, .0, .40), (q*.235, .0, .50)], [.10, .062, .010], F_, h, seg=18, flat=.45); tube("ei", [(q*.175, -.035, .30), (q*.212, -.030, .38), (q*.230, -.02, .45)], [.062, .038, .006], PP.M("pink", "#F2A08E", .6, sss=.3), h, seg=14, flat=.3)
        G = NT("ceye"); o = G.sep(G.coord()); r_ = G.math("SQRT", G.math("ADD", G.math("POWER", G.math("MULTIPLY", o[0], 1.9), 2), G.math("POWER", G.math("MULTIPLY", o[2], .85), 2))); G.set(Base_Color=G.ramp(G.math("MULTIPLY", r_, 9), [(0, (.004, .004, .004, 1)), (.42, (.004, .004, .004, 1)), (.47, lin("#B7D843")), (1, lin("#5E9A1E"))]), Roughness=.04, Coat_Weight=1.); ball("ey", (q*.12, -.215, .13), .078, G.m, h, s=(1, .7, 1.05), seg=32)
        ball("mz", (q*.05, -.265, .0), .062, W_, h, s=(1.1, .8, .8)); fur((q*.05, -.265, .0), .062, (1.1, .8, .8), 260, .022, h)
        PP.strands("wh", [[np.array([q*.08, -.30, .0+.018*i]), np.array([q*.24, -.33, .02+.04*i]), np.array([q*.40, -.28, -.01+.06*i])] for i in (-1, 0, 1)], .0028, SW, h)
    ball("ns", (0, -.325, .035), .026, PP.M("pink2", "#D9626B", .3, coat=.6), h, s=(1.3, .7, .8), seg=20)
    if hat:
        H_ = NT("hat"); uv = H_.sep(H_.coord("UV")); H_.set(Base_Color=H_.mix(H_.math("LESS_THAN", H_.math("FRACT", H_.math("ADD", H_.math("MULTIPLY", uv[1], 4), uv[0])), .35), lin("#6A35C9"), lin("#FFD23F")), Roughness=.5); lathe("hat", [(.13, 0), (.07, .17), (.004, .34)], H_.m, h, sm=False, loc=(0, .02, .345)); fuzz("hp", (0, .02, .69), .05, PP.M("pom2", "#FF5C8A", .9), h, n=900, w=.006)
    tl = empty("tail", (0, .22, .22), e); q_ = [(0, 0, 0), (.14, .14, .06), (.30, .12, .24), (.30, .06, .46), (.22, .04, .56)]; tube("tl", q_, [.055, .055, .055, .05, .03], F_, tl, seg=16); PP.strands("tf", PP.along(q_, [.06, .062, .062, .056, .02], 1500, .10, .35, 5), .003, SO, tl)
    ar = []
    for q in (-1, 1): a = empty("paw", (q*.24, -.06, .62), e); tube("pw", [(0, 0, 0), (q*.08, -.10, .02), (q*.10, -.22, .08)], [.075, .066, .06], F_, a, seg=16); ball("pt", (q*.10, -.24, .09), .060, W_, a); fur((q*.10, -.24, .09), .060, (1, 1, 1), 420, .022, a, lambda p, d: False); PP.strands("pf", PP.along([(0, 0, 0), (q*.08, -.10, .02), (q*.10, -.22, .08)], [.078, .070, .062], 700, .25, .3, 4), .003, SO, a); ar.append(a)
    return e, h, tl, ar
def instance(col, loc, rotz=0., s=1.):
    """cheap copy of a whole character: col = as_collection(person)"""
    o = bpy.data.objects.new("inst", None); o.instance_type = "COLLECTION"; o.instance_collection = col; o.location = loc; o.rotation_euler = (0, 0, rotz); o.scale = (s,)*3; bpy.context.scene.collection.objects.link(o); return o
def as_collection(root):
    c = bpy.data.collections.new("crowd"); sc = bpy.context.scene.collection
    for o in [root]+list(root.children_recursive): c.objects.link(o); sc.objects.unlink(o)
    return c

# ---- look v2 helpers (28 Dec 2026): glowing lamps (6) and water (5). Particles (7) = fx=[...] in the shots file, crowds (3) = instance + as_collection
def _bulbmat(col, e):
    m = NT("bulb"); m.set(Base_Color=lin(col), Emission_Color=lin(col), Emission_Strength=e, Roughness=.3); return m.m
def string_lights(a, b, n=14, sag=.35, cols=("#FFC861", "#FF6B4A", "#7CE08A", "#6FB7FF"), e=3.2, lamps=3, power=14):
    """coloured party bulbs on a hanging wire from point a to point b; a few real lamps so that they light the people too. Returns up(t) (gentle twinkle)"""
    a, b = np.array(a, float), np.array(b, float); q = [a+(b-a)*u-np.array([0, 0, sag*4*u*(1-u)]) for u in np.linspace(0, 1, n)]; tube("wire", q, [.008, .008], PP.M("wire", "#1B1B1B", .6), seg=6, n=n*4); M_ = [_bulbmat(c, e) for c in cols]
    for i, p in enumerate(q): ball("bulb", p-np.array([0, 0, .055]), .042, M_[i % len(M_)], None, s=(1, 1, 1.3), seg=16)
    L = []
    for i in range(lamps): l = bpy.data.lights.new("bl", "POINT"); l.energy = power; l.color = (1, .74, .42); l.shadow_soft_size = .12; o = bpy.data.objects.new("bl", l); o.location = q[int((i+.5)*n/lamps)]+np.array([0, -.15, -.2]); bpy.context.scene.collection.objects.link(o); L.append(l)
    def up(t):
        for i, m in enumerate(M_): next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = e*(.75+.25*math.sin(t*5+i*1.6))
    return up
def diya(x, y, z=0., s=1., power=7):
    """small clay lamp with a living flame; returns up(t). Keep it inside the `moving` window"""
    C = memo_("terra2", lambda: plain("terra2", "#A9502A", .8, bump=.3, bscale=24)); O = memo_("oil", lambda: plain("oil", "#8A5A12", .08, coat=1.)); e = empty("diya", (x, y, z)); e.scale = (s,)*3; lathe("d", [(.002, 0), (.06, 0), (.12, .035), (.145, .075), (.132, .078), (.10, .045), (.002, .035)], C, e, sm=False, seg=40); lathe("o", [(.002, .058), (.12, .06)], O, e, sm=False, seg=32); F_ = _bulbmat("#FFA836", 26.); f = lathe("flame", [(.004, 0), (.026, .03), (.030, .06), (.016, .11), (.002, .16)], F_, e, seg=16, n=20, loc=(0, -.10, .07)); f.visible_shadow = False
    l = bpy.data.lights.new("dl", "POINT"); l.color = (1, .50, .16); l.energy = power*s*s; l.shadow_soft_size = .03; o = bpy.data.objects.new("dl", l); o.parent = e; o.location = (0, -.12, .22); bpy.context.scene.collection.objects.link(o); k = random.random()*9
    def up(t): f.scale = (1+.10*math.sin(t*17+k), 1, 1+.18*math.sin(t*13+k*2)); f.rotation_euler = (.10*math.sin(t*9+k), .12*math.sin(t*7+k), 0); l.energy = power*s*s*(1+.18*math.sin(t*19+k))
    return up
_mm = {}
def memo_(k, f):
    try: _mm[k].name
    except Exception: _mm[k] = f()
    return _mm[k]
def water(x0, x1, y0, y1, z=.012, col="#0E4A50", wave=.35):
    """pond or puddle: dark clear water with moving ripples that mirrors lamps and people. Returns up(t); if the ripples move, put the whole water in `moving`"""
    m = NT("water"); mp = m.n.new("ShaderNodeMapping"); m.t.links.new(m.coord(), mp.inputs[0]); mp.inputs["Scale"].default_value = (1, 2.6, 1); h = m.math("ADD", m.noise(3.2, 3, mp.outputs[0], .5, .6), m.math("MULTIPLY", m.noise(11, 2, mp.outputs[0]), .35)); m.set(Base_Color=lin(col), Roughness=.03, Coat_Weight=1., IOR=1.33, Specular_IOR_Level=.9, Normal=m.bump(h, wave, .04)); obj("water", [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], m.m, smooth=False)
    def up(t): mp.inputs["Location"].default_value = (.12*t, .30*t, 0)
    return up
