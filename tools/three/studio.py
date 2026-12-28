"""Camera, light, backdrops and a FAST shot renderer (plate + moving window). See README."""
from lib3d import *
import os, time, json, subprocess, look as LK
from bpy_extras.object_utils import world_to_camera_view as w2c
S = None
def setup(W=1080, H=1920, pct=75, spp=5):
    global S; S = bpy.context.scene; R = S.render; R.engine = "CYCLES"; R.resolution_x, R.resolution_y, R.resolution_percentage = W, H, pct; C = S.cycles; C.samples = spp; C.use_denoising = True; C.denoiser = "OPENIMAGEDENOISE"; C.denoising_quality = "BALANCED"
    C.max_bounces = 4; C.diffuse_bounces = 1; C.glossy_bounces = 2; C.transparent_max_bounces = 6; C.sample_clamp_indirect = 4; C.caustics_reflective = C.caustics_refractive = False; C.use_adaptive_sampling = False; C.use_light_tree = False; R.use_persistent_data = True
    S.view_settings.view_transform = "Khronos PBR Neutral"; S.view_settings.exposure = .12; R.image_settings.file_format = "PNG"
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; t = w.node_tree; bg = next(n for n in t.nodes if n.type == "BACKGROUND"); g = NT.__new__(NT); g.t = t; g.n = t.nodes; vec = g.coord("Generated"); z = g.sep(vec)[2]
    sk = g.ramp(z, [(0, lin("#D5EBF5")), (.1, lin("#8CCBF0")), (.35, lin("#3E9CE0")), (1, lin("#2470BE"))]); mp = g.n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, 3.2); t.links.new(vec, mp.inputs[0]); cl = g.ramp(g.noise(3.6, 6, mp.outputs[0], .55), [(.56, (0, 0, 0, 1)), (.72, (.9, .9, .9, 1))]); t.links.new(g.mix(cl, sk, (1, 1, 1, 1)), bg.inputs[0]); bg.inputs[1].default_value = .85
def light(kind, loc, tgt, e, size, col):
    l = bpy.data.lights.new("l", kind); l.energy = e; l.color = col; o = bpy.data.objects.new("l", l); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if kind == "SUN": l.angle = size
    else: l.size = size
    return o
def sun(e=4.2): light("SUN", (-4, -5, 6.5), (0, 0, 1), e, .06, (1, .9, .74)); light("AREA", (1.6, -6, 2.6), (-.4, 0, 2), 130, 2.5, (.75, .87, 1)); light("AREA", (-2.6, 3.4, 4.2), (-.5, 0, 2), 240, 1.4, (1, .82, .55))
def soft(): light("AREA", (-3.5, -5, 5), (0, 0, 1.3), 420, 2.4, (1, .93, .82)); light("AREA", (4, -5, 2.5), (0, 0, 1.4), 130, 3, (.8, .88, 1)); light("AREA", (0, 2.6, 4.8), (0, 0, 1.6), 260, 2, (1, .9, .75))
def burst(c1, c2, glow=0, rays=26):
    """full-screen gag backdrop: a real curved studio wall painted with sun rays"""
    m = NT("burst"); o = m.sep(m.coord()); a = m.math("ARCTAN2", m.math("SUBTRACT", o[2], 1.7), o[0]); r = m.math("GREATER_THAN", m.math("SINE", m.math("MULTIPLY", a, rays)), 0); mt = m.set(Base_Color=m.mix(r, lin(c1), lin(c2)), Roughness=.85, Normal=m.bump(m.noise(60, 4), .12, .01))
    P = [[(x, y, z) for x in np.linspace(-14, 14, 4)] for y, z in [(-8, 0), (1.2, 0)]+[(1.2+1.6*math.sin(b), 1.6-1.6*math.cos(b)) for b in np.linspace(.1, math.pi/2, 12)]+[(2.8, 9)]]; grid("cyc", P, mt, wrap=False); soft()
def camera(loc, tgt, lens=61, fstop=1.4, focus=None):
    c = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", c); S.collection.objects.link(o); S.camera = o; c.sensor_fit = "VERTICAL" if S.render.resolution_y > S.render.resolution_x else "HORIZONTAL"; c.sensor_height = 36; c.lens = lens; o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = focus or (Vector(tgt)-Vector(loc)).length-.3; return o
def window(points, pad=.03):
    bpy.context.view_layer.update(); q = [w2c(S, S.camera, Vector(p)) for p in points]; return max(0, min(p.x for p in q)-pad), max(0, min(p.y for p in q)-pad), min(1, max(p.x for p in q)+pad), min(1, max(p.y for p in q)+pad)
def render_shot(out, start, dur, update, moving, fps=15, budget=None, spp=4):
    """Static camera. Frame 0 is rendered whole; every other frame renders only the window that covers `moving` (list of world points or a function(t)) and is pasted on frame 0 with a soft edge.
    Already rendered files are skipped, so a stopped run can simply be started again."""
    import cv2; os.makedirs(out, exist_ok=True); R = S.render; n = round(dur*fps); t0 = time.time(); f0 = f"{out}/{start:04d}.png"; W_ = lambda t: moving(t) if callable(moving) else moving
    for i in range(n):
        p = f"{out}/{start+i:04d}.png"
        if os.path.exists(p): continue
        if budget and time.time()-t0 > budget: return False
        update(i/fps); R.use_border = i > 0; S.cycles.samples = spp if i else max(12, spp)
        if i:
            q_ = list(W_(i/fps))+list(W_(0)); b = window(q_+LK.shadow_points(q_)); R.border_min_x, R.border_min_y, R.border_max_x, R.border_max_y = b; R.use_crop_to_border = False
        R.filepath = p+".tmp.png"; bpy.ops.render.render(write_still=True); im = cv2.imread(p+".tmp.png")
        if i:
            h, w = im.shape[:2]; m = np.zeros((h, w), np.float32); x0, x1, y0, y1 = (int(b[0]*w)+2 if b[0] > 0 else 0), (int(b[2]*w)-2 if b[2] < 1 else w), (int((1-b[3])*h)+2 if b[3] < 1 else 0), (int((1-b[1])*h)-2 if b[1] > 0 else h); m[max(0, y0):y1, max(0, x0):x1] = 1; e = 9; k = cv2.erode(m, np.ones((2*e+1,)*2), borderType=cv2.BORDER_REPLICATE); m = np.minimum(m, cv2.GaussianBlur(k, (2*e+1,)*2, e/2.2, borderType=cv2.BORDER_REPLICATE))[..., None]
            im = np.clip(im*m+cv2.imread(f0)*(1-m)+.5, 0, 255).astype(np.uint8)
        cv2.imwrite(p, im); os.remove(p+".tmp.png"); print("FRAME", start+i, round(time.time()-t0), flush=True)
    return True
