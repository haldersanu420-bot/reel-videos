"""Bengali headline, stamps and word captions over 3D frames (transparent PNGs via rsvg-convert)."""
import sys, os, subprocess; sys.path.insert(0, "/home/claude/rv/tools")
import cartoon_reel as CR
CR.install_fonts(); os.makedirs("ov", exist_ok=True); FPS = 15; N = 67
w = lambda *a: {"words": [dict(t=t, s=s, e=e) for t, s, e in a]}
S = [w(("পিকনিকে", .2, .82), ("পঁচিশ", .82, 1.2), ("জন", 1.2, 1.4), ("যাব", 1.4, 1.7), ("বলেছে!", 1.7, 2.15)), w(("দশ", 2.45, 2.82), ("কেজি", 2.82, 3.16), ("মাংস", 3.16, 3.5), ("কিনে", 3.5, 3.76), ("ফেলেছি!", 3.76, 4.15))]
def stamp(t, at, s, x, y, z, rot, c):
    if t < at: return ""
    k = 1+.9*max(0, 1-(t-at)/.16)**2; W = z*.62*len(s)+60
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({k:.3f})"><rect x="{-W/2}" y="{-z*.8}" width="{W}" height="{z*1.5}" rx="30" fill="{c}" stroke="#fff" stroke-width="14"/>' + CR.txt(0, z*.3, s, z, "#fff", None) + "</g>"
for f in range(N):
    t = f/FPS; b = ""
    if t < 2.4: b += CR.txt(540, 185, "পিকনিকে 'যাব'", 92, "#fff", sw=22) + CR.txt(540, 310, "বলেছিল ২৫ জন!", 122, "#FFD23F", sw=26)
    if t < 2.4: b += stamp(t, .82, "২৫ জন!", 800, 1190, 104, -7, "#E53935")
    b += stamp(t, 3.16, "১০ কেজি!", 762, 1190, 104, 6, "#6D3B22") + CR.caption(S, t, ytop=1500, size=78)
    open(f"ov/{f:04d}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{b}</svg>')
    subprocess.run(["rsvg-convert", "-o", f"ov/{f:04d}.png", f"ov/{f:04d}.svg"], check=True)
