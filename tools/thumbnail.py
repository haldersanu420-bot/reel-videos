#!/usr/bin/env python3
"""YouTube thumbnail (1280x720) maker in the house cartoon style — reuses cartoon_reel.py's characters.

Usage:  python3 tools/thumbnail.py thumb.json out.jpg

thumb.json:
{
  "badge": "রায়বাড়ি • পর্ব ১",            # optional
  "lines": ["কার্ড খুলতেই", "ব্যাংক ফাঁকা!"],   # 2 lines, 2–4 words total ideally
  "hi": "ফাঁকা", "hi_color": "#FFD400",       # word to colour (yellow/red)
  "bg": ["#1E88E5", "#0D47A1"],               # gradient
  "char": {"type": "dad", "mood": "shock", "arm": "phone", "x": 960},
  "prop": "rupee_fly" | "gold_chain" | null
}
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cartoon_reel as cr

TW, TH = 1280, 720

def line_svg(x, y, text, size, hi, hi_color):
    # draw word by word so one word can be coloured; Bengali shaping stays inside each word
    parts, out = text.split(" "), []
    tsp = []
    for i, w in enumerate(parts):
        col = hi_color if hi and hi in w else "#FFFFFF"
        tsp.append(f'<tspan fill="{col}">{cr.esc(w)}{" " if i < len(parts) - 1 else ""}</tspan>')
    return (f'<text xml:space="preserve" x="{x}" y="{y}" font-family="Hind Siliguri" font-weight="700" font-size="{size}" '
            f'text-anchor="start" stroke="#1A1A1A" stroke-width="16" stroke-linejoin="round" paint-order="stroke">{"".join(tsp)}</text>')

def prop(kind):
    if kind == "rupee_fly":
        s = []
        for x, y, r, a in ((560, 560, 46, -15), (650, 640, 38, 20), (480, 655, 32, 5)):
            s.append(f'<g transform="rotate({a},{x},{y})"><circle cx="{x}" cy="{y}" r="{r}" fill="#FFC107" stroke="#2B2B2B" stroke-width="6"/>'
                     + cr.txt(x, y + r * 0.42, "₹", int(r * 1.2), "#8D6E00", None, 0, font="DejaVu Sans") + "</g>")
        return "".join(s)
    if kind == "gold_chain":
        s = []
        import math
        for i in range(14):
            a = math.pi * (0.1 + 0.8 * i / 13)
            x, y = 600 + 120 * math.cos(a), 470 + 110 * math.sin(a)
            s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="17" fill="#FFC93C" stroke="#2B2B2B" stroke-width="5"/>')
        s.append('<path d="M600,570 L630,610 L600,650 L570,610 Z" fill="#E53935" stroke="#2B2B2B" stroke-width="5"/>')
        return "".join(s)
    if kind == "horse_stamp":
        # Bankura horse (our logo) on a perforated postage stamp, tilted
        import re
        logo = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "logo_horse.svg")).read()
        inner = re.search(r"<svg[^>]*>(.*)</svg>", logo, re.S).group(1).replace('id="c"', 'id="hc"').replace("url(#c)", "url(#hc)")
        x0, y0, w, h = 440, 330, 240, 290
        dots = []
        for i in range(13):
            dots.append(f'<circle cx="{x0 + i * w / 12:.0f}" cy="{y0}" r="8"/><circle cx="{x0 + i * w / 12:.0f}" cy="{y0 + h}" r="8"/>')
        for i in range(15):
            dots.append(f'<circle cx="{x0}" cy="{y0 + i * h / 14:.0f}" r="8"/><circle cx="{x0 + w}" cy="{y0 + i * h / 14:.0f}" r="8"/>')
        return (f'<g transform="rotate(-8,{x0 + w / 2},{y0 + h / 2})">'
                f'<mask id="pm"><rect x="{x0 - 20}" y="{y0 - 20}" width="{w + 40}" height="{h + 40}" fill="#fff"/><g fill="#000">{"".join(dots)}</g></mask>'
                f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#FFF8E7" stroke="#2B2B2B" stroke-width="4" mask="url(#pm)"/>'
                f'<rect x="{x0 + 22}" y="{y0 + 22}" width="{w - 44}" height="{h - 44}" fill="#F6DDB8" stroke="#B5502A" stroke-width="4"/>'
                f'<g transform="translate({x0 + 30},{y0 + 40}) scale({(w - 60) / 372:.3f}) translate(-70,-40)">{inner}</g>'
                + "</g>")
    if kind == "clock_2am":
        # round wall clock at 2:00 + crescent moon + "Zz"-less night stars (sleepless)
        x, y, r = 560, 470, 95
        s = [f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF8E7" stroke="#2B2B2B" stroke-width="9"/>']
        import math
        for i in range(12):
            a = i * math.pi / 6
            s.append(f'<line x1="{x + (r - 14) * math.sin(a):.0f}" y1="{y - (r - 14) * math.cos(a):.0f}" '
                     f'x2="{x + (r - 28) * math.sin(a):.0f}" y2="{y - (r - 28) * math.cos(a):.0f}" stroke="#2B2B2B" stroke-width="6"/>')
        s.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - 70}" stroke="#2B2B2B" stroke-width="8" stroke-linecap="round"/>')  # minute at 12
        a = 2 * math.pi / 6
        s.append(f'<line x1="{x}" y1="{y}" x2="{x + 45 * math.sin(a):.0f}" y2="{y - 45 * math.cos(a):.0f}" stroke="#E53935" stroke-width="11" stroke-linecap="round"/>')  # hour at 2
        s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#2B2B2B"/>')
        s.append('<path d="M470,300 a48,48 0 1,0 52,-62 a38,38 0 1,1 -52,62 Z" fill="#FFE082" stroke="#2B2B2B" stroke-width="4"/>')
        for sx, sy in ((640, 300), (420, 380), (660, 620)):
            s.append(f'<circle cx="{sx}" cy="{sy}" r="6" fill="#FFF59D"/>')
        return "".join(s)
    if kind in ("fish_plate", "fish_bones"):
        # empty plate with only a fish skeleton left (মেছো ভূত) + crescent moon
        x, y = 560, 560
        s = [f'<ellipse cx="{x}" cy="{y + 12}" rx="150" ry="52" fill="#000" opacity="0.25"/>',
             f'<ellipse cx="{x}" cy="{y}" rx="150" ry="52" fill="#FAFAFA" stroke="#2B2B2B" stroke-width="7"/>',
             f'<ellipse cx="{x}" cy="{y}" rx="108" ry="34" fill="#ECEFF1" stroke="#B0BEC5" stroke-width="4"/>',
             f'<line x1="{x - 80}" y1="{y}" x2="{x + 60}" y2="{y}" stroke="#5D4037" stroke-width="7" stroke-linecap="round"/>']
        for i in range(6):
            bx = x - 60 + i * 22
            s.append(f'<path d="M{bx},{y - 20} L{bx + 8},{y} L{bx},{y + 20}" fill="none" stroke="#5D4037" stroke-width="5" stroke-linecap="round"/>')
        s.append(f'<path d="M{x + 60},{y} L{x + 100},{y - 28} L{x + 100},{y + 28} Z" fill="#D7CCC8" stroke="#5D4037" stroke-width="5"/>')
        s.append(f'<circle cx="{x - 92}" cy="{y}" r="15" fill="#D7CCC8" stroke="#5D4037" stroke-width="5"/><circle cx="{x - 96}" cy="{y - 3}" r="4" fill="#2B2B2B"/>')
        if kind == "fish_bones":  # plate only (for the small centre copy)
            return "".join(s)
        s.append('<path d="M470,300 a48,48 0 1,0 52,-62 a38,38 0 1,1 -52,62 Z" fill="#FFE082" stroke="#2B2B2B" stroke-width="4"/>')
        for sx, sy in ((640, 300), (420, 400), (680, 420)):
            s.append(f'<circle cx="{sx}" cy="{sy}" r="6" fill="#FFF59D"/>')
        return "".join(s)
    if kind == "police_call":
        # big phone showing a video call from a (fake) cartoon "police" — generic cap, no real insignia
        x0, y0, w, h = 560, 260, 230, 400
        s = [f'<g transform="rotate(6,{x0 + w / 2},{y0 + h / 2})">',
             f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="34" fill="#263238" stroke="#1A1A1A" stroke-width="8"/>',
             f'<rect x="{x0 + 16}" y="{y0 + 40}" width="{w - 32}" height="{h - 100}" rx="10" fill="#90A4AE"/>']
        cx, cy = x0 + w / 2, y0 + 190
        s.append(f'<path d="M{cx - 80},{y0 + h - 60} Q{cx - 78},{cy + 50} {cx},{cy + 45} Q{cx + 78},{cy + 50} {cx + 80},{y0 + h - 60} Z" fill="#C8A165" stroke="#2B2B2B" stroke-width="5"/>')
        s.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="#E0A877" stroke="#2B2B2B" stroke-width="5"/>')
        s.append(f'<path d="M{cx - 30},{cy - 8} l18,6 M{cx + 30},{cy - 8} l-18,6" stroke="#2B2B2B" stroke-width="6" stroke-linecap="round"/>')
        s.append(f'<circle cx="{cx - 15}" cy="{cy + 4}" r="5" fill="#2B2B2B"/><circle cx="{cx + 15}" cy="{cy + 4}" r="5" fill="#2B2B2B"/>')
        s.append(f'<path d="M{cx - 14},{cy + 26} q14,-8 28,0" fill="none" stroke="#2B2B2B" stroke-width="5" stroke-linecap="round"/>')
        s.append(f'<path d="M{cx - 52},{cy - 30} Q{cx},{cy - 92} {cx + 52},{cy - 30} Z" fill="#1A237E" stroke="#2B2B2B" stroke-width="5"/>')
        s.append(f'<rect x="{cx - 60}" y="{cy - 36}" width="120" height="14" rx="7" fill="#111" />')
        s.append(f'<circle cx="{x0 + 40}" cy="{y0 + 62}" r="9" fill="#E53935"/>')
        s.append(f'<circle cx="{cx - 40}" cy="{y0 + h - 30}" r="18" fill="#E53935" stroke="#1A1A1A" stroke-width="4"/>'
                 f'<circle cx="{cx + 40}" cy="{y0 + h - 30}" r="18" fill="#43A047" stroke="#1A1A1A" stroke-width="4"/>')
        s.append("</g>")
        return "".join(s)
    return ""

def build_center(spec):
    """Shorts-safe layout: YouTube shows only the middle ~405 px strip (x 438–842) on Shorts surfaces,
    so headline + face sit in the centre; props/rays fill the sides for the wide view."""
    import math
    bg1, bg2 = spec.get("bg", ["#1E88E5", "#0D47A1"])
    c = spec["char"]; st = cr.style_of(c); sc = c.get("scale", 0.62)
    fig = cr.person({"id": "t"}, st, 0.3, 0, sc, "stand", c.get("mood", "shock"), c.get("arm", "phone"),
                    0.0, (0, 0), c.get("face", "left"), 0, 0, True, 0)
    head_y = cr.FLOOR - 735 * sc
    dy = spec.get("head_y", 450) - head_y
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}" viewBox="0 0 {TW} {TH}">',
         f'<defs><radialGradient id="g" cx="0.5" cy="0.6" r="0.75"><stop offset="0" stop-color="{bg1}"/>'
         f'<stop offset="1" stop-color="{bg2}"/></radialGradient></defs>',
         f'<rect width="{TW}" height="{TH}" fill="url(#g)"/>']
    cx, cy = 640, 470
    for i in range(16):
        a1, a2 = i * math.pi / 8, i * math.pi / 8 + math.pi / 16
        s.append(f'<path d="M{cx},{cy} L{cx+900*math.cos(a1):.0f},{cy+900*math.sin(a1):.0f} L{cx+900*math.cos(a2):.0f},{cy+900*math.sin(a2):.0f} Z" fill="#FFFFFF" opacity="0.09"/>')
    p = spec.get("prop")
    if p:  # side props, mirrored
        s.append(f'<g transform="translate(-330,80)">{prop(p)}</g><g transform="translate(1280,80) scale(-1,1) translate(-330,0)">{prop(p)}</g>')
    s.append(f'<g transform="translate(640,{dy:.0f})">{fig}</g>')
    pc = spec.get("prop_center")  # optional small copy of a prop inside the Shorts-safe strip, e.g. {"kind":..,"x":765,"y":560,"scale":0.55}
    if pc:
        s.append(f'<g transform="translate({pc["x"]},{pc["y"]}) scale({pc.get("scale", 0.55)}) translate(-560,-475)">{prop(pc["kind"])}</g>')
    size = spec.get("size", 74)
    for i, ln in enumerate(spec["lines"]):
        parts = ln.split(" ")
        tsp = "".join(f'<tspan fill="{spec.get("hi_color", "#FFD400") if spec.get("hi") and spec["hi"] in w else "#FFFFFF"}">{cr.esc(w)}{" " if j < len(parts)-1 else ""}</tspan>'
                      for j, w in enumerate(parts))
        s.append(f'<text xml:space="preserve" x="640" y="{110 + i * (size + 22)}" font-family="Hind Siliguri" font-weight="700" font-size="{size}" '
                 f'text-anchor="middle" stroke="#1A1A1A" stroke-width="14" stroke-linejoin="round" paint-order="stroke">{tsp}</text>')
    if spec.get("badge"):
        s.append(f'<rect x="460" y="{TH-78}" width="360" height="58" rx="29" fill="#E53935" stroke="#1A1A1A" stroke-width="5"/>'
                 + cr.txt(640, TH - 36, spec["badge"], 34, "#FFFFFF", None, 0))
    s.append("</svg>")
    return "".join(s)

def build(spec):
    if spec.get("layout") == "center":
        return build_center(spec)
    bg1, bg2 = spec.get("bg", ["#1E88E5", "#0D47A1"])
    c = spec["char"]
    st = cr.style_of(c)
    sc = c.get("scale", 0.78)
    # person() draws feet at FLOOR (1300); lift it so the head sits near the top of the frame
    fig = cr.person({"id": "t"}, st, 0.3, 0, sc, "stand", c.get("mood", "shock"), c.get("arm", "phone"),
                    0.0, (0, 0), c.get("face", "left"), 0, 0, True, -4)
    head_y = cr.FLOOR - 735 * sc
    dy = 250 - head_y
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}" viewBox="0 0 {TW} {TH}">',
         f'<defs><radialGradient id="g" cx="0.75" cy="0.45" r="0.8"><stop offset="0" stop-color="{bg1}"/>'
         f'<stop offset="1" stop-color="{bg2}"/></radialGradient></defs>',
         f'<rect width="{TW}" height="{TH}" fill="url(#g)"/>']
    # burst rays behind the face
    import math
    cx, cy = c.get("x", 960), 260
    for i in range(16):
        a1, a2 = i * math.pi / 8, i * math.pi / 8 + math.pi / 16
        s.append(f'<path d="M{cx},{cy} L{cx+900*math.cos(a1):.0f},{cy+900*math.sin(a1):.0f} L{cx+900*math.cos(a2):.0f},{cy+900*math.sin(a2):.0f} Z" fill="#FFFFFF" opacity="0.08"/>')
    s.append(prop(spec.get("prop")))
    s.append(f'<g transform="translate({c.get("x", 960)},{dy:.0f})">{fig}</g>')
    # text block (left)
    lines, size = spec["lines"], spec.get("size", 112)
    y0 = 300 if spec.get("badge") else 260
    for i, ln in enumerate(lines):
        s.append(line_svg(48, y0 + i * (size + 30), ln, size, spec.get("hi"), spec.get("hi_color", "#FFD400")))
    if spec.get("badge"):
        s.append(f'<rect x="40" y="40" width="{len(spec["badge"]) * 22 + 60}" height="78" rx="39" fill="#E53935" stroke="#1A1A1A" stroke-width="6"/>'
                 + cr.txt(70, 96, spec["badge"], 44, "#FFFFFF", None, 0, anchor="start"))
    s.append("</svg>")
    return "".join(s)

def main():
    spec = json.load(open(sys.argv[1])); out = sys.argv[2]
    cr.install_fonts()
    svg = out.rsplit(".", 1)[0] + ".svg"
    open(svg, "w").write(build(spec))
    png = out.rsplit(".", 1)[0] + ".png"
    subprocess.run(["rsvg-convert", "-w", str(TW), "-h", str(TH), svg, "-o", png], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", png, "-q:v", "2", out], check=True)
    os.remove(svg); os.remove(png)
    print(out, os.path.getsize(out))

if __name__ == "__main__":
    main()
