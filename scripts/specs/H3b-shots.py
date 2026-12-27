"""H3b পিকনিকের গ্রুপ, পর্ব ২ in 3D (Mon 28 Dec): meat photo -> everybody is well again -> no meat, only the bill -> everybody left."""
from lib3d import *
import people as PP, sets as SE, studio as ST, subprocess
P = PP.Person
WHO = ["mama", "tumpa", "mama", "dadu", "mama", "tumpa", "mama", "dadu", "tumpa"]
SPEED = 1.06
HEAD = ["মাংসের ছবি দিতেই", "সবার জ্বর সেরে গেল!"]
def cam(lens=68, x=0, z=1.75, cz=2.9, f=2.): ST.camera((x, -9, cz), (x, 0, z), lens=lens, fstop=f)
def khunti(m):
    k = empty("kh"); m.hold("L", k); tube("s", [(0, 0, -.3), (0, 0, .7)], [.034, .03], PP.wood(), k, seg=20); tube("n", [(0, 0, .66), (0, 0, .86)], [.022, .02], PP.steel(), k, seg=16)
    grid("b", [[(x*(.105+.05*t), -.03*math.cos(x*1.4)-.05*t*t, .82+.4*t) for x in np.linspace(-1, 1, 14)] for t in np.linspace(0, 1, 14)], PP.steel(), k, wrap=False).modifiers.new("t", "SOLIDIFY").thickness = .014; return k
def chat(fn, rows, n="২৫"):
    import cartoon_reel as CR; CR.install_fonts(); O = "#263238"; b = f'<rect width="900" height="1600" fill="#CFC6B6"/><rect width="900" height="210" fill="#1E8E5A"/><circle cx="110" cy="110" r="66" fill="#FFD23F"/>'+CR.txt(110, 134, n, 74, O, None)+CR.txt(205, 136, "পিকনিক গ্রুপ", 92, "#fff", None, anchor="start"); y = 270
    for nm, c, tx, kind in rows:
        if kind == "msg": b += f'<rect x="40" y="{y}" width="820" height="290" rx="44" fill="#fff" stroke="#8D8576" stroke-width="6"/>'+CR.txt(90, y+95, nm, 84, c, None, anchor="start")+CR.txt(90, y+222, tx, 122, O, None, anchor="start"); y += 330
        else: b += f'<rect x="40" y="{y}" width="820" height="230" rx="60" fill="#FFD9D6" stroke="#E53935" stroke-width="8"/>'+CR.txt(450, y+152, f"{nm} {tx}", 108, "#C62828", None); y += 275
    open(fn+".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1600" viewBox="0 0 900 1600">{b}</svg>'); subprocess.run(["rsvg-convert", "-o", fn, fn+".svg"], check=True); return fn
def phones(rowsets, w, loc, rot):
    o = []
    for i, (r, n) in enumerate(rowsets): p = SE.phone(chat(f"/tmp/chat{i}_{abs(hash(str(r)))%9999}.png", r, n), w); p.location = loc; p.rotation_euler = rot; o.append(p)
    return o
def show(ps, i):
    for j, p in enumerate(ps):
        for c in p.children_recursive: c.hide_render = j != i
def plate(p, side, r=.33): o = SE.plate(r); p.hold(side, o); o.location = (.09, .02, .185); return o
def s0(T):   # three sick friends, thermometers in their mouths, already at the pot with plates
    fire = SE.picnic(plates=False); cam(57, .0, 1.66, 3.1); m = P("mama", .98, 1.72, -4, gripL=True); khunti(m); m.sc *= 1.08; m.root.scale = (m.sc,)*3; g = [P("mithu", -1.08, -.05, 24, shawl="#B8862B"), P("pintu", -.20, -.50, 16, shawl="#3E6FA8")]; bpy.data.objects["steam"].location.y = 2.0; th = []
    for q in g: plate(q, "R"); t_ = SE.thermometer(); t_.parent = q.hc; t_.location = (.03, -.40, q.mz); t_.scale = (1.7,)*3; th.append(t_)
    a = T.at("সেরে")
    def up(t):
        fire(t); e = T.talk("mama", t); m.pose(t, e, "happy", (-.5, -.2), L=(-.60, -.25, 1.80+.06*math.sin(t*9)), R=(.62, -.35, 1.80+.08*math.sin(t*7)), rotL=(0, .1*math.sin(t*9)-.1, 0), hop=.22)
        for i, q in enumerate(g):
            f = T.ez(t, a, .2); hp = abs(math.sin(t*9.5+i*1.4))*(1-.45*f); q.pose(t+i*.7, .75*f*(.6+.4*math.sin(t*15+i)), "sleepy" if t < a-.05 else "happy", (.55, .05*f), L=(-.42, -.42, 1.0+.75*f+.05*math.sin(t*12+i)), R=(.52, -.42, 1.12+.62*f+.04*math.sin(t*11+i)), rotR=(1.05, 0, 0), hop=.085*hp, lean=(.07 if i == 0 else -.05)*math.sin(t*9.5+i))
            u = max(0, t-a); th[i].location = (.03+(.5-i)*-1.1*u, -.40-1.1*u, q.mz+2.6*u-2.2*u*u); th[i].rotation_euler = (9*u, 6*u*(1-2*i), 0)
            for c in th[i].children_recursive: c.hide_render = u > .85
    return up, lambda t: m.bbox()+g[0].bbox()+g[1].bbox()+[(SE.SX-.3, .1, 0), (0, -.5, 3.3), (SE.SX+.9, .3, 1.5), (SE.SX+.9, 1.8, 3.3)]
def s1(T):   # the group chat: everybody is coming, the cat too
    ST.burst("#157F4F", "#1E9A62"); cam(68, 0, 1.62, 2.5); A = [("রাজু", "#1565C0", "আসছি!", "msg"), ("পিন্টু", "#AD1457", "আসছি ভাই!", "msg"), ("বেড়াল", "#E65100", "মিঁয়াও!", "msg")]; ps = phones([(A[:i], "২৫") for i in range(4)], 1.12, (-.52, .25, 1.72), (0, 0, .10)); u = P("tumpa", .66, .15, -10); c, h, tl, ar = SE.cat(); c.location = (.02, -.75, 0); c.scale = (1.15,)*3; pl = SE.plate(.24); pl.parent = c; pl.location = (0, -.42, .66); pl.rotation_euler = (1.0, 0, 0); t1, t2, t3 = T.at("রাজু"), T.at("পিন্টু"), T.at("বেড়ালও")
    def up(t):
        i = (t >= t1)+(t >= t2)+(t >= t3); show(ps, i); k = 1+.05*sum(math.exp(-((t-q-.05)/.07)**2) for q in (t1, t2, t3))
        for p in ps: p.scale = (k,)*3; p.rotation_euler = (0, .02*math.sin(t*4), .10)
        g = T.pop(t, t3, .35); c.scale = (max(.001, 1.15*g),)*3; c.location.z = .06*abs(math.sin(t*10)); h.rotation_euler = (0, .12*math.sin(t*8), 0); tl.rotation_euler = (0, .3*math.sin(t*9), 0); u.pose(t, T.talk("tumpa", t), "happy", (-.8, -.35*g), L=(-.44, -.44, 1.42+.05*math.sin(t*10)), R=(.45, -.4, 1.0), hop=.03*abs(math.sin(t*8)))
    return up, lambda t: u.bbox()+[(-1.2, -.2, .5), (.8, -1.1, 0), (.5, -1.1, 1.9), (-1.2, .1, 2.95)]
def s2(T):   # 25 guests with plates
    ST.burst("#F08A00", "#FFA726"); ST.camera((0, -12, 4.7), (0, .9, 1.45), lens=62, fstop=5); src = []
    for i, k in enumerate(("raju", "pintu", "mithu", "kaka")):
        p = P(k, 0, 0, 0); plate(p, "R" if i % 2 else "L", .30); p.pose(.4+i, .7, "happy", (0, .1), L=(-.52, -.38, 1.75 if not i % 2 else 1.05), R=(.52, -.38, 1.75 if i % 2 else 1.05), rotL=(1.05, 0, 0) if not i % 2 else None, rotR=(1.05, 0, 0) if i % 2 else None); src.append((p, SE.as_collection(p.root)))
    I = []
    for r in range(5):
        for c in range(5): x = (c-2)*.86+(.30 if r % 2 else -.12); I.append((SE.instance(src[(r*2+c*3+(r*c) % 3) % 4][1], (x, r*.98-1.5, .16*r), -.08*x, .93), rng.random()*6, r))
    def up(t):
        for o, ph, r in I: k = T.pop(t, .02+.05*(4-r), .28); o.scale = (max(.001, .93*k),)*3; o.location.z = .16*r+.13*abs(math.sin(t*9+ph))*k
        for i, (p, _) in enumerate(src): p.pose(t+i, .5+.4*math.sin(t*13+i*2), "happy", (.2*math.sin(t*3+i), .1), L=(-.52, -.38, 1.75+.06*math.sin(t*12) if not i % 2 else 1.05), R=(.52, -.38, 1.75+.06*math.sin(t*12+1) if i % 2 else 1.05), rotL=(1.05, 0, 0) if not i % 2 else None, rotR=(1.05, 0, 0) if i % 2 else None)
    return up, lambda t: [(-3.2, -1.6, 0), (3.2, 3, 0), (-3.2, 3, 4.4)]
def tipped(x, y): h = SE.handi(); h.rotation_euler = (1.28, 0, .35); h.location = (x, y, .80); h.scale = (.84,)*3; return h
def s3(T):   # dadu beside the empty pot, one bone left
    SE.picnic(stove=False, plates=False); cam(74, .05, 1.52); tipped(.72, .55); b0 = SE.bone(.9); b0.location = (.62, -.62, .10); b0.rotation_euler = (0, 1.4, .5); d = P("dadu", -.42, -.25, 6); b = SE.bone(1.25); d.hold("R", b); b.location = (.17, -.05, .05)
    def up(t): g = T.pop(t, .1, .35); d.pose(t+.5, T.talk("dadu", t), "proud", (.45*(t < .8), .0), L=(-.38, -.42, 1.02), R=(.42, -.46, 1.1+.52*g), rotR=(0, .25*math.sin(t*7), 0), head=(0, .05*math.sin(t*5), 0))
    return up, lambda t: d.bbox()
def s4(T):   # the bill
    SE.picnic(stove=False, plates=False); cam(78, 0, 1.78); tipped(1.05, 1.3); m = P("mama", -.10, -.15, 2); c = SE.card(SE.text_img("/tmp/bill.png", 700, 520, [("চাঁদা", 135, 170, "#1B1B1B"), ("₹৪০০", 350, 250, "#C4161C")], bg="#FFF6D8"), .86, .64); a, b = T.at("চাঁদা"), T.at("মাথাপিছু")
    def up(t): g = T.pop(t, a-.05); k = T.pop(t, b, .3); c.location = (.02, -.92, .55+.62*g); c.scale = ((1+.10*k*math.exp(-3*max(0, t-b))) if g > .02 else .001,)*3; c.rotation_euler = (-.10, .05*math.sin(t*6), 0); m.pose(t+.3, T.talk("mama", t), "worry" if t < a-.1 else "sly", (0, 0), L=(-.52, -.60+.18*(1-min(1, g)), .95+.25*g+.10*math.sin(t*6)*(1-min(1, g))), R=(.55, -.60+.18*(1-min(1, g)), .95+.25*g+.10*math.sin(t*6+2)*(1-min(1, g))), lean=.04*math.sin(t*5), head=(0, .08*g, 0))
    return up, lambda t: m.bbox()+[(-.6, -1, .2), (.6, -1, 1.7)]
def s5(T):   # left, left, left - the cat runs with its suitcase
    ST.burst("#A31621", "#C62828"); cam(68, 0, 1.62, 2.5); A = [("রাজু", "", "লেফট", "left"), ("পিন্টু", "", "লেফট", "left"), ("বেড়াল", "", "লেফট", "left")]; ps = phones([(A[:i], n) for i, n in enumerate(("২৫", "২৪", "২৩", "১"))], 1.12, (-.52, .25, 1.72), (0, 0, .10)); u = P("tumpa", .66, .15, -10); c, h, tl, ar = SE.cat(); s = SE.suitcase(); t1, t2, t3 = T.at("রাজু"), T.at("পিন্টু"), T.at("বেড়ালও")
    def up(t):
        i = (t >= t1)+(t >= t2)+(t >= t3); show(ps, i); sh = sum(math.exp(-max(0, t-q)*9)*(t >= q) for q in (t1, t2, t3))
        for p in ps: p.rotation_euler = (0, .10*sh*math.sin(t*60), .10); p.scale = (1+.05*sh,)*3
        x = -.95+1.75*max(0, t-t3+.05)/max(.5, T.dur-t3); vis = t >= t3-.05; c.location = (x, -.85, .09*abs(math.sin(t*13))); c.rotation_euler = (0, .10*math.sin(t*13), .75); c.scale = (1.1 if vis else .001,)*3; s.location = (x-.55, -.80, .02*abs(math.sin(t*20))); s.rotation_euler = (0, -.22+.06*math.sin(t*20), .15); s.scale = (1. if vis else .001,)*3; tl.rotation_euler = (0, .4*math.sin(t*14), 0); h.rotation_euler = (0, .08*math.sin(t*13), 0)
        u.pose(t, T.talk("tumpa", t), "happy", (-.8, -.5*vis), L=(-.44, -.44, 1.42+.06*math.sin(t*11)), R=(.40, -.45, 1.2), hop=.035*abs(math.sin(t*9)))
    return up, lambda t: u.bbox()+[(-1.5, -1.2, 0), (1.4, -1.2, 0), (0, -1.2, 1.9), (-1.2, .1, 2.95)]
def tears(m):
    W_ = PP.M("tear", "#BFE9FF", .02, coat=1., Transmission_Weight=.6, IOR=1.33); o = [ball("dr", (0, 0, 0), .042, W_, m.hc, s=(.8, .8, 1.3), seg=16) for _ in range(8)]
    def f(t, on=True):
        for i, d in enumerate(o): u = (t*1.7+i/8*2) % 1; q = 1 if i % 2 else -1; d.location = (q*(.19+.05*u), -.45-.10*u, .0-.62*u*u-.06*u); d.scale = ((1 if on else .001)*min(1, u*6+.2),)*3
    return f
def s6(T):   # alone in the field
    SE.picnic(stove=False, plates=False); cam(76, 0, 1.78); tipped(1.0, 1.4); m = P("mama", -.08, -.1, 0); tr = tears(m)
    def up(t): tr(t+.4); m.pose(t+.3, T.talk("mama", t), "cry", (.5*math.sin(t*3), .0), L=(-.46, -.42, 1.45+.05*math.sin(t*9)), R=(.46, -.42, 1.45+.05*math.sin(t*9+2)), head=(.03, .06*math.sin(t*6), 0), lean=.03*math.sin(t*6))
    return up, lambda t: m.bbox()
def s7(T):   # dadu jumps in: I am here! but no money
    SE.picnic(stove=False, plates=False); cam(72, 0, 1.75); m = P("mama", -.64, .05, 10); d = P("dadu", .34, -.30, 0); plate(d, "R", .36); tr = tears(m); a = T.at("চাঁদা")
    def up(t):
        j = T.pop(t, 0, .35); k = t >= a-.05; tr(t, not k and t < .5); d.pose(t+.6, T.talk("dadu", t), "happy" if not k else "proud", (-.35, .05), L=(-.44, -.42, 1.0+(.45*T.ez(t, a, .2))), R=(.62, -.40, 1.0+.32*j), rotR=(1.05, 0, 0), hop=.22*math.sin(math.pi*min(1, t/.4)) if t < .4 else 0, head=(0, 0, .28*math.sin((t-a)*13)*math.exp(-1.2*max(0, t-a)) if k else 0))
        m.pose(t+.2, 0, "cry" if t < .4 else "happy" if not k else "shock", (.6, 0), L=(-.52, -.35, 1.1+(.8*T.ez(t, .4, .2) if not k else .95)), R=(.40, -.45, 1.1+(.5*T.ez(t, .4, .2) if not k else .8)), lean=-.05*T.ez(t, a, .2))
    return up, lambda t: m.bbox()+d.bbox()
def s8(T):   # CTA with the cat
    ST.burst("#1565C0", "#1E88E5"); cam(70, 0, 1.98, 2.5); u = P("tumpa", .18, .05, 0); c, h, tl, ar = SE.cat(); c.location = (-.66, -.45, 0); s = SE.suitcase(); s.location = (.86, -.3, 0); s.rotation_euler = (0, 0, -.2)
    def up(t): c.location.z = .05*abs(math.sin(t*7)); h.rotation_euler = (0, .14*math.sin(t*5), .1); tl.rotation_euler = (0, .3*math.sin(t*6), 0); ar[1].rotation_euler = (.9+.35*math.sin(t*9), 0, 0); u.pose(t, T.talk("tumpa", t), "happy", (.15*math.sin(t*2), .05), L=(-.52, -.38, 1.55+.10*math.sin(t*7)), R=(.55, -.36, 1.6+.10*math.sin(t*7+1.5)), hop=.04*abs(math.sin(t*6)))
    return up, lambda t: u.bbox()+[(-1.2, -.9, 0), (-1.2, -.5, 1.7)]
S_ = lambda text, at, **k: dict(k="stamp", text=text, at=at, **k)
SHOTS = [dict(lines=[0], build=s0, over=[S_("জ্বর ০°!", "সেরে", x=790, y=430, size=104, rot=7, color="#2E7D32")], cap_y=1520),
 dict(lines=[1], build=s1, cap_y=1540),
 dict(lines=[2], build=s2, after=.35, cap_y=1620, over=[dict(k="count", at=0, **{"from": 0}, to=25, dur=.7, post=" জন!", y=330, size=200)]),
 dict(lines=[3], build=s3, after=.2, over=[S_("মাংস শেষ!", "শেষ", y=330, size=120)]),
 dict(lines=[4], build=s4, over=[S_("মাথাপিছু!", "মাথাপিছু", y=310, size=110, color="#6D3B22", rot=5)], cap_y=1560),
 dict(lines=[5], build=s5, cap_y=1560),
 dict(lines=[6], build=s6, over=[dict(k="count", at=0, **{"from": 25}, to=1, dur=.8, post=" জন", y=330, size=200, color="#FF5252")]),
 dict(lines=[7], build=s7, over=[S_("আমি আছি!", "আছি", y=330, size=120, color="#2E7D32", until="চাঁদা"), S_("চাঁদা? না!", "চাঁদা", y=330, size=116)]),
 dict(lines=[8], build=s8, over=[S_("গ্রুপে পাঠাও!", "পাঠাও", y=330, size=104, color="#1E8E5A", until="কমেন্টে"), dict(k="cta", at="কমেন্টে", items=["কমেন্টে নাম", "লাইক", "ফলো"], y=180, step=.5)])]
