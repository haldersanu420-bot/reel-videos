"""H5 দাদুর দশ টাকার ট্রাঙ্ক in 3D (Tue 29 Dec). Pattern for every 3D reel: WHO = speaker of each line l0..l7, SHOTS = one entry per cut.
build(T) makes the scene and returns (update(t), moving): moving = points (or function of t) that cover everything that moves; keep it tight, it decides the speed."""
from lib3d import *
import people as PP, sets as SE, studio as ST
P = PP.Person
WHO = ["mama", "tumpa", "dadu", "mama", "tumpa", "mama", "dadu", "tumpa"]
HEAD = ["ট্রাঙ্কের ভেতরে", "কী আছে?!"]
def cam(lens=62, x=0, z=1.55, cz=2.9, f=2.): ST.camera((x, -9, cz), (x, 0, z), lens=lens*1.09, fstop=f)   # closer: skin and hair must read on a phone
def box(x=0, y=-.9, s=1.12, op=0):
    e, lid, lock = SE.trunk(); e.location = (x, y, 0); e.scale = (s,)*3; lid.rotation_euler = (-op, 0, 0); return e, lid, lock
def pots(x=0, y=-.9, n=5):
    o = [SE.gur_pot(.92) for _ in range(n)]
    for i, g in enumerate(o): g.location = (x-.56+.28*i, y+.1*(-1)**i, .33+.08*(i % 2))
    return o
def glow(x, y, z=.7):
    l = bpy.data.lights.new("gl", "POINT"); l.color = (1, .72, .12); l.shadow_soft_size = .3; o = bpy.data.objects.new("gl", l); o.location = (x, y, z); ST.S.collection.objects.link(o); return l
def spoon():
    e = empty("sp"); tube("h", [(0, 0, -.1), (0, 0, .32)], [.016, .02], PP.steel(), e, seg=12); ball("b", (0, 0, .42), .1, PP.steel(), e, s=(.75, .25, 1)); return e
def key():
    e = empty("ky"); B = PP.steel("brass", "#D9A441"); tube("k", [(0, 0, -.05), (0, 0, .34)], [.018, .018], B, e, seg=12); PP.ring("r", (0, 0, -.12), .07, .07, .02, B, e).rotation_euler = (1.57, 0, 0); cube("t", (.045, 0, .29), (.08, .025, .035), B, e, bev=.004); cube("t2", (.04, 0, .22), (.07, .025, .03), B, e, bev=.004); return e
def s0(T):   # mama laughs at the rusty trunk, price tag ₹10
    SE.room(); cam(); box(.28); tag = SE.card(SE.text_img("/tmp/tag.png", 420, 260, "₹১০", bg="#FFD23F", fg="#B71C1C", size=170), .52, .32); tag.location = (.72, -1.47, .42); m = P("mama", -.50, .1, 10); a = T.at("দশ")
    def up(t): g = T.ez(t, a); m.pose(t, T.talk("mama", t), "happy", (.5, -.5+.3*g), L=(-.28, -.42, .95), R=(.62, -.42, 1.2+.04*math.sin(t*14)), lean=.05*math.sin(t*7)); tag.rotation_euler = (0, .16*math.sin(t*5)+.5*T.pop(t, a)*math.exp(-3*max(0, t-a)), 0)
    return up, lambda t: m.bbox()+[(.2, -1.5, .3), (1.1, -1.5, .75)]
def s1(T):   # two eyes blink inside the dark trunk
    SE.room(); cam(66, 0, 1.42); e, lid, lock = box(-.2, op=.0); lock.rotation_euler = (0, 0, 0); u = P("tumpa", .62, .05, -14); E = []
    for x in (-.34, -.10): b = ball("e", (x, -1.22, .80), .085, PP.eyemat(), None); E.append(b)
    a = T.at("ইঁদুরের")
    def up(t):
        o = .30*T.pop(t, a-.15); lid.rotation_euler = (-o, 0, 0); u.pose(t, T.talk("tumpa", t), "happy", (-.8, -.5), L=(-.35, -.45, 1.05), R=(.42, -.4, .98))
        for b in E: b.scale = (1, 1, .08 if (t*1.4) % 1 > .86 else 1); b.location.z = .62+.16*T.ez(t, a-.1); b.rotation_euler = (0, 0, .5*math.sin(t*5))
    return up, lambda t: u.bbox()+[(-1.1, -1.4, .3), (.7, -.5, 1.5)]
def s2(T):   # dadu, calm, the key
    SE.room(); cam(70, .05, 1.62); box(-.15, -1.15, .9); d = P("dadu", .05, 0, -2); k = key(); d.hold("R", k); k.location = (.16, -.05, .03); k.scale = (1.25,)*3; a = T.at("তালাটা")
    def up(t): g = T.pop(t, a); d.pose(t, T.talk("dadu", t), "proud" if t > a else "neutral", (.45*min(1, g), 0), L=(-.36, -.44, 1.0), R=(.55, -.45, .95+.68*g), rotR=(0, .15*math.sin(t*9), 0)); 
    return up, lambda t: d.bbox()
def s3(T):   # the lid opens: golden light, five pots of nolen gur
    SE.room("#E0A95C"); cam(60, 0, 1.3, 3.6); e, lid, lock = box(0, -.95, 1.15); lock.location.z = -9; pots(0, -.95); l = glow(0, -1.0, 1.05); m = P("mama", -1.02, .15, 18); u = P("tumpa", 1.02, .15, -18)
    def up(t): g = T.pop(t, .05, .45); lid.rotation_euler = (-1.75*g, 0, 0); l.energy = 240*g+12*math.sin(t*9); m.pose(t, T.talk("mama", t), "shock", (.35, -.8), L=(-.62, -.2, 1.35+.6*g), R=(.60, -.3, 1.3+.55*g), hop=.12*max(0, math.sin(min(t, .5)*6.28))); u.pose(t, 0, "shock", (-.35, -.8), L=(-.42, -.42, 1.3+.3*g), R=(.5, -.4, 1.3+.3*g))
    return up, lambda t: m.bbox()+u.bbox()+[(-1, -1.5, .3), (1, 0, 1.9)]
def s4(T):   # tumpa begs with a spoon
    SE.room("#E0A95C"); cam(70, 0, 1.5); box(.0, -1.25, .92, 1.75)[2].location.z = -9; pots(0, -1.25, 4); glow(0, -1.3, .95).energy = 65; u = P("tumpa", -.52, 0, 12, gripR=True); d = P("dadu", .66, .05, -10); s = spoon(); u.hold("R", s)
    def up(t): u.pose(t, T.talk("tumpa", t), "worry", (.7, .15), L=(-.2, -.46, 1.25), R=(.42, -.45, 1.35+.05*math.sin(t*12)), hop=.03*abs(math.sin(t*9)), rotR=(.1, .15, 0)); d.pose(t, 0, "neutral", (-.7, 0), L=(-.12, -.47, 1.12), R=(.14, -.49, 1.06), head=(0, 0, .12*math.sin(t*7)))
    return up, lambda t: u.bbox()+d.bbox()
def s5(T):   # mama bids: ₹10 -> ₹500, then his phone
    ST.burst("#B71C1C", "#D32F2F"); cam(66, 0, 1.75, 2.4); m = P("mama", 0, 0, 0); im = SE.text_img("/tmp/ph.png", 540, 960, [("মামার", 330, 150, "#fff"), ("মোবাইল", 520, 150, "#FFD23F")], bg="#1565C0", border=None); p = SE.phone(im, .30); m.hold("R", p); p.location = (.16, -.08, .12); a = T.at("মোবাইলটাও"); p.scale = (.001,)*3
    def up(t): g = T.pop(t, a-.1); p.scale = (max(.001, g),)*3; p.rotation_euler = (0, 0, 0); m.pose(t, T.talk("mama", t), "worry" if t < a else "cry", (0, .1), L=(-.62, -.35, 1.45+.16*math.sin(t*13)*(t < a)), R=(.55, -.48, 1.3+.35*g), rotR=(0, 0, 0), hop=.05*abs(math.sin(t*8)))
    return up, lambda t: m.bbox()
def s6(T):   # everybody queues with a plate; mama last
    SE.room("#E0A95C"); cam(56, .22, 1.5); d = P("dadu", -.62, -.55, 10); q = [P("ma", .12, -.2, -14), P("tumpa", .66, .2, -12), P("mama", 1.30, .55, -16)]; pl = []
    for x in q: o = SE.plate(.3); x.hold("L", o); o.location = (.13, -.02, .11); pl.append(o)
    b = T.at("লাইনে")
    def up(t):
        g = T.ez(t, b); d.pose(t, T.talk("dadu", t), "proud" if t < b else "happy", (.5, 0), L=(-.35, -.42, .95), R=(.62, -.42, 1.1+.35*g))
        for i, (x, md) in enumerate(zip(q, ("smile", "happy", "cry"))): x.pose(t+i*.3, 0, md, (-.8, 0), L=(-.36, -.52, 1.12+.03*math.sin(t*6+i)), R=(.2, -.46, 1.05), rotL=(.35, 0, 0), hop=.05*max(0, math.sin((t-i*.12)*8))*(t > b))
    return up, lambda t: d.bbox()+sum((x.bbox() for x in q), [])
def s7(T):   # CTA
    ST.burst("#1565C0", "#1E88E5"); cam(62, 0, 2.05, 2.4); u = P("tumpa", 0, 0, 0); g = SE.gur_pot(.8); g.location = (-.62, -.7, 0); g2 = SE.gur_pot(.8); g2.location = (.66, -.6, 0)
    def up(t): u.pose(t, T.talk("tumpa", t), "happy", (0, .1), L=(-.62, -.35, 1.5+.12*math.sin(t*7)), R=(.62, -.35, 1.5+.12*math.sin(t*7+1.5)), hop=.05*abs(math.sin(t*6)))
    return up, lambda t: u.bbox()
S_ = lambda text, at, **k: dict(k="stamp", text=text, at=at, **k)
SHOTS = [dict(lines=[0], build=s0, over=[S_("₹১০ও না!", "দাম", x=760, y=760, size=92, rot=6)]),
 dict(lines=[1], build=s1, over=[S_("ইঁদুর?!", "ইঁদুরের", x=360, y=560, color="#5E35B1")]),
 dict(lines=[2], build=s2, after=.4),
 dict(lines=[3], build=s3, zoom=.10, over=[dict(k="title", text="নলেন গুড়!", at="নলেন", y=300, size=150), S_("৫ হাঁড়ি!", "পাঁচ", y=1330, color="#B45309")]),
 dict(lines=[4], build=s4, over=[S_("এক চামচ!", "চামচ!", x=330, y=420, color="#7B3FC4")]),
 dict(lines=[5], build=s5, over=[dict(k="count", at=0, pre="₹", **{"from": 10}, to=500, dur=1.4, y=370)]),
 dict(lines=[6], build=s6, over=[S_("লাইনে দাঁড়া!", "লাইনে", y=430, color="#2E7D32")]),
 dict(lines=[7], build=s7, over=[dict(k="cta", at="কমেন্টে", items=["কমেন্টে লেখো", "লাইক", "ফলো"], y=190)])]
