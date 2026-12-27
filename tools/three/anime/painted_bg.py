import sys; sys.path[:0] = ["/home/claude/rv/tools/three"]
from lib3d import *
import studio as ST, sets as SE, people as PP
bpy.ops.wm.read_factory_settings(use_empty=True); PP._m.clear(); ST.setup(pct=100, spp=10); up = SE.picnic(); up(.5); cam = sys.argv[1]
if cam == "a": ST.camera((0, -9, 3.0), (0, 0, 1.80), lens=61, fstop=4)
else: ST.camera((.15, -7, 2.6), (.05, 0, 2.05), lens=70, fstop=1.6)
ST.S.render.filepath = f"/home/claude/ani/bg_{cam}_raw.png"; bpy.ops.render.render(write_still=True)
