"""H5 দাদুর দশ টাকার ট্রাঙ্ক v2 (Tue 29 Dec): the trunk opens at ~5 s (v1: 9 s), the whole para queues, the cat gets token 24 and mama 25.
Why: H3b lost half its Facebook viewers between second 4 and 8, during a quiet phone-reading shot. The biggest gag must land inside 5 s."""
from lib3d import *
import people as PP, sets as SE, studio as ST
P = PP.Person
WHO = ["mama", "dadu", "mama", "tumpa", "mama", "dadu", "dadu", "mama", "tumpa"]
SPEED = 1.05
HEAD = ["ট্রাঙ্কের ভেতরে", "কে নড়ছে?!"]
def cam(lens=62, x=0, z=1.55, cz=2.9, f=2.): ST.camera((x, -9, cz), (x, 0, z), lens=lens*1.09, fstop=f)
def box(x=0, y=-.9, s=1.12, op=0):
    e, lid, lock = SE.trunk(); e.location = (x, y, 0); e.scale = (s,)*3; lid.rotation_euler = (-op, 0, 0); return e, lid, lock
def pots(x=0, y=-.9, n=5, z=.33):
    o = [SE.gur_pot(.92) for _ in range(n)]
    for i, g in enumerate(o): g.location = (x-.56+.28*i, y+.1*(-1)**i, z+.08*(i % 2))
    return o
def glow(x, y, z=.7):
    l = bpy.data.lights.new("gl", "POINT"); l.color = (1, .72, .12); l.shadow_soft_size = .3; o = bpy.data.objects.new("gl", l); o.location = (x, y, z); ST.S.collection.objects.link(o); return l
def spoon():
    e = empty("sp"); tube("h", [(0, 0, -.1), (0, 0, .32)], [.016, .02], PP.steel(), e, seg=12); ball("b", (0, 0, .42), .1, PP.steel(), e, s=(.75, .25, 1)); return e
def key():
    e = empty("ky"); B = PP.steel("brass", "#D9A441"); tube("k", [(0, 0, -.05), (0, 0, .34)], [.018, .018], B, e, seg=12); PP.ring("r", (0, 0, -.12), .07, .07, .02, B, e).rotation_euler = (1.57, 0, 0); cube("t", (.045, 0, .29), (.08, .025, .035), B, e, bev=.004); cube("t2", (.04, 0, .22), (.07, .025, .03), B, e, bev=.004); return e
def token(n, w=.46): return SE.card(SE.text_img(f"/tmp/tk{n}.png", 420, 420, n, bg="#FFD23F", fg="#B71C1C", size=230), w, w)
def plate(p, side, r=.33): o = SE.plate(r); p.hold(side, o); o.location = (.09, .02, .185); return o
def tears(m):
    W_ = PP.M("tear", "#BFE9FF", .02, coat=1., Transmission_Weight=.6, IOR=1.33); o = [ball("dr", (0, 0, 0), .042, W_, m.hc, s=(.8, .8, 1.3), seg=16) for _ in range(8)]
    def f(t, on=True):
        for i, d in enumerate(o): u = (t*1.7+i/8*2) % 1; q = 1 if i % 2 else -1; d.location = (q*(.19+.05*u), -.45-.10*u, .0-.62*u*u-.06*u); d.scale = ((1 if on else .001)*min(1, u*6+.2),)*3
    return f
def s0(T):   # frame 1: the trunk jumps by itself, two green eyes in the gap, mama and tumpa laugh at it
    SE.room(); cam(62, 0, 1.52); e, lid, lock = box(0, -1.05, 1.22); tag = SE.card(SE.text_img("/tmp/tag.png", 420, 260, "₹১০", bg="#FFD23F", fg="#B71C1C", size=170), .52, .32); tag.location = (.52, -1.68, .40)
    G = NT("geye"); o = G.sep(G.coord()); r_ = G.math("SQRT", G.math("ADD", G.math("POWER", G.math("MULTIPLY", o[0], 1.9), 2), G.math("POWER", G.math("MULTIPLY", o[2], .85), 2))); G.set(Base_Color=G.ramp(G.math("MULTIPLY", r_, 9), [(0, (.004, .004, .004, 1)), (.40, (.004, .004, .004, 1)), (.46, lin("#B7D843")), (1, lin("#5E9A1E"))]), Roughness=.04, Coat_Weight=1.)
    E = [ball("e", (x, -1.44, .84), .095, G.m, None) for x in (-.36, -.12)]; m = P("mama", -.56, .15, 12); u = P("tumpa", .66, .12, -12); a = T.at("দশ")
    def up(t):
        j = abs(math.sin(t*10.5))*(.55+.45*math.sin(t*2.1+1)); e.location.z = .10*j; e.rotation_euler = (0, .045*math.sin(t*21), 0); lid.rotation_euler = (-.27-.10*j, 0, 0); g = T.ez(t, a)
        for i, b in enumerate(E): b.scale = (1, 1, .08 if (t*1.3+.3) % 1 > .88 else 1); b.location.z = .84+.12*j; b.rotation_euler = (0, 0, .45*math.sin(t*4))
        m.pose(t, max(T.talk("mama", t), .7*(t < .2)), "happy", (.5, -.55), L=(-.30, -.44, 1.0+.05*math.sin(t*12)), R=(.60, -.44, 1.25+.06*math.sin(t*14)), lean=.06*math.sin(t*8), hop=.03*abs(math.sin(t*9)))
        u.pose(t+.4, .65*abs(math.cos(t*9)), "happy", (-.5, -.5), L=(-.30, -.46, 1.62), R=(.40, -.40, 1.42+.05*math.sin(t*12)), lean=-.05*math.sin(t*8), hop=.03*abs(math.sin(t*9+1)))
        tag.location.z = .40+.10*j; tag.rotation_euler = (0, .20*math.sin(t*11)+.5*T.pop(t, a)*math.exp(-3*max(0, t-a)), 0)
    return up, lambda t: m.bbox()+u.bbox()+[(-1.0, -1.7, 0), (1.0, -1.7, 0), (0, -1.7, 1.3)]
def s1(T):   # dadu, calm, the key
    SE.room(); cam(74, .05, 1.68); e, lid, lock = box(-.15, -1.15, .9); d = P("dadu", .05, 0, -2); k = key(); d.hold("R", k); k.location = (.16, -.05, .03); k.scale = (1.35,)*3
    def up(t): g = T.pop(t, .03, .3); e.location.z = .05*abs(math.sin(t*16)); d.pose(t+.5, T.talk("dadu", t), "proud", (.45*min(1, g), 0), L=(-.36, -.44, 1.0), R=(.52, -.45, .95+.68*g), rotR=(0, .18*math.sin(t*10), 0))
    return up, lambda t: d.bbox()+[(-1, -1.7, 0), (.7, -1.7, 1.1)]
def s2(T):   # OPEN: golden light, five pots of nolen gur, the thief cat pops up between them
    SE.room("#E0A95C"); cam(56, 0, 1.30, 5.3, 3.); e, lid, lock = box(0, -.95, 1.18); lock.location.z = -9; pp = pots(0, -1.02, z=.50); pz = [o.location.z for o in pp]; l = glow(0, -1.75, 1.9); m = P("mama", -.88, .12, 12); u = P("tumpa", .90, .12, -12); c, h, tl, ar = SE.cat(hat=False); c.scale = (.92,)*3; a = T.at("পাঁচ")-.1; GM = PP.M("gurlick", "#8A3F08", .08, coat=1.)
    for x, z, r in ((-.07, -.02, .040), (.06, -.035, .046), (0, -.055, .042), (.12, .01, .026)): ball("lk", (x, -.322, z), r, GM, h, s=(1.2, .45, .8), seg=16)
    def up(t):
        g = .25+.75*T.pop(t, 0, .35); k = T.pop(t, a, .3); [setattr(o.location, "z", z-.24*(1-T.ez(t, .02, .2))) for o, z in zip(pp, pz)]; lid.rotation_euler = (-1.75*g, 0, 0); l.energy = 14*g+2*math.sin(t*9); c.location = (.02, -.78, -.35+.80*k); h.rotation_euler = (0, .16*math.sin(t*9), .2*math.sin(t*5)); ar[0].rotation_euler = ar[1].rotation_euler = (.8+.3*math.sin(t*10), 0, 0)
        for x in c.children_recursive: x.hide_render = t < a
        for p, w, q in ((m, "mama", 1), (u, "", -1)): p.pose(t, T.talk(w, t) if w else .8*(t < .8), "shock", (.4*q, -.75), L=(-.56, -.34, 1.95+.05*math.sin(t*14)), R=(.50 if q < 0 else .56, -.36, 1.95+.05*math.sin(t*14+1)), hop=.16*max(0, math.sin(min(t, .5)*6.28)))
    return up, lambda t: m.bbox()+u.bbox()+[(-1.05, -1.6, .2), (1.05, 0, 2.1), (-1.05, -.4, 2.2)]
def s3(T):   # tumpa begs with a spoon, dadu shakes his head
    SE.room("#E0A95C"); cam(72, 0, 1.56, 3.3); box(.0, -1.25, .92, 1.75)[2].location.z = -9; pots(.14, -1.25, 4, .38); glow(0, -1.9, 1.5).energy = 30; u = P("tumpa", -.52, 0, 12, gripR=True); d = P("dadu", .66, .05, -10); s = spoon(); u.hold("R", s)
    def up(t): u.pose(t, T.talk("tumpa", t), "worry", (.7, .15), L=(-.2, -.46, 1.25), R=(.42, -.45, 1.42+.07*math.sin(t*12)), hop=.05*abs(math.sin(t*9)), rotR=(.1, .15, 0), lean=.05*math.sin(t*6)); d.pose(t, 0, "neutral", (-.7, 0), L=(-.12, -.47, 1.12), R=(.14, -.49, 1.06), head=(0, 0, .22*math.sin(t*8)))
    return up, lambda t: u.bbox()+d.bbox()
def s4(T):   # mama bids: ₹10 -> ₹500, then his phone
    ST.burst("#B71C1C", "#D32F2F"); cam(72, 0, 1.85, 2.4); m = P("mama", 0, 0, 0); im = SE.text_img("/tmp/ph.png", 540, 960, [("মামার", 330, 150, "#fff"), ("মোবাইল", 520, 150, "#FFD23F")], bg="#1565C0", border=None); p = SE.phone(im, .34); m.hold("R", p); p.location = (.12, -.10, .12); a = T.at("মোবাইলটাও"); p.scale = (.001,)*3
    def up(t): g = T.pop(t, a-.1); p.scale = (max(.001, g),)*3; m.pose(t, T.talk("mama", t), "worry" if t < a else "cry", (0, .1), L=(-.62, -.35, 1.45+.16*math.sin(t*13)*(t < a)), R=(.50, -.48, 1.3+.40*g), rotR=(0, 0, 0), hop=.06*abs(math.sin(t*8)), lean=.05*math.sin(t*7))
    return up, lambda t: m.bbox()+[(1.15, -.7, 1), (1.15, -.7, 2.6)]
def s5(T):   # dadu gives mama his own price tag back
    SE.room("#E0A95C"); cam(76, 0, 1.72); d = P("dadu", -.42, -.35, 10); m = P("mama", .72, .25, -14); c = SE.card(SE.text_img("/tmp/tag.png", 420, 260, "₹১০", bg="#FFD23F", fg="#B71C1C", size=170), .62, .38); b = T.at("বললি")
    def up(t): g = T.pop(t, .05, .35); c.location = (.14, -1.16, .75+.42*g); c.rotation_euler = (-.08, .10*math.sin(t*8), 0); d.pose(t+.4, T.talk("dadu", t), "sly", (.6, 0), L=(-.36, -.44, 1.05), R=(.50, -.50, .78+.30*g), head=(0, .06*math.sin(t*6), 0)); m.pose(t, 0, "worry", (-.5, -.5), L=(-.20, -.46, 1.0), R=(.20, -.46, 1.0), head=(.10, 0, 0), lean=.05*T.ez(t, b, .2))
    return up, lambda t: d.bbox()+m.bbox()+[(-.3, -1.1, .4), (.6, -1.1, 1.6)]
def s6(T):   # the whole para snakes away in a queue with plates
    ST.burst("#2E7D32", "#43A047"); ST.camera((0, -12, 5.6), (0, 1.0, 1.35), lens=52, fstop=6); src = []; g0 = SE.gur_pot(1.15); g0.location = (-1.0, -2.2, 0); d = P("dadu", -1.28, -1.45, 14); d.sc *= .95; d.root.scale = (d.sc,)*3
    for i, k in enumerate(("raju", "pintu", "mithu", "kaka")):
        p = P(k, 0, 0, 0); plate(p, "R", .32); p.pose(.4+i, .7, "happy", (-.4, 0), L=(-.52, -.38, 1.05), R=(.52, -.38, 1.75), rotR=(1.05, 0, 0)); src.append((p, SE.as_collection(p.root)))
    I = []
    for i in [q for q in range(25) if q != 4]: r, c = divmod(i, 5); c = c if r % 2 == 0 else 4-c; x = -.80+c*.68+(.0 if r else .46); I.append((SE.instance(src[(i*3+r) % 4][1], (x-.75*(r > 0), r*1.02-1.4, .17*r), -.35, .90), i))
    def up(t):
        for o, i in I: k = T.pop(t, .02+.018*i, .22); o.scale = (max(.001, .90*k),)*3; o.location.z = .17*(i//5)+.11*abs(math.sin(t*9-i*.5))*k
        for i, (p, _) in enumerate(src): p.pose(t+i, .5+.4*math.sin(t*13+i*2), "happy", (-.4, 0), L=(-.52, -.38, 1.05), R=(.52, -.38, 1.75+.08*math.sin(t*12+i)), rotR=(1.05, 0, 0))
        d.pose(t+.6, T.talk("dadu", t), "proud", (.5, 0), L=(-.36, -.42, 1.0), R=(.60, -.42, 1.7+.10*math.sin(t*10)))
    return up, lambda t: [(-3.2, -2.3, 0), (3.2, 3.4, 0), (-3.2, 3.4, 4.6)]
def s7(T):   # last in the queue: mama 25, the cat 24
    SE.room("#E0A95C"); cam(76, .02, 1.66); m = P("mama", .36, .10, -4); tr = tears(m); k = token("২৫", .56); c, h, tl, ar = SE.cat(); c.location = (-.58, -.55, 0); c.scale = (1.05,)*3; k2 = token("২৪", .36); k2.parent = c; k2.location = (.02, -.47, .52); a = T.at("পঁচিশ")
    def up(t):
        g = T.pop(t, a-.15, .3); tr(t+.4); k.location = (.36, -.95, .70+.42*g); k.scale = (1+.25*g*math.exp(-3*max(0, t-a)),)*3; k.rotation_euler = (-.08, .07*math.sin(t*9), 0); m.pose(t+.2, T.talk("mama", t), "cry", (-.5 if t < a else 0, -.3), L=(-.40, -.62, .92+.25*g), R=(.40, -.62, .92+.25*g), lean=.04*math.sin(t*8), head=(.04, .06*math.sin(t*7), 0))
        c.location.z = .06*abs(math.sin(t*9)); h.rotation_euler = (0, .14*math.sin(t*7), .45); tl.rotation_euler = (0, .35*math.sin(t*8), 0)
    return up, lambda t: m.bbox()+[(-1.25, -1.2, 0), (-.2, -1.2, 1.9), (.7, -1.1, 1.6)]
def s8(T):   # CTA: tumpa points at mama, who is still in the queue with token 25
    ST.burst("#1565C0", "#1E88E5"); cam(62, .02, 1.95, 2.5); u = P("tumpa", .46, -.10, -6); m = P("mama", -.66, .25, 8); tr = tears(m); k = token("২৫", .42); a, b = T.at("তাকে"), T.at("কমেন্টে"); g = SE.gur_pot(.8); g.location = (.98, -.55, 0)
    def up(t):
        q = T.ez(t, .1, .2)*(1-T.ez(t, b, .25)); tr(t, t < b); k.location = (-.66, -.62, 1.10+.03*math.sin(t*6)); k.rotation_euler = (-.06, .05*math.sin(t*5), .1); m.pose(t+.3, 0, "cry" if t < b else "smile", (.5, 0), L=(-.36, -.55, 1.08), R=(.36, -.55, 1.08), lean=.04*math.sin(t*6), hop=.10*max(0, math.sin((t-a)*9))*(a < t < a+.7))
        u.pose(t, T.talk("tumpa", t), "happy", (-.55*q, .05), L=(-.62, -.40, 1.40+.22*q+.09*math.sin(t*7)), R=(.52, -.36, 1.5+.10*math.sin(t*7+1.5)), hop=.05*abs(math.sin(t*6)))
    return up, lambda t: u.bbox()+m.bbox()
S_ = lambda text, at, **k: dict(k="stamp", text=text, at=at, **k)
SHOTS = [dict(lines=[0], build=s0, zoom=.07, over=[S_("₹১০ও না!", "দাম", x=730, y=450, size=92, rot=5)], cap_y=1470),
 dict(lines=[1], build=s1, after=.35, cap_y=1540),
 dict(lines=[2], build=s2, zoom=.10, over=[dict(k="title", text="নলেন গুড়!", at="নলেন", y=300, size=150), S_("৫ হাঁড়ি!", "পাঁচ", y=490, color="#B45309", size=96)], cap_y=1560),
 dict(lines=[3], build=s3, over=[S_("এক চামচ!", "চামচ!", x=400, y=400, color="#7B3FC4")], cap_y=1580),
 dict(lines=[4], build=s4, over=[dict(k="count", at=0, pre="₹", **{"from": 10}, to=500, dur=1.4, y=350)], cap_y=1560),
 dict(lines=[5], build=s5, cap_y=1575),
 dict(lines=[6], build=s6, after=.55, over=[dict(k="count", at=.05, **{"from": 1}, to=25, dur=.7, post=" জন!", y=330, size=200)], cap_y=1640),
 dict(lines=[7], build=s7, after=.2, cap_y=360),
 dict(lines=[8], build=s8, over=[S_("তাকে পাঠাও!", "তাকে", y=300, size=112, color="#1E8E5A", until="কমেন্টে"), dict(k="cta", at="কমেন্টে", items=["কমেন্টে নাম", "লাইক", "ফলো"], y=170, step=.45)], cap_y=1580)]
