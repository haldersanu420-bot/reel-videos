#!/usr/bin/env python3
"""A whole 3D reel from a shots file (pattern: scripts/specs/H5-shots.py). Work folder W holds l0.mp3+l0.json ... (after tools/tighten.py), as for the 2D reels.
  reel3d.py audio  SHOTS W            voices -> W/cartoon.json (for tools/soundtrack.py) + W/timing.json (cuts, words, mouth)
  reel3d.py still  SHOTS W N [sec]    one quick picture of shot N -> W/still_N.png      (~15 s; LOOK at every shot before rendering)
  reel3d.py sheet  SHOTS W            one still per shot side by side -> W/sheet.png
  reel3d.py render SHOTS W [seconds]  all frames; skips finished ones, stops after [seconds] (use 560 inside a 10-minute command) and says how many are left: run it again until "ALL DONE"
  reel3d.py join   SHOTS W            text + smooth 30 fps + voice -> W/raw.mp4   (then watermark.py, soundtrack.py, qc.py, retention_check.py)"""
import sys, os, json, math, subprocess, importlib.util, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.join(H, "..")]; FPS = 15; import look as LK
def load(p): s = importlib.util.spec_from_file_location("shots", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def words(W, i, who, text):
    f = f"{W}/l{i}.json"
    return json.load(open(f))
def audio(M, W):
    import numpy as np, cartoon_reel as CR
    sc = [{"lines": [{"who": M.WHO[i], "text": " ".join(w["text"] for w in words(W, i, 0, 0)), "pace": "normal", "pause_before": 0, "pause_after": s.get("after", .1), "audio": {"url": f"file://{W}/l{i}.mp3", "words": words(W, i, 0, 0)}} for i in s["lines"]]} for s in M.SHOTS]
    spec = {"cast": {w: {} for w in M.WHO}, "premade_speed": getattr(M, "SPEED", 1.0), "pause_scale": .10, "scenes": sc}; json.dump(spec, open(W+"/cartoon.json", "w"), ensure_ascii=False, indent=1)
    a, rng, sents = CR.build_audio(spec); a = np.asarray(a, np.float32); a.tofile(W+"/voice.f32"); n = CR.SR//FPS; N = math.ceil(len(a)/n); e = np.array([math.sqrt(float((a[i*n:(i+1)*n]**2).mean())+1e-12) if len(a[i*n:(i+1)*n]) else 0 for i in range(N)]); on = e[e > e.max()*.06]
    lo, hi = np.percentile(on, 8), np.percentile(on, 92); e = np.clip((e-lo)/(hi-lo), 0, 1)**.8; e = .8*e+.2*np.r_[0, e[:-1]]
    json.dump({"sr": CR.SR, "len": len(a)/CR.SR, "shots": rng, "sents": sents, "env": [round(float(x), 3) for x in e]}, open(W+"/timing.json", "w"), ensure_ascii=False); print("length %.1f s, %d frames" % (len(a)/CR.SR, N)); [print("shot", i, "%.2f-%.2f" % tuple(r)) for i, r in enumerate(rng)]
class T:
    """timing of one shot; all times are seconds from the start of the shot"""
    def __init__(s, J, k): s.J = J; s.f0 = round(J["shots"][k][0]*FPS); s.f1 = round(J["shots"][k][1]*FPS); s.t0 = s.f0/FPS; s.dur = (s.f1-s.f0)/FPS; s.k = k; s.S = [x for x in J["sents"] if x["scene"] == k]
    def talk(s, who, t):
        g = t+s.t0; i = min(len(s.J["env"])-1, max(0, int(g*FPS+.5))); return s.J["env"][i] if any(x["who"] == who and x["s"]-.05 <= g <= x["e"]+.05 for x in s.S) else 0.
    def at(s, w):
        for x in s.S:
            for q in x["words"]:
                if w in q["t"]: return q["s"]-s.t0
        raise SystemExit(f"word '{w}' not in shot {s.k}: "+" ".join(q["t"] for x in s.S for q in x["words"]))
    @staticmethod
    def ez(t, a, d=.25): k = min(1, max(0, (t-a)/d)); return k*k*(3-2*k)
    @staticmethod
    def pop(t, a, d=.35): k = min(1, max(0, (t-a)/d)); return 0 if k <= 0 else 1+2.2*(k-1)**3+1.2*(k-1)**2   # springy 0 -> 1
def build(M, J, k, **kw):
    import bpy, studio as ST, people as PP; bpy.ops.wm.read_factory_settings(use_empty=True); PP._m.clear(); ST.setup(**kw); t = T(J, k); up, mv = M.SHOTS[k]["build"](t); LK.KEY.clear()
    if M.SHOTS[k].get("look", True): LK.pbr(); LK.shadows(**M.SHOTS[k].get("shadows", {}))
    return t, up, mv, ST
def grade_of(M, k): s = M.SHOTS[k]; return (s.get("grade", "gag" if "ST.burst" in __import__("inspect").getsource(s["build"]) else "warm") if s.get("look", True) else "off", s.get("bloom"))
def still(M, J, W, k, t=None, out=None):
    x, up, mv, ST = build(M, J, k, pct=50, spp=6); import bpy; up(x.dur*.7 if t is None else t); p = out or f"{W}/still_{k}.png"; ST.S.render.filepath = p; bpy.ops.render.render(write_still=True); g = grade_of(M, k)
    if g[0] != "off": import cv2; cv2.imwrite(p, LK.grade(cv2.imread(p), *g))
def one(M, J, W, k, budget): t, up, mv, ST = build(M, J, k); ok = ST.render_shot(W+"/frames", t.f0, t.dur, up, mv, FPS, budget); sys.exit(0 if ok else 7)
def left(J, W): n = round(J["shots"][-1][1]*FPS); return [i for i in range(n) if not os.path.exists(f"{W}/frames/{i:04d}.png")]
def overlay(M, J, k, t, CR, x):
    s = M.SHOTS[k]; g = t+x.t0; b = LK.fx_svg(s.get("fx"), t, k+1); O = CR.OL
    if k == 0 and t < getattr(M, "HEAD_UNTIL", 2.4): b += CR.txt(540, 185, M.HEAD[0], 92, "#fff", sw=22)+CR.txt(540, 310, M.HEAD[1], 118, "#FFD23F", sw=26)
    for o in s.get("over", []):
        a = x.at(o["at"]) if isinstance(o["at"], str) else o["at"]; u = (x.at(o["until"]) if isinstance(o["until"], str) else o["until"]) if "until" in o else 99
        if not a <= t < u: continue
        d = t-a; k_ = 1+.9*max(0, 1-d/.16)**2; z = o.get("size", 104); X, Y = o.get("x", 540), o.get("y", 1190)
        if o["k"] == "stamp": wd = z*.6*len(o["text"])+70; b += f'<g transform="translate({X},{Y}) rotate({o.get("rot", -6)}) scale({k_:.3f})"><rect x="{-wd/2}" y="{-z*.8}" width="{wd}" height="{z*1.5}" rx="30" fill="{o.get("color", "#E53935")}" stroke="#fff" stroke-width="14"/>'+CR.txt(0, z*.3, o["text"], z, "#fff", None)+"</g>"
        if o["k"] == "title": b += f'<g transform="translate({X},{o.get("y", 300)}) scale({k_:.3f})">'+CR.txt(0, 0, o["text"], o.get("size", 120), o.get("color", "#FFD23F"), sw=26)+"</g>"
        if o["k"] == "count": q = min(1, d/o.get("dur", .9)); v = round(o["from"]+(o["to"]-o["from"])*(1-(1-q)**2)); b += f'<g transform="translate({X},{o.get("y", 330)}) scale({k_:.3f})">'+CR.txt(0, 0, o.get("pre", "")+"".join("০১২৩৪৫৬৭৮৯"[int(c)] if c.isdigit() else c for c in str(v))+o.get("post", ""), o.get("size", 210), o.get("color", "#FFD23F"), sw=34)+"</g>"
        if o["k"] == "cta":
            for i, (tx, c) in enumerate(zip(o["items"], ("#1E88E5", "#E53935", "#2E9E48"))):
                e = d-i*o.get("step", .55)
                if e >= 0: kk = 1+.5*max(0, 1-e/.18)**2; b += f'<g transform="translate({X},{o.get("y", 250)+i*150}) scale({kk:.3f})"><rect x="-260" y="-62" width="520" height="124" rx="62" fill="{c}" stroke="#fff" stroke-width="12"/>'+CR.txt(0, 26, tx, 76, "#fff", None)+"</g>"
    return b+CR.caption([c for c in x.S], g, ytop=s.get("cap_y", 1500), size=78)
def join(M, J, W):
    import cartoon_reel as CR; CR.install_fonts(); m = left(J, W)
    if m: raise SystemExit(f"{len(m)} frames still missing, run render again")
    os.makedirs(W+"/ov", exist_ok=True); parts = []
    for k in range(len(M.SHOTS)):
        x = T(J, k); n = x.f1-x.f0; LK.grade_frames(f"{W}/frames", f"{W}/graded", range(x.f0, x.f1), *grade_of(M, k))
        for i in range(n*2):
            f = f"{W}/ov/{x.f0*2+i:05d}"; open(f+".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{overlay(M, J, k, i/30, CR, x)}</svg>')
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(4) as p: list(p.map(lambda i: subprocess.run(["rsvg-convert", "-o", f"{W}/ov/{x.f0*2+i:05d}.png", f"{W}/ov/{x.f0*2+i:05d}.svg"], check=True), range(n*2)))
        z = M.SHOTS[k].get("zoom", .05); D = n*2   # slow 2D push-in, sharp because it is done on the enlarged picture
        fl = f"[0]scale=1080:1920:flags=lanczos,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,tpad=stop_mode=clone:stop=4,scale=2160:3840,zoompan=z='1+{z}*on/{D}':x='iw/2-(iw/zoom/2)':y='ih*0.42-(ih/zoom*0.42)':d=1:s=1080x1920:fps=30,unsharp=5:5:0.5[a];[a][1]overlay,format=yuv420p[v]"
        p = f"{W}/part{k:02d}.mp4"; parts.append(p); subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-start_number", str(x.f0), "-i", f"{W}/graded/%04d.png", "-framerate", "30", "-start_number", str(x.f0*2), "-i", f"{W}/ov/%05d.png", "-filter_complex", fl.replace("[0]", f"[0]trim=end_frame={n},", 1), "-map", "[v]", "-frames:v", str(D), "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", p], check=True); print("part", k, flush=True)
    open(W+"/parts.txt", "w").write("".join(f"file '{p}'\n" for p in parts)); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", W+"/parts.txt", "-f", "f32le", "-ar", str(J["sr"]), "-ac", "1", "-i", W+"/voice.f32", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", W+"/raw.mp4"], check=True); print("OK", W+"/raw.mp4")
if __name__ == "__main__":
    if len(sys.argv) < 4: sys.exit(__doc__)
    c, sp, W = sys.argv[1:4]; W = os.path.abspath(W); M = load(sp)
    if c == "audio": audio(M, W); sys.exit()
    J = json.load(open(W+"/timing.json")); a = sys.argv[4:]
    if c == "still": still(M, J, W, int(a[0]), float(a[1]) if len(a) > 1 else None)
    elif c == "sheet":
        n = len(M.SHOTS); [subprocess.run([sys.executable, __file__, "still", sp, W, str(k)], stdout=subprocess.DEVNULL, check=True) for k in range(n)]; subprocess.run(["ffmpeg", "-v", "error", "-y"]+sum([["-i", f"{W}/still_{k}.png"] for k in range(n)], [])+["-filter_complex", f"{''.join(f'[{k}]scale=360:-1[s{k}];' for k in range(n))}{''.join(f'[s{k}]' for k in range(n))}xstack=inputs={n}:layout={'|'.join(f'{(k%4)*360}_{(k//4)*640}' for k in range(n))}:fill=black", W+"/sheet.png"], check=True)
    elif c == "_one": one(M, J, W, int(a[0]), float(a[1]))
    elif c == "render":
        t0 = time.time(); B = float(a[0]) if a else 1e9
        for k in range(len(M.SHOTS)):
            x = T(J, k)
            if all(os.path.exists(f"{W}/frames/{i:04d}.png") for i in range(x.f0, x.f1)): continue
            r = B-(time.time()-t0)-25
            if r < 20: break
            q = subprocess.run([sys.executable, __file__, "_one", sp, W, str(k), str(r)], stdout=open(W+"/render.log", "a"), stderr=subprocess.STDOUT).returncode
            if q not in (0, 7): sys.exit(f"shot {k} failed, see {W}/render.log")
            if q == 7: break
        m = left(J, W); print("ALL DONE" if not m else f"{len(m)} frames left (~{len(m)*23//60} min)")
    elif c == "join": join(M, J, W)
