"""3D cover picture for a reel (Instagram + Facebook, 1080x1920; everything important between y=260 and y=1660, so the 3:4 grid crop keeps it).
Usage: python3 scripts/specs/H3b-thumb.py OUT.jpg   - copy it for other reels: one big face, one prop, 2 lines of text."""
import sys, os, subprocess; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); sys.path[:0] = [os.path.join(R, "tools", "three"), os.path.join(R, "tools")]
from lib3d import *
import studio as ST, people as PP, sets as SE, cartoon_reel as CR
out = os.path.abspath(sys.argv[1]); bpy.ops.wm.read_factory_settings(use_empty=True); PP._m.clear(); ST.setup(pct=100, spp=20); ST.burst("#F2A900", "#FFC933")
m = PP.Person("mama", .10, .10, -2); m.pose(.5, .95, "shock", (.35, -.45), L=(-.60, -.52, 1.02), R=(.64, -.25, 1.98))
c = SE.card(SE.text_img("/tmp/thb.png", 700, 520, [("চাঁদা", 135, 170, "#1B1B1B"), ("₹৪০০", 350, 250, "#C4161C")], bg="#FFF6D8"), .74, .55); c.location = (-.50, -.80, 1.10); c.rotation_euler = (-.08, -.12, .08)
k, h, tl, ar = SE.cat(); k.location = (.60, -1.10, .22); k.rotation_euler = (0, .10, .80); k.scale = (.84,)*3; h.rotation_euler = (0, 0, -.35); s = SE.suitcase(); s.location = (-.10, -1.20, .24); s.rotation_euler = (0, -.22, .12); s.scale = (.95,)*3
ST.camera((0, -9, 2.5), (.04, 0, 1.93), lens=76, fstop=4); ST.S.render.filepath = "/tmp/thumb_raw.png"; bpy.ops.render.render(write_still=True)
CR.install_fonts(); t = lambda y, s, z, c, w, r=-3: f'<g transform="translate(540,{y}) rotate({r})">'+CR.txt(0, 0, s, z, c, "#1B1014", sw=w)+"</g>"
svg = t(375, "চাঁদা চাইতেই", 150, "#FFFFFF", 38)+f'<g transform="translate(540,560) rotate(-3)">'+CR.txt(0, 0, "সবাই লেফট!", 178, "#FFFFFF", "#FFFFFF", sw=54)+CR.txt(0, 0, "সবাই লেফট!", 178, "#D90F1A", "#1B1014", sw=22)+"</g>"
open("/tmp/thumb.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{svg}</svg>'); subprocess.run(["rsvg-convert", "-o", "/tmp/thumb_t.png", "/tmp/thumb.svg"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "/tmp/thumb_raw.png", "-i", "/tmp/thumb_t.png", "-i", os.path.join(R, "assets", "watermark_badge.png"), "-filter_complex", "[0]unsharp=5:5:0.5,eq=saturation=1.08:contrast=1.03[a];[2]scale=330:-1[w];[a][1]overlay[b];[b][w]overlay=(W-w)/2:1700", "-q:v", "2", out], check=True)
