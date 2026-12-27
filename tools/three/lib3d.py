"""Small Blender (bpy) toolkit for the Raybari characters in 3D: surfaces with UVs + knit/skin/steel/brick/grass materials."""
import bpy, math, random
import numpy as np
from mathutils import Vector
random.seed(4); rng = np.random.default_rng(4)
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c) + (1,)
class NT:
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.n = s.t.nodes
        s.b = next(n for n in s.n if n.type == "BSDF_PRINCIPLED"); s.out = next(n for n in s.n if n.type == "OUTPUT_MATERIAL")
    def put(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        elif v is not None: sock.default_value = v
    def math(s, op, a, b=None, c=None, clamp=False):
        n = s.n.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
        for i, v in enumerate((a, b, c)):
            if v is not None: s.put(n.inputs[i], v)
        return n.outputs[0]
    def mix(s, f, a, b, mode="MIX"):
        n = s.n.new("ShaderNodeMix"); n.data_type = "RGBA"; n.blend_type = mode
        s.put(n.inputs[0], f); s.put(n.inputs[6], a); s.put(n.inputs[7], b); return n.outputs[2]
    def coord(s, k="Object"): return s.n.new("ShaderNodeTexCoord").outputs[k]
    def sep(s, v):
        n = s.n.new("ShaderNodeSeparateXYZ"); s.put(n.inputs[0], v); return n.outputs
    def noise(s, scale, detail=3, vec=None, rough=.5, dist=0):
        n = s.n.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail
        n.inputs["Roughness"].default_value = rough; n.inputs["Distortion"].default_value = dist
        s.put(n.inputs["Vector"], vec if vec is not None else s.coord()); return n.outputs[0]
    def ramp(s, f, stops):
        n = s.n.new("ShaderNodeValToRGB"); s.put(n.inputs[0], f); e = n.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for el, (p, c) in zip(e, stops): el.position = p; el.color = c
        return n.outputs[0]
    def bump(s, h, strength=.5, dist=.02, prev=None):
        n = s.n.new("ShaderNodeBump"); n.inputs["Strength"].default_value = strength; n.inputs["Distance"].default_value = dist
        s.put(n.inputs["Height"], h)
        if prev is not None: s.put(n.inputs["Normal"], prev)
        return n.outputs[0]
    def set(s, **k):
        for a, v in k.items(): s.put(s.b.inputs[a.replace("_", " ")], v)
        return s.m
def knit(name, col, nc, nr, band=None, dark=.42):
    """V-stitch wool from UV. band=(lo, hi, colour) on object Z."""
    m = NT(name); uv = m.sep(m.coord("UV"))
    ax = m.math("ABSOLUTE", m.math("SUBTRACT", m.math("FRACT", m.math("MULTIPLY", uv[0], nc)), .5))
    vv = m.math("ADD", m.math("MULTIPLY", uv[1], nr), m.math("MULTIPLY", ax, 1.3))
    fv = m.math("MULTIPLY", m.math("ABSOLUTE", m.math("SUBTRACT", m.math("FRACT", vv), .5)), 2)
    h1 = m.math("SUBTRACT", 1, m.math("POWER", fv, 2.2))
    h2 = m.math("SUBTRACT", 1, m.math("POWER", m.math("ABSOLUTE", m.math("SUBTRACT", m.math("MULTIPLY", ax, 4), 1)), 2.2))
    h = m.math("POWER", m.math("MAXIMUM", m.math("MULTIPLY", h1, h2), 0.0), .6)
    c = lin(col)
    if band:
        z = m.sep(m.coord("Object"))[2]
        f = m.math("MULTIPLY", m.math("GREATER_THAN", z, band[0]), m.math("LESS_THAN", z, band[1])); c = m.mix(f, c, lin(band[2]))
    c = m.mix(m.math("MULTIPLY", m.noise(5), .35), c, m.mix(1.0, c, (.7, .7, .7, 1), "MULTIPLY"))
    c = m.mix(h, m.mix(1.0, c, (dark, dark, dark, 1), "MULTIPLY"), c)
    nrm = m.bump(m.noise(160, 2), .25, .006, m.bump(h, .9, .03))
    return m.set(Base_Color=c, Roughness=.9, Normal=nrm, Sheen_Weight=.12, Sheen_Roughness=.4)
def plain(name, col, rough=.5, metal=0, bump=0, bscale=40, sss=0, coat=0, vary=0, **k):
    m = NT(name); c = lin(col)
    if vary: c = m.mix(m.noise(bscale/6, 4), m.mix(1., c, (1-vary,)*3+(1,), "MULTIPLY"), c)
    m.set(Base_Color=c, Roughness=rough, Metallic=metal, Coat_Weight=coat)
    if sss: m.set(Subsurface_Weight=sss, Subsurface_Radius=(.12, .05, .025), Subsurface_Scale=.5)
    if bump: m.set(Normal=m.bump(m.noise(bscale, 4), bump, .02))
    for a, v in k.items(): m.set(**{a: v})
    return m.m
def obj(name, verts, faces, mat, parent=None, uvs=None, smooth=True, sub=0, loc=(0, 0, 0)):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in verts], [], faces); me.update()
    if uvs is not None:
        l = me.uv_layers.new(name="UV"); l.data.foreach_set("uv", np.asarray(uvs, dtype=np.float32).ravel())
    if smooth: me.polygons.foreach_set("use_smooth", [True]*len(me.polygons))
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = loc
    if mat: me.materials.append(mat)
    if parent: o.parent = parent
    if sub: s = o.modifiers.new("s", "SUBSURF"); s.levels = s.render_levels = sub
    return o
def grid(name, P, mat, parent=None, wrap=True, **k):
    """P[i][j] rows x columns of points -> smooth quad surface with UV (u round, v along)."""
    P = np.asarray(P, float); R, C = P.shape[:2]; V = P.reshape(-1, 3); F = []; U = []; cc = C if wrap else C-1
    for i in range(R-1):
        for j in range(cc):
            j2 = (j+1) % C; F.append((i*C+j, i*C+j2, (i+1)*C+j2, (i+1)*C+j))
            U += [(j/cc, i/(R-1)), ((j+1)/cc, i/(R-1)), ((j+1)/cc, (i+1)/(R-1)), (j/cc, (i+1)/(R-1))]
    return obj(name, V, F, mat, parent, U, **k)
def spline(pts, n):
    p = np.asarray(pts, float); p = np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]]); out = []; m = len(p)-3
    for t in np.linspace(0, m-1e-6, n):
        i = int(t); f = t-i; a, b, c, d = p[i:i+4]
        out.append(.5*((2*b)+(-a+c)*f+(2*a-5*b+4*c-d)*f*f+(-a+3*b-3*c+d)*f**3))
    return np.array(out)
def lathe(name, prof, mat, parent=None, seg=64, n=60, sx=1, sy=1, sm=True, **k):
    p = spline(prof, n) if sm else np.asarray(prof, float); a = np.linspace(0, 2*math.pi, seg, endpoint=False)
    P = np.stack([np.stack([r*np.cos(a)*sx, r*np.sin(a)*sy, np.full(seg, z)], 1) for r, z in p])
    return grid(name, P, mat, parent, **k)
def tube(name, path, rad, mat, parent=None, seg=24, n=40, flat=1, caps=True, **k):
    q = spline(path, n); r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(rad)), rad)
    T = np.gradient(q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    ref = np.array([0, 1., 0]) if abs(T[0][1]) < .9 else np.array([1., 0, 0]); rows = []; u = np.cross(T[0], ref); u /= np.linalg.norm(u)
    a = np.linspace(0, 2*math.pi, seg, endpoint=False)
    for i in range(n):
        u = u - T[i]*u.dot(T[i]); u /= np.linalg.norm(u); w = np.cross(T[i], u)
        rows.append(q[i]+r[i]*(np.outer(np.cos(a), u)+flat*np.outer(np.sin(a), w)))
    if caps:
        s = [rows[0]*0+q[0]-T[0]*r[0]*.55+(rows[0]-q[0])*.02, q[0]-T[0]*r[0]*.4+(rows[0]-q[0])*.65]; e = [q[-1]+T[-1]*r[-1]*.4+(rows[-1]-q[-1])*.65, q[-1]+T[-1]*r[-1]*.55+(rows[-1]-q[-1])*.02]
        rows = s+rows+e
    return grid(name, np.array(rows), mat, parent, **k)
def ball(name, c, r, mat, parent=None, s=(1, 1, 1), seg=40, rot=None, **k):
    th = np.linspace(.001, math.pi-.001, seg//2+1); a = np.linspace(0, 2*math.pi, seg, endpoint=False)
    P = np.stack([np.stack([r*s[0]*np.sin(t)*np.cos(a), r*s[1]*np.sin(t)*np.sin(a), np.full(seg, -r*s[2]*np.cos(t))], 1) for t in th])
    o = grid(name, P, mat, parent, loc=c, **k)
    if rot: o.rotation_euler = rot
    return o
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = parent; return o
def fuzz(name, c, r, mat, parent, n=2600, ln=.35, w=.012):
    d = rng.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; V = []; F = []
    for i, x in enumerate(d):
        s = np.cross(x, rng.normal(size=3)); s /= np.linalg.norm(s); e = x*r*(1-ln*.3+rng.random()*ln*.6)+rng.normal(size=3)*r*.07
        V += [x*r*.3-s*w, x*r*.3+s*w, e+s*w*.6, e-s*w*.6]; F.append((4*i, 4*i+1, 4*i+2, 4*i+3))
    return obj(name, V, F, mat, parent, loc=c, smooth=False)
def cube(name, c, s, mat, parent=None, bev=.02, rot=(0, 0, 0)):
    x, y, z = [v/2 for v in s]; V = [(a*x, b*y, d*z) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]
    o = obj(name, V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, parent, smooth=False, loc=c); o.rotation_euler = rot
    if bev: b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = 3
    return o
