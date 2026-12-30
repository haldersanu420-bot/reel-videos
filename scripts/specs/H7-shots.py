"""H7 "কাল থেকে!" (Thu 31 Dec): mama swears his New Year promises -> dadu: "seven years I've heard this" (7 mamas, 2020-2026, all
promising the same) -> mama "this time serious" with puffed cheeks -> ma: "then what's in your mouth?" -> "this year's last rasgulla!"
-> tumpa: "that's the eleventh last one!" (tower of 11 empty bowls, the cat licks one) -> CTA "send it to whoever says 'from tomorrow'".
Look v2: PBR + shadows + grade always; chosen extras = crowd (3, seven mamas), sparkle (7) on the reveal."""
from lib3d import *
import people as PP, sets as SE, studio as ST
P = PP.Person
WHO = ["mama", "dadu", "mama", "ma", "mama", "tumpa", "tumpa"]
SPEED = 1.0
HEAD = ["নতুন বছরের", "পুরনো প্রতিজ্ঞা!"]
def cam(lens=62, x=0, z=1.55, cz=2.9, f=2.): ST.camera((x, -9, cz), (x, 0, z), lens=lens*1.09, fstop=f)
def rasgulla(r=.075):
    return ball("rg", (0, 0, 0), r, PP.M("rasgulla", "#F4ECD6", .45, bump=.45, bscale=55, sss=.25, coat=.6), s=(1, 1, .92), seg=28)
def bowl(syrup=True):
    e = empty("bowl"); lathe("bw", [(.002, 0), (.09, 0), (.15, .03), (.18, .09), (.185, .105), (.17, .1), (.14, .035), (.002, .02)], PP.steel(), e, seg=48, n=40)
    if syrup: lathe("sy", [(.002, .03), (.15, .03), (.165, .07), (.002, .07)], PP.M("syrup", "#E9B866", .08, coat=1., Transmission_Weight=.4), e, seg=48, n=12, sm=False)
    return e
def yearcard(y):
    return SE.card(SE.text_img(f"/tmp/yr{y}.png", 460, 330, [(y, 120, 96, "#1B1B1B"), ("কাল থেকে!", 255, 92, "#C4161C")], bg="#FFF6D8", border="#C62828"), .62, .445)
def s0(T):   # frame 1: mama, hand on heart, swears it all - with the phone glowing in his other hand
    SE.room(); cam(76, 0, 1.82, 2.5); m = P("mama", 0, 0, 0)
    ph = SE.phone(SE.text_img("/tmp/reelscr.png", 360, 640, [("রিল", 170, 120, "#fff"), ("দেখছি", 330, 80, "#FFD23F"), ("৩ ঘণ্টা", 470, 70, "#fff")], bg="#283593", border=None), .3)
    a = T.at("মোবাইল")
    def up(t):
        g = T.pop(t, a-.1, .3)
        m.pose(t, T.talk("mama", t), "proud", (0, .15) if t < a else (-.4, -.1), L=(-.44, -.58, 1.0+.18*g), R=(.12, -.44, 1.32), head=(-.05, 0, 0), lean=.02*math.sin(t*4))
        ph.scale = (1+.25*g*math.exp(-3*max(0, t-a-.3)),)*3; ph.location = (-.46, -.6, 1.30+.18*g); ph.rotation_euler = (0, 0, .12)
    return up, lambda t: m.bbox()
def s1(T):   # BIG GAG (~4 s): seven mamas, 2020-2026, all swearing the same "from tomorrow"; dadu in front, deadpan
    ST.burst("#6A1B9A", "#8E24AA"); cam(44, 0, 1.55, 3.0, 4.)
    src = P("mama", 0, 0, 0); src.pose(1.0, 0, "proud", (0, .15), L=(-.5, -.3, .9), R=(.12, -.44, 1.32), head=(-.05, 0, 0)); col = SE.as_collection(src.root)
    I = []; C = []
    for i in range(7):
        x = -1.88+i*.555; y = 2.4+.25*(i % 2); I.append(SE.instance(col, (x, y, 0), -.08*x, .72)); c = yearcard(["২০২০", "২০২১", "২০২২", "২০২৩", "২০২৪", "২০২৫", "২০২৬"][i]); c.location = (x, y-.55, 2.45); c.scale = (.001,)*3; c.rotation_euler = (0, 0, 0); C.append(c)
    d = P("dadu", 1.26, -1.7, -28, scale=.86); ts = [.05+i*.2 for i in range(7)]
    def up(t):
        for j, (o, c) in enumerate(zip(I, C)):
            g = T.pop(t, ts[j], .3); c.scale = (max(.001, .88*g),)*3; c.rotation_euler = (0, .06*math.sin(t*4+j), 0); o.location.z = .03*abs(math.sin(t*5+j)); o.rotation_euler.y = .03*math.sin(t*3+j)
        d.pose(t, T.talk("dadu", t), "sly", (-.5, .2), L=(-.62, -.6, 1.25), R=(.45, -.45, 1.0), head=(0, 0, -.15))
    return up, lambda t: [(-3, -2, 0), (3, -2, 0), (-3, 3.2, 3.4), (3, 3.2, 3.4)]
def s2(T):   # mama, cheeks puffed, "serious this time"; ma narrows her eyes and points at his mouth
    SE.room(); cam(62, 0, 1.72, 2.7); m = P("mama", -.58, 0, 14); u = P("ma", .68, .1, -16); m.head.scale = (1.0, .92, .9); a = T.at("তাহলে")
    def up(t):
        g = T.ez(t, a, .3)
        m.pose(t, T.talk("mama", t)*.45, "angry" if t < a else "worry", (.3, .1), L=(-.5, -.3, .9), R=(.12, -.44, 1.32), head=(-.06, 0, 0), lean=-.03*g)
        u.pose(t, T.talk("ma", t), "sly" if t > a else "neutral", (-.6, .1), L=(-.3, -.45, 1.0), R=(.45-.25*g, -.6, 1.05+.4*g))
    return up, lambda t: m.bbox()+u.bbox()
def s3(T):   # close: mama shows "this year's last rasgulla" and pops it in; bowl of syrup in the other hand
    SE.room(); cam(76, 0, 1.78, 2.5); m = P("mama", 0, 0, 0); m.head.scale = (.98, .91, .9); r = rasgulla(.12)
    b = bowl(); m.hold("L", b); b.location = (0, -.08, -.02); b.rotation_euler = (0, 0, 0); a = T.at("রসগোল্লা"); e = T.dur-.15
    def up(t):
        g = T.ez(t, a+.35, .35)
        m.pose(t, T.talk("mama", t)*.6, "happy", (.2, .3) if t < a else (0, 0), L=(-.32, -.55, 1.05), R=(.34-.24*g, -.7-.05*g, 1.25+.3*g), head=(-.06+.08*g, 0, 0))
        r.hide_render = t > a+.68; r.scale = (1-.4*g,)*3; r.location = (.30-.24*g, -.86-.05*g, 1.40+.3*g)
    return up, lambda t: m.bbox()
def s4(T):   # BIG GAG 2: tower of 11 empty bowls next to mama, the cat licks one, tumpa deadpan
    ST.burst("#E65100", "#F57C00"); cam(56, 0, 1.5, 2.8, 3.); u = P("tumpa", -1.05, -.3, 16); m = P("mama", .95, .3, -16); m.head.scale = (.98, .91, .9)
    B = []
    for i in range(11): b = bowl(False); b.location = (.15, -.35, .002+i*.1); b.rotation_euler = (0, 0, .4*i); B.append(b)
    cat_, h, tl, ar = SE.cat(hat=True); cat_.location = (-.25, -.9, 0); cat_.scale = (.75,)*3; cb = bowl(False); cb.location = (-.05, -1.3, .002); cb.rotation_euler = (.35, 0, 0)
    a = T.at("এগারো"); ts = [a-.35+i*.06 for i in range(11)]
    def up(t):
        for j, b in enumerate(B): g = T.pop(t, ts[j], .25); b.scale = (max(.001, g),)*3; b.location.x = .15+.012*math.sin(t*3+j)*min(1, j/4)
        h.rotation_euler = (.35+.08*math.sin(t*7), 0, .15)
        u.pose(t, T.talk("tumpa", t), "sly", (.6, 0), L=(-.3, -.45, .95), R=(.62, -.55, 1.2))
        m.pose(t, 0, "shock" if t > a else "worry", (-.5, -.2), L=(-.45, -.5, 1.05), R=(.45, -.4, 1.0), hop=.05*max(0, math.sin((t-a)*9))*(a < t < a+.35))
    return up, lambda t: u.bbox()+m.bbox()+[(-.6, -1.6, 0), (.6, -1.6, 1.4)]
def s5(T):   # CTA: tumpa laughs and points at the viewer
    ST.burst("#1565C0", "#1E88E5"); cam(64, 0, 1.85, 2.6); u = P("tumpa", 0, 0, 0); b = T.at("কমেন্ট")
    def up(t):
        u.pose(t, T.talk("tumpa", t), "happy", (0, .05), L=(-.45, -.3, .95), R=(.32, -.85, 1.32+.03*math.sin(t*7)) if t < b else (.4, -.4, 1.0), hop=.04*abs(math.sin(t*6)))
    return up, lambda t: u.bbox()
S_ = lambda text, at, **k: dict(k="stamp", text=text, at=at, **k)
SHOTS = [dict(lines=[0], build=s0, zoom=.06, over=[S_("ভোরে দৌড় ✓", "দৌড়", x=300, y=560, size=70, rot=-5, color="#2E7D32"), S_("মিষ্টি বন্ধ ✓", "মিষ্টি", x=760, y=700, size=70, rot=5, color="#2E7D32"), S_("মোবাইল কম ✓", "মোবাইল", x=330, y=860, size=70, rot=-4, color="#2E7D32")], cap_y=1560),
 dict(lines=[1], build=s1, after=.2, fx=["sparkle"], over=[dict(k="count", at="সাত", **{"from": 1}, to=7, dur=.9, post=" বছর!", y=300, size=170)], cap_y=1640),
 dict(lines=[2, 3], build=s2, over=[S_("এবার সিরিয়াস!", "সিরিয়াস", x=340, y=520, size=80, rot=-6, color="#1565C0"), S_("মুখে ওটা কী?", "মুখে", x=740, y=700, size=78, rot=6, color="#C2185B")], cap_y=1560),
 dict(lines=[4], build=s3, after=.3, over=[S_("শেষ রসগোল্লা!", "রসগোল্লা", y=420, size=92, color="#C4161C")], cap_y=1580),
 dict(lines=[5], build=s4, after=.2, fx=["sparkle"], over=[dict(k="count", at="এগারো", **{"from": 1}, to=11, dur=.8, post=" নম্বর শেষ!", y=300, size=150)], cap_y=1640),
 dict(lines=[6], build=s5, over=[S_("তাকে পাঠাও!", "পাঠাও", y=300, size=112, color="#1E8E5A", until="কমেন্ট"), dict(k="cta", at="কমেন্ট", items=["কমেন্ট", "লাইক", "ফলো"], y=200, step=.4)], cap_y=1580)]
