import sys, os, json, math; sys.path.insert(0, "/home/claude/three")
from lib3d import *
import lib3d as L
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]; FR = json.loads(sys.argv[2]); RES = float(sys.argv[3]); SPP = int(sys.argv[4]); FPS = 15
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
# ---------- materials
SK = NT("skin"); c = SK.coord(); pc = SK.mix(SK.math("MULTIPLY", SK.noise(6), .5), lin("#C98755"), lin("#B87043"))
def near(p, r):
    n = SK.n.new("ShaderNodeVectorMath"); n.operation = "DISTANCE"; SK.put(n.inputs[0], c); n.inputs[1].default_value = p
    return SK.math("POWER", SK.math("SUBTRACT", 1, SK.math("DIVIDE", n.outputs["Value"], r), clamp=True), 1.3)
bl = SK.math("ADD", near((.27, -.34, -.09), .2), near((-.27, -.34, -.09), .2)); pc = SK.mix(SK.math("MULTIPLY", bl, .75), pc, lin("#D9553F"))
SKIN = SK.set(Base_Color=pc, Roughness=.48, Subsurface_Weight=.18, Subsurface_Radius=(.1, .04, .02), Subsurface_Scale=.4, Coat_Weight=.08, Normal=SK.bump(SK.noise(70, 4), .12, .01))
CAP = knit("cap", "#97192B", 52, 21, band=(.42, .485, "#F3B72E")); RIM = knit("rim", "#A81F33", 5, 60); POM = plain("pom", "#F2B62F", .95, Sheen_Weight=.5)
BLUE = knit("blue", "#1769D2", 42, 17, band=(.98, 1.1, "#F1E4C6")); BLUE2 = knit("blue2", "#1769D2", 14, 13); CUFF = knit("cuff", "#0F4FA8", 6, 40)
ORG = knit("org", "#EE8A17", 9, 44); ORG2 = knit("org2", "#EE8A17", 10, 13)
PANT = NT("pant"); w = PANT.n.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = 26; w.bands_direction = "DIAGONAL"; PANT.t.links.new(PANT.coord(), w.inputs[0])
PANT = PANT.set(Base_Color=PANT.mix(w.outputs[1], lin("#3E4149"), lin("#565A64")), Roughness=.9, Normal=PANT.bump(w.outputs[1], .35, .008), Sheen_Weight=.2)
SHOE = plain("shoe", "#5B2F16", .32, bump=.15, bscale=60, coat=.3); SOLE = plain("sole", "#22170F", .8)
HAIR = plain("hair", "#17120F", .42); WHITE = plain("teeth", "#F7F1E4", .25, coat=.5); DARK = plain("mouth", "#3A0B0E", .55); TONG = plain("tongue", "#D2525A", .3, sss=.2, coat=.4); LIP = plain("lip", "#A95543", .4, sss=.15)
EY = NT("eye"); o_ = EY.sep(EY.coord()); rr = EY.math("SQRT", EY.math("ADD", EY.math("POWER", o_[0], 2), EY.math("POWER", o_[2], 2))); rr = EY.math("ADD", rr, EY.math("MULTIPLY", EY.math("GREATER_THAN", o_[1], 0), 1))
EYE = EY.set(Base_Color=EY.ramp(EY.math("MULTIPLY", rr, 8), [(0, (.004, .003, .002, 1)), (.21, (.004, .003, .002, 1)), (.24, lin("#4A2511")), (.40, lin("#7A4420")), (.455, lin("#24120A")), (.49, lin("#F6F1EA"))]), Roughness=.08, Coat_Weight=1.0, Coat_Roughness=.02)
def steel(name, col="#C9CDD2", soot=False, rough=.24):
    m = NT(name); co = m.coord(); s_ = m.sep(co); n1 = m.noise(3.2, 3); col = lin(col)
    st = m.noise(1.0, 3, vec=None); 
    mp = m.n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (2, 2, 90); m.t.links.new(co, mp.inputs[0]); br = m.noise(3, 3, mp.outputs[0])
    if soot:
        f = m.math("SUBTRACT", 1, m.math("DIVIDE", m.math("SUBTRACT", s_[2], m.math("MULTIPLY", n1, .28)), .42), clamp=True); col = m.mix(f, col, lin("#15110E")); ro = m.math("ADD", rough, m.math("MULTIPLY", f, .5))
        me = m.math("SUBTRACT", 1, m.math("MULTIPLY", f, .8))
    else: ro, me = m.math("ADD", rough-.06, m.math("MULTIPLY", br, .14)), 1.0
    return m.set(Base_Color=col, Metallic=me, Roughness=ro, Normal=m.bump(br, .06, .006, m.bump(m.noise(5.5, 1), .28, .05)))
POT = steel("pot", "#D3D6DA", True); STEEL = steel("steel", "#DDE0E3"); WOOD = NT("wood"); w = WOOD.n.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = 9; w.inputs["Distortion"].default_value = 5; w.inputs["Detail"].default_value = 3; WOOD.t.links.new(WOOD.coord(), w.inputs[0])
WOOD = WOOD.set(Base_Color=WOOD.mix(w.outputs[1], lin("#6B3B19"), lin("#A9682F")), Roughness=.6, Normal=WOOD.bump(w.outputs[1], .3, .01))
def brick(i):
    m = NT("brick%d" % i); a, b_ = [("#B4492B", "#8C3520"), ("#A33F25", "#7A2C1A"), ("#C25A36", "#96402A")][i]
    return m.set(Base_Color=m.mix(m.ramp(m.noise(9, 5), [(.35, (0, 0, 0, 1)), (.65, (1, 1, 1, 1))]), lin(a), lin(b_)), Roughness=.92, Normal=m.bump(m.noise(30, 6), .7, .025))
BR = [brick(i) for i in range(3)]; MORT = plain("mort", "#8F8577", .95, bump=.6, bscale=30)
# ---------- mama
root = empty("root", (-.44, 0, 0)); bod = empty("bod", (0, 0, 0), root)
for s in (-1, 1):
    tube("leg", [(s*.17, 0, .1), (s*.175, .01, .4), (s*.15, 0, .85)], [.135, .15, .19], PANT, root)
    ball("shoe", (s*.19, -.09, .09), .16, SHOE, root, s=(.82, 1.45, .62)); ball("sole", (s*.19, -.09, .035), .165, SOLE, root, s=(.84, 1.45, .25))
lathe("body", [(.02, .66), (.36, .66), (.43, .74), (.45, .95), (.42, 1.2), (.37, 1.42), (.26, 1.57), (.14, 1.62)], BLUE, bod, sy=.82)
def ring(name, c, rx, ry, r, mat, parent, tilt=0, seg=20, n=72, wob=0):
    P = []
    for i in range(n+1):
        a = 2*math.pi*i/n; e = np.array([math.cos(a), math.sin(a), 0]); q = np.array([rx*e[0], ry*e[1], tilt*e[1]+wob*math.sin(3*a)])
        P.append([q+r*(math.cos(b)*e+math.sin(b)*np.array([0, 0, 1])) for b in np.linspace(0, 2*math.pi, seg, endpoint=False)])
    return grid(name, P, mat, parent, loc=c)
ring("hem", (0, 0, .72), .405, .33, .062, CUFF, bod)
ring("muf1", (0, -.01, 1.55), .27, .25, .1, ORG, bod, tilt=.05, wob=.012); ring("muf2", (0, -.02, 1.66), .25, .24, .095, ORG, bod, tilt=.03, wob=-.012)
muf = empty("muf", (.13, -.3, 1.56), bod); tube("tail", [(0, 0, .02), (.03, -.075, -.12), (.055, -.105, -.35), (.075, -.11, -.62)], [.105, .115, .12, .125], ORG2, muf, flat=.26)
for i in range(11): tube("fr", [(-.03+i*.021, -.11, -.62), (-.03+i*.021+random.uniform(-.01, .01), -.115, -.74)], [.011, .008], POM, muf, seg=8, n=6)
head = empty("head", (0, -.02, 1.6), root); hc = empty("hc", (0, 0, .5), head)
ball("face", (0, 0, 0), .5, SKIN, hc, s=(.93, .9, .98), seg=64)
th0 = .86; ph = np.linspace(0, 2*math.pi, 96, endpoint=False); op = lambda p: th0*(1+.05*np.sin(p)); R = .565
P = [[(R*math.sin(t)*math.cos(p), -R*math.cos(t)*.97, R*math.sin(t)*math.sin(p)*1.04) for p in ph for t in [op(p)+(math.pi-.002-op(p))*k]] for k in np.linspace(0, 1, 40)]
grid("cap", P, CAP, hc)
rp = []
for p in np.linspace(0, 2*math.pi, 97):
    t = op(p); q = np.array([R*math.sin(t)*math.cos(p), -R*math.cos(t)*.97, R*math.sin(t)*math.sin(p)*1.04]); n1 = q/np.linalg.norm(q); n2 = np.array([math.cos(p), .75, math.sin(p)]); n2 = n2-n1*n1.dot(n2); n2 /= np.linalg.norm(n2)
    rp.append([q+.052*(math.cos(b)*n1+math.sin(b)*n2) for b in np.linspace(0, 2*math.pi, 20, endpoint=False)])
grid("rim", rp, RIM, hc)
fuzz("pom", (0, 0, .66), .14, POM, hc, n=5000)
eyes, lids = [], []
for s in (-1, 1):
    e = ball("eye", (s*.165, -.345, .085), .122, EYE, hc, seg=48); eyes.append(e)
    def lid(b0, b1, r):
        return [[(r*math.cos(a), -r*math.sin(a)*math.cos(b), r*math.sin(a)*math.sin(b)) for b in np.linspace(b0, b1, 16)] for a in np.linspace(.02, math.pi-.02, 28)]
    u = grid("lidU", lid(.62, 2.6, .131), SKIN, hc, wrap=False, loc=(s*.165, -.345, .085)); lo = grid("lidL", lid(-2.6, -.72, .129), SKIN, hc, wrap=False, loc=(s*.165, -.345, .085)); lids.append(u)
    for o in (u, lo): m_ = o.modifiers.new("t", "SOLIDIFY"); m_.thickness = .01
def hairtube(name, path, rad, parent, n=700, ln=.35, loc=(0, 0, 0)):
    tube(name, path, [r*.8 for r in rad], HAIR, parent, seg=16, loc=loc); q = spline(path, 200); V = []; F = []
    for i in range(n):
        t0 = random.uniform(-.05, .9); a = random.uniform(0, 6.283); k = random.uniform(.75, 1.12); b = 4*i; pts = []
        for t in (max(0, t0), min(1, t0+ln*random.uniform(.6, 1))):
            j = int(t*199); r = np.interp(t, np.linspace(0, 1, len(rad)), rad)*k; pts.append(q[j]+np.array([0, -abs(math.cos(a))*r, math.sin(a)*r]))
        d = np.array([0, .3, 1])*.0045; pts[1] = pts[1]+rng.normal(size=3)*.006; V += [pts[0]-d, pts[0]+d, pts[1]+d*.3, pts[1]-d*.3]; F.append((b, b+1, b+2, b+3))
    return obj(name+"h", V, F, HAIR, parent, smooth=False, loc=loc)
brows = []
for s in (-1, 1):
    b = empty("br", (s*.165, -.44, .255), hc); brows.append(b); hairtube("brow", [(-s*.11, 0, -.02), (-s*.03, -.012, .025), (s*.06, 0, .025), (s*.12, .045, -.015)], [.022, .032, .028, .008], b, n=350)
    hairtube("mus", [(s*.005, -.5, -.125), (s*.1, -.505, -.15), (s*.2, -.46, -.165), (s*.285, -.40, -.115), (s*.315, -.385, -.045)], [.036, .052, .046, .026, .006], hc, n=900)
    ball("wing", (s*.062, -.475, -.055), .045, SKIN, hc)
ball("nose", (0, -.5, -.035), .083, SKIN, hc, s=(1, .95, .92))
mo = empty("mo", (0, -.372, -.262), hc); ball("mouth", (0, 0, 0), .1, DARK, mo, s=(1.15, .42, .8)); ball("tong", (0, -.022, -.04), .06, TONG, mo, s=(1.1, .5, .55)); ball("teeth", (0, -.018, .055), .075, WHITE, mo, s=(1.05, .42, .3))
def lipring():
    P = []
    for i in range(65):
        a = 2*math.pi*i/64; e = np.array([math.cos(a)*.118, 0, math.sin(a)*.083]); P.append([e+.016*(math.cos(b)*np.array([math.cos(a), 0, math.sin(a)])+math.sin(b)*np.array([0, -1, 0])) for b in np.linspace(0, 6.283, 12, endpoint=False)])
    return P
grid("lip", lipring(), LIP, mo)
def hand(parent, c, grip=True, s=1):
    h = empty("hand", c, parent)
    if grip:
        ball("palm", (.055*s, .045, 0), .095, SKIN, h, s=(.8, .85, 1))
        for k in range(4):
            z = .075-k*.05; tube("fin", [(.09*s, 0, z), (.05*s, -.085, z), (-.03*s, -.09, z-.004), (-.07*s, -.04, z-.006)], [.03, .031, .03, .026], SKIN, h, seg=16, n=18)
        tube("thumb", [(.06*s, -.05, .1), (.0, -.09, .12), (-.045*s, -.08, .125)], [.033, .033, .027], SKIN, h, seg=16, n=14)
    else:
        ball("palm", (0, 0, 0), .1, SKIN, h, s=(1, .5, .85))
        for k, a in enumerate((.5, .2, -.08, -.36)):
            d = np.array([math.cos(a), 0, math.sin(a)]); tube("fin", [d*.06, d*.14+np.array([0, -.012, 0]), d*(.21-.012*abs(k-1))], [.032, .031, .024], SKIN, h, seg=16, n=14)
        tube("thumb", [(-.02, -.02, .05), (.02, -.05, .13), (.05, -.05, .18)], [.034, .033, .026], SKIN, h, seg=16, n=14)
    return h
aL = empty("aL", (-.32, 0, 1.42), bod); tube("armL", [(.06, 0, -.02), (-.13, -.02, -.03), (-.3, -.06, .12), (-.36, -.1, .36), (-.37, -.12, .5)], [.15, .145, .13, .115, .105], BLUE2, aL); ring("cufL", (-.37, -.12, .5), .085, .085, .036, CUFF, aL)
hL = hand(aL, (-.375, -.12, .62), True, 1); tube("shaft", [(0, 0, -.3), (0, 0, .7)], [.034, .03], WOOD, hL, seg=20)
tube("neck", [(0, 0, .66), (0, 0, .86)], [.022, .02], STEEL, hL, seg=16); bz = np.linspace(0, 1, 14); P = [[(x*(.105+.05*t), -.03*math.cos(x*1.4)-.05*t*t, .82+.4*t) for x in np.linspace(-1, 1, 14)] for t in bz]
bl_ = grid("blade", P, STEEL, hL, wrap=False); m_ = bl_.modifiers.new("t", "SOLIDIFY"); m_.thickness = .014; m_ = bl_.modifiers.new("b", "BEVEL"); m_.width = .006
aR = empty("aR", (.32, 0, 1.42), bod); tube("armR", [(-.06, 0, -.02), (.1, -.03, -.1), (.17, -.14, -.32), (.27, -.32, -.36), (.36, -.4, -.3)], [.15, .145, .13, .112, .1], BLUE2, aR); ring("cufR", (.375, -.41, -.29), .08, .08, .035, CUFF, aR).rotation_euler = (0, 1.0, -.5)
hR = hand(aR, (.46, -.46, -.235), False); hR.rotation_euler = (-.2, -.45, -.2)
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
fl = bpy.data.lights.new("fl", "POINT"); fl.color = (1, .42, .1); fl.energy = 30; fl.shadow_soft_size = .12; fo = bpy.data.objects.new("fl", fl); fo.location = (SX, SY-.62, .3); S.collection.objects.link(fo)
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
# ---------- 25 plates
tower = []
for i in range(25):
    o = lathe("pl", [(.002, .012), (.2, .012), (.235, .03), (.27, .058), (.305, .06), (.31, .052), (.285, .046), (.24, .012), (.2, -.002), (.002, -.002)], STEEL, None, seg=72, n=50, loc=(-1.17+.02*math.sin(i*1.9), .36+.015*math.cos(i*2.3), .03+i*.066)); o.rotation_euler = (rng.normal()*.012, rng.normal()*.012, i); tower.append(o)
# ---------- ground, grass, mat, trees, banner
GR = NT("ground"); GROUND = GR.set(Base_Color=GR.mix(GR.noise(1.5, 5), lin("#3C6B1C"), lin("#5E8F2A")), Roughness=1)
obj("g", [(-60, -8, 0), (60, -8, 0), (60, 90, 0), (-60, 90, 0)], [(0, 1, 2, 3)], GROUND, smooth=False)
GB = NT("blade"); oi = GB.n.new("ShaderNodeNewGeometry"); GRASS = GB.set(Base_Color=GB.ramp(GB.math("ADD", GB.math("MULTIPLY", oi.outputs["Random Per Island"], .7), GB.math("MULTIPLY", GB.noise(1.2), .3)), [(0, lin("#3F7A1B")), (.5, lin("#6BA62D")), (1, lin("#B2C24E"))]), Roughness=.55, Subsurface_Weight=0)
n = 110000; x = rng.uniform(-3.4, 3.4, n); y = -2.7+10.5*rng.random(n)**1.7
ok = ~((np.abs(x) < 1.62) & (y > -2.45) & (y < -.72)) & ~((np.abs(x-SX) < .8) & (np.abs(y-SY) < .58)); x, y = x[ok], y[ok]; n = len(x)
h = rng.uniform(.05, .15, n)*(1+.4*np.sin(x*3)*np.cos(y*2.3)); a = rng.uniform(0, 6.283, n); w_ = .009*(1+np.clip(y, 0, 9)*.12); dx, dy = np.cos(a)*w_, np.sin(a)*w_; lx, ly = rng.normal(0, .035, n), rng.normal(0, .035, n)
V = np.empty((n, 5, 3)); V[:, 0] = np.stack([x-dx, y-dy, 0*x], 1); V[:, 1] = np.stack([x+dx, y+dy, 0*x], 1); V[:, 2] = np.stack([x+dx*.7+lx*.4, y+dy*.7+ly*.4, h*.6], 1); V[:, 3] = np.stack([x-dx*.7+lx*.4, y-dy*.7+ly*.4, h*.6], 1); V[:, 4] = np.stack([x+lx, y+ly, h], 1)
i = np.arange(n)*5; F = np.concatenate([np.stack([i, i+1, i+2], 1), np.stack([i, i+2, i+3], 1), np.stack([i+3, i+2, i+4], 1)]); obj("grass", V.reshape(-1, 3), F.tolist(), GRASS, smooth=False)
MA = NT("mat"); uv = MA.sep(MA.coord("UV")); st = MA.math("FRACT", MA.math("MULTIPLY", uv[0], 9)); wv = MA.math("MULTIPLY", MA.math("SINE", MA.math("MULTIPLY", uv[0], 900)), MA.math("SINE", MA.math("MULTIPLY", uv[1], 420)))
col = MA.mix(MA.math("LESS_THAN", st, .14), lin("#C41A1E"), lin("#F5B92B")); col = MA.mix(MA.math("GREATER_THAN", MA.math("ABSOLUTE", MA.math("SUBTRACT", uv[1], .5)), .45), col, lin("#F3E3BD")); MAT = MA.set(Base_Color=MA.mix(MA.math("MULTIPLY", MA.noise(40), .3), col, (.1, .02, .02, 1)), Roughness=.95, Normal=MA.bump(wv, .6, .012), Sheen_Weight=.06)
gx, gy = np.linspace(-1.6, 1.6, 90), np.linspace(-2.42, -.76, 50); P = [[(x_, y_, .05+.013*math.sin(x_*5+y_*2)+.01*math.sin(y_*8)) for x_ in gx] for y_ in gy]; m_ = grid("mat", P, MAT, None, wrap=False).modifiers.new("t", "SOLIDIFY"); m_.thickness = .025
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
tree(-2.1, 5.2, 1.1); tree(2.7, 6.0, 1.25); tree(.2, 11, 1.2); tree(-4, 12, 1.5); tree(4.2, 13, 1.5)
im = Image.new("RGB", (1400, 380), "#FFF1C9"); d = ImageDraw.Draw(im); ft = ImageFont.truetype("/home/claude/rv/fonts/HindSiliguri-Bold.ttf", 215, layout_engine=ImageFont.Layout.RAQM); d.rectangle([14, 14, 1385, 365], outline="#D8262B", width=12); d.text((700, 200), "পিকনিক ২০২৬", font=ft, fill="#C4161C", anchor="mm"); im.save("/tmp/banner.png")
BN = NT("banner"); ti = BN.n.new("ShaderNodeTexImage"); ti.image = bpy.data.images.load("/tmp/banner.png"); BN.t.links.new(BN.coord("UV"), ti.inputs[0]); BAN = BN.set(Base_Color=ti.outputs[0], Roughness=.9, Normal=BN.bump(BN.noise(120), .2, .004))
P = [[(.0+1.75*u, 2.3+.09*math.sin(u*9+v), 2.42+.52*v-.16*math.sin(math.pi*u)) for u in np.linspace(0, 1, 60)] for v in np.linspace(0, 1, 14)]; ban = grid("ban", P, BAN, wrap=False)
BAM = plain("bam", "#C8A24B", .45, bump=.2, bscale=20, vary=.4)
for px in (-.04, 1.8): tube("pole", [(px, 2.33, 0), (px+.02, 2.33, 3.15)], [.035, .03], BAM)
FC = [plain("f%d" % i, c_, .85) for i, c_ in enumerate(("#E3342B", "#F5B92B", "#1E9E52", "#1F74D8", "#E2559B"))]
for i in range(19):
    x_ = -3+i*.33; z_ = 3.42+.22*math.cos((x_+.2)*1.5); obj("fg", [(x_, 3.2, z_), (x_+.26, 3.2, z_+.01), (x_+.13, 3.17, z_-.3)], [(0, 1, 2)], FC[i % 5], smooth=False)
tube("rope", [(-3+.33*i, 3.2, 3.42+.22*math.cos((-3+.33*i+.2)*1.5)) for i in range(20)], [.009, .009], WHITE, seg=6, n=80)
# steam: soft noise cards
SM = NT("steam"); uv = SM.coord("UV"); mp = SM.n.new("ShaderNodeMapping"); SM.t.links.new(uv, mp.inputs[0]); mp.inputs["Scale"].default_value = (2.2, 1.6, 1); nz = SM.noise(2.0, 5, mp.outputs[0], .55, 1.4); s_ = SM.sep(uv)
ed = SM.math("MULTIPLY", SM.math("SINE", SM.math("MULTIPLY", s_[0], math.pi)), SM.math("MULTIPLY", SM.math("POWER", SM.math("SUBTRACT", 1, s_[1]), 1.1), SM.math("MULTIPLY", s_[1], 7, clamp=True)))
al = SM.math("MULTIPLY", SM.math("MULTIPLY", SM.math("SUBTRACT", nz, .44, clamp=True), 4.5, clamp=True), SM.math("MULTIPLY", ed, .62), clamp=True); em = SM.n.new("ShaderNodeEmission"); em.inputs[0].default_value = (1, .98, .95, 1); em.inputs[1].default_value = 1.0; tr = SM.n.new("ShaderNodeBsdfTransparent"); mx = SM.n.new("ShaderNodeMixShader"); SM.put(mx.inputs[0], al); SM.t.links.new(tr.outputs[0], mx.inputs[1]); SM.t.links.new(em.outputs[0], mx.inputs[2]); SM.t.links.new(mx.outputs[0], SM.out.inputs[0])
so = grid("steam", [[(SX-.75+1.5*u, SY-.25, PZ+1.08+1.5*v) for u in (0, 1)] for v in (0, 1)], SM.m, wrap=False, smooth=False); so.visible_shadow = False; so.visible_glossy = False; so.visible_diffuse = False
# ---------- light, sky, camera
W = bpy.data.worlds.new("w"); S.world = W; W.use_nodes = True; t = W.node_tree; bg = next(n for n in t.nodes if n.type == "BACKGROUND"); g = NT.__new__(NT); g.t = t; g.n = t.nodes
vec = g.coord("Generated"); z = g.sep(vec)[2]; sky = g.ramp(z, [(0, lin("#D5EBF5")), (.1, lin("#8CCBF0")), (.35, lin("#3E9CE0")), (1, lin("#2470BE"))]); mp = g.n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, 3.2); t.links.new(vec, mp.inputs[0]); cl = g.ramp(g.noise(3.6, 6, mp.outputs[0], .55), [(.56, (0, 0, 0, 1)), (.72, (.9, .9, .9, 1))])
t.links.new(g.mix(cl, sky, (1, 1, 1, 1)), bg.inputs[0]); bg.inputs[1].default_value = .85
def light(kind, loc, tgt, e, size, col):
    l = bpy.data.lights.new("l", kind); l.energy = e; l.color = col; o = bpy.data.objects.new("l", l); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if kind == "SUN": l.angle = size
    else: l.size = size
light("SUN", (-4, -5, 6.5), (0, 0, 1), 4.2, .06, (1, .9, .74)); light("AREA", (1.6, -6, 2.6), (-.4, 0, 2), 130, 2.5, (.75, .87, 1)); light("AREA", (-2.6, 3.4, 4.2), (-.5, 0, 2), 240, 1.4, (1, .82, .55))
cam = bpy.data.cameras.new("c"); co = bpy.data.objects.new("c", cam); S.collection.objects.link(co); S.camera = co; cam.sensor_fit = "VERTICAL"; cam.sensor_height = 36; cam.lens = 61; cam.dof.use_dof = True; cam.dof.aperture_fstop = 1.1; tg = Vector((0, 0, 1.72))
R_ = S.render; R_.engine = "CYCLES"; R_.resolution_x = 1080; R_.resolution_y = 1920; R_.resolution_percentage = int(RES*100); C = S.cycles; C.samples = SPP; C.use_denoising = True; C.denoiser = "OPENIMAGEDENOISE"; C.max_bounces = 5; C.diffuse_bounces = 2; C.glossy_bounces = 3; C.transparent_max_bounces = 6; C.sample_clamp_indirect = 4; C.caustics_reflective = C.caustics_refractive = False; C.adaptive_threshold = .03
R_.use_persistent_data = True; R_.use_motion_blur = False; S.view_settings.view_transform = "Khronos PBR Neutral"
for lk in ():
    try: S.view_settings.look = lk; break
    except Exception: pass
S.view_settings.exposure = .12; R_.image_settings.file_format = "PNG"
env = json.load(open("/home/claude/three/env.json")) if os.path.exists("/home/claude/three/env.json") else [.6]*200
import time
for f in FR:
    t = f/FPS; e = env[min(f, len(env)-1)]; p = max(0, 1-t/.35)
    sq = 1+.012*math.sin(t*7)+.03*e; bod.scale = (2-sq, 2-sq, sq); head.location.z = 1.6+(sq-1)*1.5; head.rotation_euler = (-.05+.07*math.sin(t*5.2)-.05*e, .07*math.sin(t*3.1), .10*math.sin(t*2.2)+(.30 if t > 2.9 else 0)*min(1, max(0, (t-2.9)/.25)))
    aL.rotation_euler = (0, .09*math.sin(t*8)+.13, 0); lift = min(1, max(0, (t-2.6)/.3)); aR.rotation_euler = (.08*math.sin(t*6)-.1*lift, -.12*lift+.05*math.sin(t*6.4), 0); muf.rotation_euler = (.03*math.sin(t*5), .05*math.sin(t*4), 0)
    bk = max(0, 1-abs(((t+1.2) % 2.1)-1.75)/.07)
    for u in lids: u.rotation_euler = (1.0*bk-.05-.12*e, 0, 0)
    for s, b in zip((-1, 1), brows): b.location.z = .262+.035*e; b.rotation_euler = (0, s*.12*e, 0)
    gz = .28*lift
    for y_ in eyes: y_.rotation_euler = (.06, 0, .10+gz)
    mo.scale = (1.0-.12*e, 1, .28+1.05*e); mo.location.z = -.245-.03*e
    for o, k in flames: o.scale = (1+.12*math.sin(t*17+k), 1, 1+.22*math.sin(t*13+k*2)); o.rotation_euler = (.1*math.sin(t*11+k), .13*math.sin(t*9+k), 0)
    fl.energy = 30+7*math.sin(t*19)+4*math.sin(t*31); mp_ = SM.n["Mapping"]; mp_.inputs["Location"].default_value = (.05*t, -.55*t, .15*t)
    for i, o in enumerate(tower): o.location.x = -1.17+.02*math.sin(i*1.9)+.0011*i*math.sin(t*4+i*.06)
    d_ = 9.0-.18*t; co.location = (.25*math.sin(t*.5)-.1, -d_, 3.05); co.rotation_euler = (tg-co.location).to_track_quat("-Z", "Y").to_euler(); cam.dof.focus_distance = d_-.35
    R_.filepath = f"{OUT}/{f:04d}.png"; t0 = time.time()
    if os.path.exists(R_.filepath): continue
    bpy.ops.render.render(write_still=True); print("FRAME", f, "e", round(e,2), round(time.time()-t0, 1), flush=True)
