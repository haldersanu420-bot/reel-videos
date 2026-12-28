"""Look v2 (owner, 28 Dec 2026 22:09): the "8 keywords". Runs by itself on every 3D reel; reel3d.py calls it.
  after build : pbr()     worn, uneven, real surfaces on every material (2 PBR)
                shadows() one strong key light, less fill, window-bar light on the wall (4 shadows)
  in join     : grade()   bloom + film colour on the picture, BEFORE the text goes on (8 bloom + colour)
                fx_svg()  dust / mist / embers / sparkle in front of the picture, no extra render time (7 particles)
In a shots file, per shot (all optional): grade="day|warm|night|gag"  bloom=.0-.8  fx=["dust", "mist", "embers", "sparkle"]  shadows=dict(night=True)  look=False (old look for that shot)."""
import math, random

# ---------------------------------------------------------------- 2. PBR
KIND = [(("steel", "brass", "cop", "pot", "iron"), "metal"), (("cloth", "kn", "cuff", "org", "pallu", "pant", "saree"), "fabric"), (("wall", "mud", "clay"), "wall"), (("floor",), "floor"), (("wood", "rust", "terra", "brick", "bark", "lea"), "worn"), (("burst",), "paper")]
SKIP = ("skin", "eye", "teeth", "nail", "lash", "pic", "sky", "fire", "steam", "glow", "strand", "sheen", "gur", "curry", "leaf", "blade", "water", "bulb", "flame", "ceye", "psc")
def kind(name):
    n = name.lower()
    if any(n.startswith(k) for k in SKIP): return None
    for ks, v in KIND:
        if any(n.startswith(k) for k in ks): return v
    return "other"
def pbr():
    """adds dirt in the hollows, rubbed light edges, uneven shine and fine relief on top of what a material already has"""
    import bpy
    for m in list(bpy.data.materials):
        if not m.use_nodes or m.get("v2"): continue
        k = kind(m.name); b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if not k or not b: continue
        m["v2"] = 1; t = m.node_tree; N, L = t.nodes, t.links
        def mth(op, a, c=None, clamp=True):
            n = N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
            for i, v in enumerate((a, c)):
                if v is None: continue
                if hasattr(v, "node"): L.new(v, n.inputs[i])
                else: n.inputs[i].default_value = v
            return n.outputs[0]
        co = N.new("ShaderNodeTexCoord").outputs["Object"]
        def noise(sc, det=5, dist=0., stretch=None):
            n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = sc; n.inputs["Detail"].default_value = det; n.inputs["Distortion"].default_value = dist; v = co
            if stretch: mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = stretch; L.new(co, mp.inputs[0]); v = mp.outputs[0]
            L.new(v, n.inputs["Vector"]); return n.outputs[0]
        def src(sock): return sock.links[0].from_socket if sock.is_linked else None
        def mult(col_sock, f, col, mode="MULTIPLY"):
            n = N.new("ShaderNodeMix"); n.data_type = "RGBA"; n.blend_type = mode; L.new(f, n.inputs[0]); s = src(col_sock)
            if s: L.new(s, n.inputs[6])
            else: n.inputs[6].default_value = col_sock.default_value
            n.inputs[7].default_value = col; L.new(n.outputs[2], col_sock)
        def relief(h, strength, dist):
            n = N.new("ShaderNodeBump"); n.inputs["Strength"].default_value = strength; n.inputs["Distance"].default_value = dist; L.new(h, n.inputs["Height"]); s = src(b.inputs["Normal"])
            if s: L.new(s, n.inputs["Normal"])
            L.new(n.outputs[0], b.inputs["Normal"])
        def rough(h, amount):
            s = b.inputs["Roughness"]; o = src(s); a = mth("MULTIPLY", mth("SUBTRACT", h, .5, False), amount, False)
            n = N.new("ShaderNodeMath"); n.operation = "ADD"; n.use_clamp = True; L.new(a, n.inputs[0])
            if o: L.new(o, n.inputs[1])
            else: n.inputs[1].default_value = s.default_value
            L.new(n.outputs[0], s)
        pt = N.new("ShaderNodeNewGeometry").outputs["Pointiness"]
        hollow = mth("MULTIPLY", mth("SUBTRACT", .492, pt), 9.); edge = mth("MULTIPLY", mth("SUBTRACT", pt, .53), 9.)
        blot = mth("MULTIPLY", mth("SUBTRACT", noise(2.3, 6, .6), .46), 3.2)
        c = b.inputs["Base Color"]
        if k == "metal":
            smudge = noise(7, 6, 1.2); rough(smudge, .30); mult(c, mth("MULTIPLY", blot, .30), (.60, .55, .50, 1)); mult(c, hollow, (.35, .30, .26, 1)); relief(noise(60, 3, 0, (1, 1, 14)), .05, .004)
        elif k == "fabric":
            mult(c, mth("MULTIPLY", hollow, .75), (.42, .38, .42, 1)); mult(c, mth("MULTIPLY", blot, .14), (.80, .76, .74, 1)); relief(noise(210, 2), .16, .004)
        elif k == "wall":   # patched lime plaster, damp stains, hairline cracks
            st = mth("MULTIPLY", mth("SUBTRACT", noise(.9, 8, .8), .50), 4.5); mult(c, mth("MULTIPLY", st, .42), (.66, .57, .46, 1)); drip = mth("MULTIPLY", mth("SUBTRACT", noise(2.2, 6, .3, (3.4, 1, .32)), .56), 4.); mult(c, mth("MULTIPLY", drip, .30), (.50, .44, .38, 1))
            v = N.new("ShaderNodeTexVoronoi"); v.feature = "DISTANCE_TO_EDGE"; v.inputs["Scale"].default_value = .85; w = N.new("ShaderNodeVectorMath"); w.operation = "ADD"; L.new(co, w.inputs[0]); nn = N.new("ShaderNodeTexNoise"); nn.inputs["Scale"].default_value = 2.2; nn.inputs["Detail"].default_value = 6; L.new(co, nn.inputs["Vector"]); L.new(nn.outputs[1], w.inputs[1]); L.new(w.outputs[0], v.inputs["Vector"])
            cr = mth("MULTIPLY", mth("LESS_THAN", v.outputs[0], .0055), mth("GREATER_THAN", noise(1.1, 2), .52)); mult(c, mth("MULTIPLY", cr, .7), (.35, .28, .22, 1)); relief(noise(13, 9, .3), .34, .03); rough(noise(5), .2)
        elif k == "floor":
            sc = noise(5, 8, 1.4); rough(sc, .42); mult(c, mth("MULTIPLY", blot, .45), (.58, .52, .50, 1)); relief(noise(26, 8), .10, .008)
        elif k == "worn":
            mult(c, mth("MULTIPLY", hollow, .9), (.26, .20, .17, 1)); mult(c, mth("MULTIPLY", edge, .55), (.92, .80, .62, 1), "MIX"); mult(c, mth("MULTIPLY", blot, .35), (.55, .48, .42, 1)); rough(noise(9, 6), .3); relief(noise(48, 7), .22, .010)
        elif k == "paper": mult(c, mth("MULTIPLY", blot, .16), (.72, .70, .70, 1)); relief(noise(90, 5), .10, .006)
        else: mult(c, mth("MULTIPLY", hollow, .55), (.45, .40, .38, 1)); rough(noise(11, 5), .22); relief(noise(80, 5), .07, .005)

# ---------------------------------------------------------------- 4. shadows
KEY = []   # the key light's place: studio.render_shot uses it so that moving shadows are rendered too
def shadows(key=1.12, fill=.62, sharp=.38, world=None, night=False):
    """the strongest lamp becomes a real key light (stronger, smaller = clearer shadow), the others step back; a room also gets sun through window bars"""
    import bpy; from mathutils import Vector; KEY.clear(); S = bpy.context.scene
    L = [o for o in S.objects if o.type == "LIGHT" and o.data.type in ("AREA", "SUN")]; room = any(m.name.startswith("wall") for m in bpy.data.materials)
    if not L: return
    suns = [o for o in L if o.data.type == "SUN"]; k = suns[0] if suns else max(L, key=lambda o: o.data.energy)
    for o in L:
        d = o.data
        if o is k:
            d.energy *= key if d.type == "AREA" else 1.18
            if d.type == "AREA": d.size *= sharp; KEY.append(tuple(o.location))
            else: q = o.matrix_basis.to_quaternion() @ Vector((0, 0, 1)); KEY.append(tuple(q*60))
        else: d.energy *= (fill if not suns else 1.25) if o.location.y < 1 else .9   # the rim light behind stays: it cuts the hair out of the background
    bg = next((n for n in S.world.node_tree.nodes if n.type == "BACKGROUND"), None) if S.world else None
    if bg: bg.inputs[1].default_value *= world if world is not None else (.38 if room else .80)   # the sky filled every shadow from the front: flat faces
    if night:   # moonlight: lamps, diyas and string lights do the rest
        for o in L: o.data.energy *= .16 if o is k else .10; o.data.color = (.55, .70, 1)
        if bg: bg.inputs[1].default_value = .06
        l = bpy.data.lights.new("face", "AREA"); l.energy = 62; l.size = 1.6; l.color = (1, .80, .58); f = bpy.data.objects.new("face", l); f.location = (.9, -5.2, 3.1); f.rotation_euler = (Vector((0, 0, 2.0))-f.location).to_track_quat("-Z", "Y").to_euler(); f.visible_glossy = False; S.collection.objects.link(f)   # warm lamp glow: faces must read on a phone
    elif room: gobo()
def gobo():
    """late sun through a barred window, out of the picture: slanting bright panes on the wall"""
    import bpy; from mathutils import Vector; S = bpy.context.scene; src, tgt = Vector((5.2, -4.2, 5.6)), Vector((-.12, 2, 2.72)); d = (tgt-src).normalized()
    l = bpy.data.lights.new("gobo", "SPOT"); l.energy = 2600; l.color = (1, .74, .40); l.spot_size = .62; l.spot_blend = .15; l.shadow_soft_size = .009; o = bpy.data.objects.new("gobo", l); o.location = src; o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(o)
    me = bpy.data.meshes.new("gb"); V, F = [], []
    def q(x0, y0, x1, y1): i = len(V); V.extend([(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)]); F.append((i, i+1, i+2, i+3))
    a, b = .17, .25; q(-3, -3, -a, 3); q(a, -3, 3, 3); q(-a, -3, a, -b); q(-a, b, a, 3); q(-a, -.010, a, .010); [q(x-.008, -b, x+.008, b) for x in (-.102, -.034, .034, .102)]
    me.from_pydata(V, [], F); g = bpy.data.objects.new("gb", me); g.location = src+d*2.6; g.rotation_euler = d.to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(g)
    for a_ in ("visible_camera", "visible_diffuse", "visible_glossy", "visible_transmission"): setattr(g, a_, False)
def shadow_points(P, wall=2., floor=0.):
    """where the shadows of the moving points fall on wall and floor (so the moving window covers them, no seams)"""
    out = []
    for kx, ky, kz in KEY:
        for x, y, z in P:
            dx, dy, dz = x-kx, y-ky, z-kz; hit = []
            if dz < -1e-3: hit.append((floor-kz)/dz)
            if dy > 1e-3: hit.append((wall-ky)/dy)
            hit = [u for u in hit if u >= 1]
            if hit: u = min(hit); out.append((kx+dx*u, ky+dy*u, kz+dz*u))
    return out

# ---------------------------------------------------------------- 8. bloom + colour (works on finished pictures; ~0.15 s each)
LOOKS = {  #        exposure, contrast, saturation, shadow tint (b, g, r), light tint (b, g, r), bloom, vignette
 "day":   (1.02, .24, 1.10, (1.05, 1.00, .97), (.95, 1.00, 1.03), .26, .16),
 "warm":  (.98, .30, 1.10, (1.07, 1.00, .95), (.93, .975, 1.03), .36, .26),
 "night": (.98,  .32, 1.08, (1.16, 1.02, .90), (.86, .99, 1.07), .60, .32),
 "gag":   (1.02, .20, 1.08, (1.02, 1.00, .99), (.97, 1.00, 1.02), .20, .12)}
_lut = {}
def grade(im, name="warm", bloom=None):
    import cv2, numpy as np; ex, con, sat, st, lt, bl, vg = LOOKS[name]; bl = bl if bloom is None else bloom; h, w = im.shape[:2]
    if bl:   # only what is really bright glows: lamps, flames, shiny edges
        s = cv2.resize(im, (w//4, h//4), interpolation=cv2.INTER_AREA); mx = s.max(2); m = cv2.LUT(mx, np.clip((np.arange(256)-212)/40., 0, 1).astype(np.float32))[..., None]; g = s*m
        G = .50*cv2.GaussianBlur(g, (0, 0), w/360)+.32*cv2.GaussianBlur(g, (0, 0), w/110)+.30*cv2.GaussianBlur(g, (0, 0), w/36); G = np.clip(G*np.array([.80, .95, 1.06], np.float32)*bl*1.5, 0, 255).astype(np.uint8); G = cv2.resize(G, (w, h), interpolation=cv2.INTER_LINEAR)
        im = cv2.add(im, cv2.multiply(cv2.bitwise_not(im), G, scale=1/255.))   # screen
    if name not in _lut:
        x = np.clip(np.arange(256)/255.*ex, 0, 1); y = x+(x*x*(3-2*x)-x)*con*1.5; T = np.zeros((1, 256, 3), np.uint8)
        for c in range(3): T[0, :, c] = np.clip(y*(st[c]*(1-x)+lt[c]*x)*255+.5, 0, 255)
        yy, xx = np.mgrid[0:h, 0:w]; r = np.sqrt(((xx-w/2)/(w*.72))**2+((yy-h*.46)/(h*.66))**2); _lut[name] = T, cv2.merge([((1-vg*np.clip(r-.45, 0, 1)**1.5*2)*255).clip(0, 255).astype(np.uint8)]*3)
    T, V = _lut[name]; im = cv2.LUT(im, T); g = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); im = cv2.addWeighted(im, sat, g, 1-sat, 0)
    return cv2.multiply(im, V, scale=1/255.) if V.shape == im.shape else im
def grade_frames(src, dst, ids, name, bloom):
    import cv2, os; from concurrent.futures import ThreadPoolExecutor; os.makedirs(dst, exist_ok=True); grade(cv2.imread(f"{src}/{ids[0]:04d}.png"), name, bloom)
    def f(i): im = cv2.imread(f"{src}/{i:04d}.png"); cv2.imwrite(f"{dst}/{i:04d}.png", im if name == "off" else grade(im, name, bloom), [cv2.IMWRITE_PNG_COMPRESSION, 1])
    with ThreadPoolExecutor(2) as p: list(p.map(f, ids))

# ---------------------------------------------------------------- 7. particles, drawn as SVG under the text at 30 fps
def fx_svg(kinds, t, seed=1):
    if not kinds: return ""
    b = '<defs>'+"".join(f'<radialGradient id="fx{n}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset=".45" stop-color="{c}" stop-opacity="{o*.45}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>' for n, c, o in (("d", "#FFF0CC", .75), ("e", "#FFB347", 1), ("m", "#F4F7FA", .30), ("s", "#FFFFFF", 1)))+'</defs>'
    dot = lambda x, y, r, g, o, sy=1.: f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r*sy:.1f}" fill="url(#fx{g})" opacity="{max(0, min(1, o)):.2f}"/>'
    for K in kinds:
        R = random.Random(seed*97+len(K))
        if K == "dust":
            for _ in range(34): x, y, r, p, v = R.uniform(0, 1080), R.uniform(150, 1450), R.uniform(3, 8), R.uniform(0, 6.3), R.uniform(8, 26); b += dot((x+v*t+18*math.sin(t*.9+p)) % 1080, y-v*.5*t+14*math.sin(t*.7+p), r, "d", .35+.4*math.sin(t*1.7+p))
        if K == "embers":
            for _ in range(38): x, p, v, r = R.uniform(120, 960), R.uniform(0, 1), R.uniform(.28, .6), R.uniform(4, 11); q = (p+v*t) % 1; b += dot(x+60*math.sin(q*7+p*9), 1500-1150*q, r*(1-.5*q), "e", 1.5*(1-q)*(.65+.35*math.sin(t*19+p*40)))
        if K == "mist":
            for i in range(9): x, y, r, v = R.uniform(-200, 1280), R.uniform(900, 1700), R.uniform(380, 620), R.uniform(20, 60)*(-1)**i; b += dot((x+v*t+400) % 1880-400, y, r, "m", .8, .38)
        if K == "sparkle":
            for _ in range(16):
                x, y, p, s = R.uniform(120, 960), R.uniform(500, 1400), R.uniform(0, 1), R.uniform(16, 34); q = ((t*.9+p) % 1); o = math.sin(math.pi*q)**3; k = s*o
                if o > .05: b += dot(x, y, k*.9, "e", .6*o)+f'<path d="M{x} {y-k:.1f}Q{x} {y} {x+k:.1f} {y}Q{x} {y} {x} {y+k:.1f}Q{x} {y} {x-k:.1f} {y}Q{x} {y} {x} {y-k:.1f}Z" fill="#FFF8DC" opacity="{o:.2f}"/>'
    return b
