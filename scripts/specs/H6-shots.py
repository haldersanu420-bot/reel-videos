"""H6 ৩১-এর অনুমতি (Wed 30 Dec): tumpa asks ma, ma says ask baba, baba says ask ma -> ping-pong while the calendar flies 30 -> 2 Jan,
friends asleep at the night door (crowd + string lights), baba finally says yes, dadu: "it is the 2nd of January".
Look v2: PBR + shadows + grade always; chosen extras = crowd (3), lamps (6) on the night door, sparkle (7) on the ping-pong."""
from lib3d import *
import people as PP, sets as SE, studio as ST
P = PP.Person
WHO = ["tumpa", "ma", "tumpa", "baba", "tumpa", "bablu", "baba", "dadu", "tumpa"]
SPEED = 1.12
HEAD = ["৩১-এ বেরোব?", "অনুমতি চাই!"]
def cam(lens=62, x=0, z=1.55, cz=2.9, f=2.): ST.camera((x, -9, cz), (x, 0, z), lens=lens*1.09, fstop=f)
def cal(txt, sub="ডিসেম্বর", w=.62):
    return SE.card(SE.text_img(f"/tmp/cal{abs(hash(txt+sub))}.png", 420, 520, [(sub, 80, 62, "#fff"), (txt, 320, 250, "#B71C1C")], bg="#FFF6E0", border="#C62828"), w, w*520/420)
def calhdr(c, w=.62):   # red top strip of the calendar page
    cube("ch", (0, -.004, w*520/420/2-.075), (w, .01, .13), PP.M("calred", "#C62828", .6), c, bev=.003)
def paper(w=1.05, h=.72):
    im = SE.text_img("/tmp/news.png", 700, 480, [("খবর", 90, 96, "#111"), ("নতুন বছরে", 230, 64, "#333"), ("কী কী হবে?", 320, 64, "#333"), ("—— —— ——", 410, 50, "#777")], bg="#EDE6D3", border=None)
    return SE.card(im, w, h)
def web(p):   # cobweb on tumpa's head: thin grey threads
    e = empty("web", (0, 0, 0), p.hc); Wm = PP.M("web", "#E8E8E8", .4, Transmission_Weight=.3); c = (0, -.05, .34)
    for i in range(9):
        a = i/9*6.283; tube("w", [c, (c[0]+.32*math.cos(a), c[1]-.12, c[2]+.24*math.sin(a))], [.006, .006], Wm, e, seg=5, n=4)
    for r in (.11, .2, .29): tube("wr", [(c[0]+r*math.cos(a), c[1]-.12*r/.32, c[2]+r*.75*math.sin(a)) for a in np.linspace(0, 6.283, 30)], [.005, .005], Wm, e, seg=5, n=60)
    return e
def bag():
    s = SE.suitcase(); s.scale = (.8,)*3; return s
def s0(T):   # frame 1: tumpa begs with folded hands in the middle, ma and baba point at each other
    SE.room(); cam(52, 0, 1.45, 3.0); c = cal("৩০"); calhdr(c); c.location = (-.05, 1.9, 2.55); c.rotation_euler = (0, 0, 0)
    m = P("ma", -1.12, .2, 16); u = P("tumpa", 0, -.25, 0); b = P("baba", 1.12, .2, -16); n = paper(.95, .66); n.parent = b.root; n.location = (.15, -.62, 1.35); n.rotation_euler = (-.1, 0, 0); a = T.at("বাবাকে")
    def up(t):
        g = T.ez(t, a-.1, .2); u.pose(t, T.talk("tumpa", t), "worry", (-.6 if t < a else .5, .2), L=(-.06, -.55, 1.38+.05*math.sin(t*9)), R=(.06, -.55, 1.38+.05*math.sin(t*9)), hop=.04*abs(math.sin(t*7)), head=(0, .08*math.sin(t*5), 0))
        m.pose(t, T.talk("ma", t), "angry" if t > a else "neutral", (.6, 0), L=(-.3, -.45, 1.0), R=(.62, -.45, 1.2+.42*g))
        b.pose(t, 0, "neutral", (-.6, .2), L=(-.80, -.48, 1.55*g+1.05*(1-g)), R=(.38, -.5, 1.38), lean=-.03*g)
    return up, lambda t: m.bbox()+u.bbox()+b.bbox()
def s1(T):   # baba hidden behind the newspaper, only his eyes over it; tumpa at the left edge
    SE.room(); cam(72, .25, 1.75, 2.6); b = P("baba", .55, 0, -8); n = paper(); n.parent = b.root; n.location = (0, -.72, 1.81); n.rotation_euler = (-.08, 0, 0); n.scale = (1.15, 1, 1.05); u = P("tumpa", -.78, -.1, 22); a = T.at("মাকে")
    def up(t):
        g = T.pop(t, a-.05, .25); n.location.z = 1.81+.10*g*math.exp(-4*max(0, t-a)); n.rotation_euler = (-.08, .04*math.sin(t*6), 0)
        b.pose(t, T.talk("baba", t), "neutral", (-.7, .3), L=(-.55, -.66, 1.84), R=(.55, -.66, 1.84), head=(0, 0, -.1))
        u.pose(t, T.talk("tumpa", t), "worry", (.6, .2), L=(-.06, -.55, 1.38), R=(.06, -.55, 1.38), hop=.04*abs(math.sin(t*7)))
    return up, lambda t: b.bbox()+u.bbox()
def s2(T):   # PING-PONG: tumpa bounces between ma and baba, calendar pages fly 30 -> 31 -> 1 -> 2
    ST.burst("#6A1B9A", "#8E24AA"); cam(50, 0, 1.6, 3.0); m = P("ma", -1.5, .35, 22); b = P("baba", 1.5, .35, -22); u = P("tumpa", 0, -.3, 0)
    C = [cal("৩০"), cal("৩১"), cal("১", "জানুয়ারি"), cal("২", "জানুয়ারি")]; [calhdr(c) for c in C]; W = [x for s in T.S for x in s["words"]]; ts = [q["s"]-T.t0 for q in W]
    def up(t):
        k = sum(1 for q in ts if q-.1 <= t)-1; i = max(0, k); tg = [-.6, .6, -.6, .6]; pv = 0 if k <= 0 else tg[k-1]; q = T.ez(t, ts[i]-.1, .22) if k >= 0 else 0; x = pv+((tg[k] if k >= 0 else 0)-pv)*q
        u.pose(t, T.talk("tumpa", t), "cry" if k >= 2 else "worry", (-1 if x < 0 else 1, .1), x=x, hop=.45*abs(math.sin(q*math.pi)), L=(-.55, -.4, 1.75+.15*math.sin(t*14)), R=(.55, -.4, 1.75+.15*math.sin(t*14+1)), lean=.15*(1 if x > 0 else -1)*math.sin(q*math.pi))
        m.pose(t, 0, "angry", (.6, 0), L=(-.3, -.45, 1.0), R=(.62, -.45, 1.62)); b.pose(t, 0, "angry", (-.6, 0), L=(-.62, -.45, 1.62), R=(.3, -.45, 1.0))
        for j, c in enumerate(C):
            if j < i: f = t-ts[j+1] if j+1 < len(ts) else 0; c.location = (0+.9*f*(1 if j % 2 else -1), -.6, 3.15+2.2*f); c.rotation_euler = (.8*f, 3*f, 4*f)
            elif j == i: c.location = (0, -.6, 3.15); c.rotation_euler = (0, .06*math.sin(t*9), 0)
            else: c.location = (0, -.55, -9)
    return up, lambda t: m.bbox()+b.bbox()+u.bbox()+[(-1.6, -.6, 2.3), (1.6, -.6, 2.3), (-1.6, -.6, 5.5), (1.6, -.6, 5.5)]
def s3(T):   # night door: 25 friends asleep with bags, the cat too, party lights over the door; bablu shouts
    SE.uthon(); ST.camera((-.1, -9.5, 2.6), (.3, 1.6, 1.45), lens=52, fstop=4); up_l = SE.string_lights((-1.6, 2.9, 2.9), (2.3, 2.9, 2.8), n=16); src = []
    for k in ("raju", "pintu", "mithu", "kaka"):
        p = P(k, 0, 0, 0); s = bag(); s.parent = p.root; s.location = (.55, -.2, 0); p.pose(1.3, 0, "sleepy", (0, -.5), L=(-.3, -.42, .95), R=(.5, -.3, .82), head=(.35, .25, 0)); src.append(SE.as_collection(p.root))
    I = []
    for i in range(24): r, c = divmod(i, 6); I.append(SE.instance(src[(i+r) % 4], (-1.55+c*.72+.3*(r % 2), 2.3-r*.0+r*.9, 0), -.15+.3*((i*7) % 3-1), .82))
    cat_, h, tl, ar = SE.cat(hat=True); cat_.location = (1.55, .9, 0); cat_.scale = (.95,)*3; cs = bag(); cs.location = (1.95, .85, 0); cs.scale = (.5,)*3
    bl = P("bablu", -.75, -1.2, 18); D = [SE.diya(x, .2, 0, 1.6, 12) for x in (-1.2, -.2, .8, 1.9)]; a = T.at("ঘুমিয়ে")
    def up(t):
        up_l(t); [q(t) for q in D]; g = T.ez(t, a-.1, .3)
        for j, o in enumerate(I): o.rotation_euler.y = .05*math.sin(t*1.7+j); o.location.z = .02*abs(math.sin(t*1.5+j*.7))
        h.rotation_euler = (.35, 0, .2+.05*math.sin(t*1.5))
        bl.pose(t, T.talk("bablu", t), "shock" if t < a else "happy", (.7, .1), L=(-.4, -.45, 1.1), R=(.7, -.3, 1.6+.08*math.sin(t*9)), hop=.04*abs(math.sin(t*8)))
    return up, lambda t: [(-3.2, -2.0, 0), (3.2, -2.0, 0), (-3.2, 5.5, 4.2), (3.2, 5.5, 4.2)]
def s4(T):   # baba lowers the paper at last, proud and generous
    SE.room(); cam(72, 0, 1.75, 2.6); b = P("baba", 0, 0, 0); n = paper(); n.parent = b.root; a = T.at("অনুমতি")
    def up(t):
        g = T.ez(t, 0, .35); n.location = (0, -.72, 1.58-.75*g); n.rotation_euler = (-.08-.9*g, 0, 0)
        b.pose(t, T.talk("baba", t), "proud", (0, .1), L=(-.5, -.66, 1.6-.72*g), R=(.5, -.66, 1.6-.72*g) if t < a else (.55, -.5, 1.62+.05*math.sin(t*8)), head=(-.06, 0, 0), lean=.03*math.sin(t*4))
    return up, lambda t: b.bbox()
def s5(T):   # dadu points at the calendar: 2 January. Tumpa with a cobweb in her hair.
    SE.room(); cam(60, .1, 1.85, 3.1); c = cal("২", "জানুয়ারি", .58); calhdr(c, .58); c.location = (-.13, 1.88, 2.62); d = P("dadu", .95, .1, -18); u = P("tumpa", -.75, -.15, 14); web(u); a = T.at("দোসরা")
    def up(t):
        g = T.ez(t, a-.15, .3); c.scale = (1+.15*T.pop(t, a-.1)*math.exp(-3*max(0, t-a)),)*3
        d.pose(t, T.talk("dadu", t), "sly", (-.3, .4), L=(-.6, -.42, 1.3+.55*g), R=(.4, -.45, 1.0))
        u.pose(t, 0, "shock" if t > a else "worry", (.3, .4 if t < a else 0), L=(-.3, -.5, 1.0), R=(.3, -.5, 1.0), hop=.08*max(0, math.sin((t-a)*8))*(a < t < a+.4))
    return up, lambda t: d.bbox()+u.bbox()+[(-.4, 1.85, 1.9), (.7, 1.85, 3.1)]
def s6(T):   # CTA: tumpa cries with the cobweb, then laughs and points
    ST.burst("#1565C0", "#1E88E5"); cam(64, 0, 1.85, 2.6); u = P("tumpa", 0, 0, 0); web(u); b = T.at("কমেন্ট")
    def up(t):
        u.pose(t, T.talk("tumpa", t), "cry" if t < b else "happy", (0, .05), L=(-.45, -.55, 1.55+.06*math.sin(t*9)) if t < b else (-.6, -.4, 1.2), R=(.45, -.55, 1.55+.06*math.sin(t*9+1)) if t < b else (.5, -.55, 1.6+.08*math.sin(t*7)), hop=.04*abs(math.sin(t*6)))
    return up, lambda t: u.bbox()
S_ = lambda text, at, **k: dict(k="stamp", text=text, at=at, **k)
SHOTS = [dict(lines=[0, 1], build=s0, zoom=.07, over=[S_("বাবাকে বল!", "বাবাকে", x=330, y=560, size=84, rot=-6, color="#C2185B")], cap_y=1480),
 dict(lines=[2, 3], build=s1, over=[S_("মাকে বল!", "মাকে", x=720, y=520, size=84, rot=6, color="#1565C0")], cap_y=1560),
 dict(lines=[4], build=s2, after=.25, fx=["sparkle"], over=[dict(k="title", text="পিংপং!", at=.05, y=300, size=150)], cap_y=1640),
 dict(lines=[5], build=s3, after=.15, grade="night", shadows=dict(night=True, fill=.9), over=[dict(k="count", at="বন্ধুরা", **{"from": 1}, to=25, dur=.8, post=" জন!", y=330, size=180)], cap_y=1600),
 dict(lines=[6], build=s4, over=[S_("অনুমতি দিলাম!", "অনুমতি", y=420, size=88, color="#2E7D32")], cap_y=1560),
 dict(lines=[7], build=s5, after=.25, over=[S_("২ জানুয়ারি!", "দোসরা", x=560, y=380, size=100, rot=-5)], cap_y=1580),
 dict(lines=[8], build=s6, over=[S_("তাকে পাঠাও!", "তাকে", y=300, size=112, color="#1E8E5A", until="কমেন্ট"), dict(k="cta", at="কমেন্ট", items=["কমেন্ট", "লাইক", "ফলো"], y=200, step=.4)], cap_y=1580)]
