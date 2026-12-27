import sys; sys.path[:0] = ["/home/claude/ani", "/home/claude/rv/tools/three"]
from lib3d import *
import anime as AN, studio as ST, json, cv2, time
k = sys.argv[1]; FR = json.loads(sys.argv[2]) if len(sys.argv) > 2 else None; FPS = 30
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; ST.setup(pct=100, spp=6); C = S.cycles; C.use_denoising = False; S.view_settings.view_transform = "Standard"; S.view_settings.exposure = 0; C.max_bounces = 0; C.transparent_max_bounces = 12; S.render.film_transparent = True; S.render.image_settings.color_mode = "RGBA"; C.pixel_filter_type = "BLACKMAN_HARRIS"
J = json.load(open("env.json")); env = J[k]; N = len(env); E = lambda t: env[min(N-1, int(t*FPS+.5))]; ez = lambda t, a, d=.25: (lambda q: q*q*(3-2*q))(min(1, max(0, (t-a)/d))); pop = lambda t, a, d=.35: (lambda q: 0 if q <= 0 else 1+2.2*(q-1)**3+1.2*(q-1)**2)(min(1, max(0, (t-a)/d)))
def khunti():
    e = empty("kh"); a = tube("s", [(0, 0, -.35), (0, 0, .62)], [.032, .03], AN.toon("#A8682F"), e, seg=14); b = tube("n", [(0, 0, .6), (0, 0, .8)], [.02, .02], AN.toon("#C9D3E0"), e, seg=10); c = cube("b", (0, 0, .97), (.27, .035, .38), AN.toon("#DCE6F2", .6, at=.45, spec=.975), e, bev=.03); [AN.outline(o, .010) for o in (a, b, c)]; return e
if k == "A":
    m = AN.Ani("mama", -.42, 0, 7, gripL=True); h = khunti(); m.hold("L", h); ST.camera((0, -9, 3.0), (0, 0, 1.80), lens=61, fstop=64); feet = (-.42, 0, 0)
    def up(t): g = ez(t, 2.55, .22); b = pop(t, 0, .4); m.pose(t, E(t), "sparkle" if .75 < t < 2.3 else "happy" if t < 2.6 else "proud" if E(t) < .1 else "happy", (.55*g, 0), L=(-.50, -.30, 1.55+.55*b+.07*math.sin(t*9)), R=(.36+.22*g, -.40, 1.45+.18*g+.05*math.sin(t*7)), rotL=(0, .10*math.sin(t*9)-.05, 0), lean=.03*math.sin(t*4.5), hop=.10*max(0, math.sin(min(t, .42)*7.5)))
elif k == "B":
    u = AN.Ani("tumpa", -.02, 0, 0); p = empty("ph", (0, -.42, 1.72), u.bod); q = [cube("p", (0, 0, 0), (.24, .035, .44), AN.toon("#2A2F45"), p, bev=.03), cube("s", (0, .02, 0), (.20, .012, .38), AN.toon("#8FE3FF"), p, bev=0)]; [AN.outline(o, .010) for o in q]; p.rotation_euler = (.35, 0, 0); ST.camera((.15, -7, 2.6), (.05, 0, 2.05), lens=70, fstop=64); feet = None
    def up(t): v = sum(math.exp(-((t-a)/.07)**2) for a in (.08, .36, .64)); u.pose(t, E(t), "shock" if t < .22 else "worry", (0, -.75) if t < .95 else (.35, .15), L=(-.115, -.40, 1.62), R=(.115, -.40, 1.62), hop=.02*v, head=(.10-.12*ez(t, .9), .04*math.sin(t*5), 0), blink=t > .5); p.location = (.012*v*math.sin(t*90), -.42, 1.72)
else:
    m = AN.Ani("mama", 0, 0, 0); ST.camera((0, -7, 2.5), (0, 0, 2.22), lens=66, fstop=64); feet = None
    def up(t): z = pop(t, 0, .3); m.pose(t, E(t), "shock" if t < .95 else "cry", (.03*math.sin(t*60), 0), L=(-.55, -.25, 1.6+.85*z+.015*math.sin(t*70)), R=(.55, -.25, 1.6+.85*z+.015*math.sin(t*64)), hop=.10*max(0, math.sin(min(t, .35)*9)))
import random as RD
def lines(i):
    RD.seed(i//3); im = np.zeros((1920, 1080, 3), np.uint8); im[:] = (30, 140, 255); yy, xx = np.mgrid[0:1920, 0:1080]; d = np.hypot(xx-540, (yy-760)*.75); f = np.clip(1-d/900, 0, 1)[..., None]; im = (im*(1-f)+np.array([150, 235, 255])*f).astype(np.uint8)
    for _ in range(95): a = RD.random()*6.283; w = RD.uniform(.006, .026); r = RD.uniform(430, 640); p = [(540+r*math.cos(a), 760+r*1.25*math.sin(a))]+[(540+2200*math.cos(a+s*w), 760+2200*math.sin(a+s*w)) for s in (-1, 1)]; cv2.fillPoly(im, [np.array(p, np.int32)], (20, 20, 50) if RD.random() < .55 else (255, 255, 255), cv2.LINE_AA)
    return im
bg = cv2.imread(f"bg_{k.lower()}.png") if k != "C" else None
if feet:
    from bpy_extras.object_utils import world_to_camera_view as w2c
    bpy.context.view_layer.update(); q = w2c(S, S.camera, Vector(feet)); sh = np.zeros(bg.shape[:2], np.float32); cv2.ellipse(sh, (int(q.x*1080)+45, int((1-q.y)*1920)-4), (215, 34), -4, 0, 360, 1, -1, cv2.LINE_AA); sh = cv2.GaussianBlur(sh, (0, 0), 5)[..., None]; bg = (bg*(1-.45*sh)).astype(np.uint8)
os.makedirs(f"fr_{k}", exist_ok=True) if (os := __import__("os")) else 0; t0 = time.time()
for i in (FR or range(N)):
    fn = f"fr_{k}/{i:04d}.png"
    if os.path.exists(fn) and not FR: continue
    up(i/FPS); S.render.filepath = f"/home/claude/ani/tmp_{k}.png"; bpy.ops.render.render(write_still=True); c = cv2.imread(f"tmp_{k}.png", -1).astype(np.float32); a = c[..., 3:]/255; b = lines(i) if k == "C" else bg; cv2.imwrite(fn, np.clip(c[..., :3]*a+b*(1-a), 0, 255).astype(np.uint8))
print("DONE", k, N, round(time.time()-t0))
