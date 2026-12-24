#!/usr/bin/env python3
"""YouTube thumbnail (1280x720) maker in the house cartoon style — reuses cartoon_reel.py's characters.

Usage:  python3 tools/thumbnail.py thumb.json out.jpg

DEFAULT NOW (owner, 7 Dec): "layout":"bold" (+ "safe":"shorts" for Shorts) — see references/thumbnails/STYLE.md.
The older layouts below (full-width one-face, "center") still work for old specs.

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
    if kind == "fuel_pump":
        # petrol pump with a big ₹ meter (generic, no brand) — centred near (560,475) like the other props
        x, y = 560, 475
        s = [f'<rect x="{x - 95}" y="{y - 175}" width="190" height="360" rx="22" fill="#E53935" stroke="#1A1A1A" stroke-width="9"/>',
             f'<rect x="{x - 70}" y="{y - 145}" width="140" height="110" rx="10" fill="#102027" stroke="#1A1A1A" stroke-width="6"/>',
             cr.txt(x, y - 74, "₹১০০", 44, "#7CFC00", None, 0),
             f'<rect x="{x - 70}" y="{y - 20}" width="140" height="44" rx="8" fill="#FFF8E7" stroke="#1A1A1A" stroke-width="5"/>',
             cr.txt(x, y + 13, "লিটার ?", 30, "#1A1A1A", None, 0),
             f'<rect x="{x - 115}" y="{y + 175}" width="230" height="30" rx="8" fill="#455A64" stroke="#1A1A1A" stroke-width="6"/>',
             f'<path d="M{x + 95},{y - 60} Q{x + 175},{y - 40} {x + 160},{y + 80} L{x + 150},{y + 150}" fill="none" stroke="#1A1A1A" stroke-width="16" stroke-linecap="round"/>',
             f'<path d="M{x + 130},{y + 140} l40,0 l-6,60 l-28,0 Z" fill="#FFC107" stroke="#1A1A1A" stroke-width="6"/>']
        for i, (dx, dy) in enumerate(((-140, -150), (150, -190), (-170, 40))):
            s.append(f'<path d="M{x + dx},{y + dy - 26} Q{x + dx + 18},{y + dy} {x + dx},{y + dy + 14} Q{x + dx - 18},{y + dy} {x + dx},{y + dy - 26} Z" fill="#FFB300" stroke="#1A1A1A" stroke-width="5"/>')
        return "".join(s)
    if kind == "window_silhouette":
        # নিশির ডাক: night window, moonlit glass, a woman's head+shoulder silhouette behind it (no face, never a full ghost)
        x, y, w, h = 470, 330, 180, 260
        return (f'<rect x="{x - 16}" y="{y - 16}" width="{w + 32}" height="{h + 32}" rx="6" fill="#3E2A1E" stroke="#111" stroke-width="7"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5C7BB8"/>'
                f'<circle cx="{x + 140}" cy="{y + 50}" r="24" fill="#E8F0FF" opacity="0.9"/>'
                f'<ellipse cx="{x + 95}" cy="{y + 125}" rx="40" ry="48" fill="#0A0D18"/>'
                f'<path d="M{x + 60},{y + 100} q-8,40 6,80 L{x + 30},{y + h} L{x + 160},{y + h} L{x + 124},{y + 180} q14,-40 6,-80 Z" fill="#0A0D18"/>'
                f'<path d="M{x + 18},{y + h} Q{x + 95},{y + 150} {x + 172},{y + h} Z" fill="#0A0D18"/>'
                f'<line x1="{x + w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y + h}" stroke="#2B1D14" stroke-width="9"/>'
                f'<line x1="{x}" y1="{y + h / 2}" x2="{x + w}" y2="{y + h / 2}" stroke="#2B1D14" stroke-width="9"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#2B1D14" stroke-width="10"/>')
    if kind == "window_hands":
        # নিশির ডাক ৭: frosted night window, two faint hand shadows pressed on the glass (one with bangles) — no body; low hurricane lamp
        x, y, w, h = 470, 300, 190, 270
        s = [f'<rect x="{x - 16}" y="{y - 16}" width="{w + 32}" height="{h + 32}" rx="6" fill="#3E2A1E" stroke="#111" stroke-width="7"/>',
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#7F95C4"/>',
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#DDE6FF" opacity="0.25"/>']
        def hand(hx, hy, rot, bangle):
            g = [f'<g transform="translate({hx},{hy}) rotate({rot})" fill="#0A0D18" opacity="0.88">',
                 '<ellipse cx="0" cy="0" rx="26" ry="32"/>']
            for fx, fl in ((-20, 34), (-7, 44), (7, 46), (20, 38)):
                g.append(f'<rect x="{fx - 5}" y="{-30 - fl}" width="11" height="{fl + 6}" rx="5"/>')
            g.append('<rect x="22" y="-18" width="11" height="34" rx="5" transform="rotate(35 26 0)"/>')
            g.append('<rect x="-16" y="26" width="32" height="44"/>')
            g.append('</g>')
            if bangle:
                for k in range(2):
                    g.append(f'<g transform="translate({hx},{hy}) rotate({rot})"><rect x="-19" y="{40 + k * 11}" width="38" height="7" rx="3" fill="#C9A227" opacity="0.8"/></g>')
            return "".join(g)
        s.append(hand(x + 52, y + 120, -8, True))
        s.append(hand(x + 140, y + 150, 10, False))
        s.append(f'<line x1="{x + w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y + h}" stroke="#2B1D14" stroke-width="9"/>'
                 f'<line x1="{x}" y1="{y + h / 2}" x2="{x + w}" y2="{y + h / 2}" stroke="#2B1D14" stroke-width="9"/>'
                 f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#2B1D14" stroke-width="10"/>')
        return "".join(s)
    if kind == "door_chain":
        # নিশির ডাক ২: closed wooden door with a hanging chain, cold light under it, three knock marks (no figure)
        x, y, w, h = 470, 300, 190, 330
        s = [f'<rect x="{x - 18}" y="{y - 18}" width="{w + 36}" height="{h + 18}" fill="#2B1D14" stroke="#111" stroke-width="7"/>',
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5D4037" stroke="#1A1A1A" stroke-width="6"/>']
        for i in range(1, 4):
            s.append(f'<line x1="{x + i * w / 4}" y1="{y + 6}" x2="{x + i * w / 4}" y2="{y + h - 6}" stroke="#3E2A1E" stroke-width="5"/>')
        s.append(f'<rect x="{x - 10}" y="{y + h - 4}" width="{w + 20}" height="10" fill="#B8CCFF" opacity="0.85"/>')
        cx, cy = x + w - 30, y + 120   # chain: hasp on door, links hanging to the frame
        s.append(f'<rect x="{cx - 10}" y="{cy - 16}" width="22" height="32" rx="4" fill="#9E9E9E" stroke="#111" stroke-width="4"/>')
        for k in range(5):
            s.append(f'<ellipse cx="{cx + 8 + k * 9}" cy="{cy + 18 + k * 15}" rx="7" ry="10" fill="none" stroke="#BDBDBD" stroke-width="5"/>')
        for k, (dx, dy) in enumerate(((-50, -10), (-30, 30), (-55, 70))):   # three knocks "ঠক"
            s.append(f'<path d="M{x + w / 2 + dx - 20},{y + 110 + dy} l14,-6 M{x + w / 2 + dx - 20},{y + 122 + dy} l16,0 M{x + w / 2 + dx - 20},{y + 134 + dy} l14,6" stroke="#E8F0FF" stroke-width="5" stroke-linecap="round" opacity="0.8"/>')
        return "".join(s)
    if kind == "door_footprints":
        # নিশির ডাক ৩: half-open door, loose chain, cold dawn light inside, bare footprints leading IN only (no figure)
        x, y, w, h = 500, 270, 170, 320
        s = [f'<rect x="{x - 18}" y="{y - 18}" width="{w + 36}" height="{h + 18}" fill="#2B1D14" stroke="#111" stroke-width="7"/>',
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#C9D6FF" opacity="0.9"/>',
             f'<path d="M{x},{y} L{x + 70},{y + 22} L{x + 70},{y + h - 10} L{x},{y + h} Z" fill="#5D4037" stroke="#1A1A1A" stroke-width="6"/>']
        for k in range(5):   # chain hanging loose from the frame
            s.append(f'<ellipse cx="{x + w + 4}" cy="{y + 110 + k * 15}" rx="7" ry="10" fill="none" stroke="#BDBDBD" stroke-width="5"/>')
        def foot(fx, fy, sc, rot):
            return (f'<g transform="translate({fx},{fy}) rotate({rot}) scale({sc})">'
                    f'<ellipse cx="0" cy="0" rx="14" ry="26" fill="#0B0F1C" opacity="0.85"/>'
                    + "".join(f'<circle cx="{tx}" cy="{ty}" r="{tr}" fill="#0B0F1C" opacity="0.85"/>' for tx, ty, tr in ((-9, -34, 5), (-2, -37, 4.5), (5, -36, 4), (11, -32, 3.5)))
                    + '</g>')
        for i in range(6):   # from bottom-right foreground up to the doorstep, alternating L/R, getting smaller
            t = i / 5
            fx = 640 + (x + w / 2 - 640) * t + (16 if i % 2 else -16) * (1 - 0.5 * t)
            fy = 800 - (800 - (y + h + 14)) * t
            s.append(foot(fx, fy, 1.15 - 0.6 * t, -25 * (1 - t)))
        return "".join(s)
    if kind == "phone_calling":
        # নিশির ডাক ৪: big phone ringing "মা কলিং…" with empty signal bars (generic phone, no brand) — same as the reel's scene 1
        x, y, w, h = 455, 285, 210, 380
        s = [f'<g transform="rotate(5,{x + w / 2},{y + h / 2})">',
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="#111" stroke="#000" stroke-width="7"/>',
             f'<rect x="{x + 13}" y="{y + 26}" width="{w - 26}" height="{h - 52}" rx="12" fill="#3A4F8C"/>']
        for i in range(4):   # empty bars + red cross
            bh = 10 + i * 7
            s.append(f'<rect x="{x + 28 + i * 15}" y="{y + 70 - bh}" width="10" height="{bh}" fill="none" stroke="#DCE4FF" stroke-width="3"/>')
        s.append(f'<path d="M{x + 100},{y + 46} l22,22 m0,-22 l-22,22" stroke="#FF2A2A" stroke-width="7" stroke-linecap="round"/>')
        s.append(f'<circle cx="{x + w / 2}" cy="{y + 138}" r="46" fill="#5C6BC0" stroke="#DCE4FF" stroke-width="5"/>'
                 + cr.txt(x + w / 2, y + 160, "মা", 60, "#FFFFFF", None, 0) + cr.txt(x + w / 2, y + 240, "কলিং…", 50, "#FFFFFF", None, 0))
        s.append(f'<circle cx="{x + 60}" cy="{y + 302}" r="27" fill="#E53935"/><circle cx="{x + w - 60}" cy="{y + 302}" r="27" fill="#43A047"/></g>')
        return "".join(s)
    if kind == "seven_plates":
        # নিশির ডাক ৫: six empty steel plates on the dinner floor + a 7th in front with rice already served; dark window with two eye-glints
        x, y = 560, 475
        s = [f'<rect x="{x - 700}" y="{y - 22}" width="1400" height="400" fill="#4A2E1C"/>',
             f'<path d="M{x - 700},{y - 22} H{x + 700}" stroke="#1A1A1A" stroke-width="6"/>']
        wx, wy, ww, wh = x + 66, y - 340, 124, 190   # window
        s.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="#0A1230" stroke="#3B2A1E" stroke-width="12"/>')
        for k in (0.2, 0.8):
            s.append(f'<path d="M{wx + ww * k:.0f},{wy} v{wh}" stroke="#3B2A1E" stroke-width="5"/>')
        for ex in (-15, 15):
            s.append(f'<ellipse cx="{wx + ww / 2 + ex}" cy="{wy + 95}" rx="11" ry="8" fill="#FFFFFF"/>')
        def plate(cx, cy, r, rice=False):
            o = (f'<ellipse cx="{cx}" cy="{cy + r * 0.10:.0f}" rx="{r * 1.05:.0f}" ry="{r * 0.42:.0f}" fill="#000" opacity="0.45"/>'
                 f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 0.38:.0f}" fill="#D5DCE3" stroke="#1A1A1A" stroke-width="5"/>'
                 f'<ellipse cx="{cx}" cy="{cy + 1}" rx="{r * 0.74:.0f}" ry="{r * 0.25:.0f}" fill="#9FAAB5"/>')
            if rice:
                o += (f'<path d="M{cx - r * 0.62:.0f},{cy + 3} Q{cx - r * 0.45:.0f},{cy - r * 0.62:.0f} {cx},{cy - r * 0.66:.0f} Q{cx + r * 0.45:.0f},{cy - r * 0.62:.0f} {cx + r * 0.62:.0f},{cy + 3} Q{cx},{cy + r * 0.24:.0f} {cx - r * 0.62:.0f},{cy + 3} Z" fill="#FFFFFF" stroke="#1A1A1A" stroke-width="5"/>'
                      + "".join(f'<path d="M{cx + r * a:.0f},{cy - r * b:.0f} l8,-4" stroke="#B8BEC6" stroke-width="4" stroke-linecap="round"/>' for a, b in ((-0.35, 0.12), (-0.12, 0.4), (0.08, 0.18), (0.3, 0.3), (-0.2, 0.02), (0.25, 0.02))))
            return o
        for cx in (x - 128, x, x + 128):
            s.append(plate(cx, y + 18, 52))
        for cx in (x - 130, x, x + 130):
            s.append(plate(cx, y + 66, 56))
        s.append(plate(x, y + 148, 98, True))
        return "".join(s)
    if kind == "torn_diary":
        # নিশির ডাক ৬: দাদুর old yellow notebook open, "১৯৮২" + scribbled lines on the left page, right page torn out (ragged stub); hurricane lamp beside
        x, y = 560, 475
        s = [f'<ellipse cx="{x}" cy="{y + 120}" rx="260" ry="40" fill="#000" opacity="0.45"/>',
             f'<path d="M{x - 230},{y - 70} L{x},{y - 50} L{x},{y + 110} L{x - 230},{y + 95} Z" fill="#E8C97A" stroke="#1A1A1A" stroke-width="6"/>',
             f'<rect x="{x - 8}" y="{y - 56}" width="16" height="170" fill="#6D4C41"/>']
        s.append(cr.txt(x - 115, y - 12, "১৯৮২", 36, "#5D2E0E", None, 0))
        for k in range(4):   # handwritten scribble lines (unreadable)
            yy = y + 18 + k * 20
            s.append(f'<path d="M{x - 200},{yy} q18,-7 36,0 t36,0 t36,0 t36,0 t30,0" fill="none" stroke="#5D2E0E" stroke-width="3.5" opacity="0.8"/>')
        rag = " ".join(f'L{x + 22 + (12 if i % 2 else 0)},{y - 48 + i * 16}' for i in range(11))   # torn stub of the right page
        s.append(f'<path d="M{x + 8},{y - 50} {rag} L{x + 8},{y + 112} Z" fill="#E8C97A" stroke="#1A1A1A" stroke-width="5"/>')
        s.append(f'<path d="M{x + 8},{y - 48} L{x + 230},{y - 68} L{x + 230},{y + 96} L{x + 8},{y + 112} Z" fill="#2A1A10" opacity="0.6"/>')
        lx, ly = x + 300, y + 40   # hurricane lamp
        s.append(f'<ellipse cx="{lx}" cy="{ly - 40}" rx="120" ry="120" fill="#FFB347" opacity="0.25"/>'
                 f'<rect x="{lx - 40}" y="{ly + 40}" width="80" height="22" rx="6" fill="#B71C1C" stroke="#111" stroke-width="5"/>'
                 f'<ellipse cx="{lx}" cy="{ly - 5}" rx="38" ry="52" fill="#FFE0A0" stroke="#111" stroke-width="5" opacity="0.95"/>'
                 f'<path d="M{lx},{ly - 30} q-12,22 0,40 q12,-18 0,-40 Z" fill="#FF8F00"/>'
                 f'<rect x="{lx - 30}" y="{ly - 72}" width="60" height="16" rx="5" fill="#B71C1C" stroke="#111" stroke-width="5"/>'
                 f'<path d="M{lx - 30},{ly - 72} q30,-50 60,0" fill="none" stroke="#111" stroke-width="5"/>')
        return "".join(s)
    if kind == "lamp_four_shadows":
        # নিশির ডাক ৯: hurricane lamp on the floor, warm wall glow; 3 seated shadows + a 4th tall standing shadow whose hand rests on the 3rd (only shadows, no body)
        x, y = 560, 475
        s = [f'<ellipse cx="{x}" cy="{y + 20}" rx="300" ry="230" fill="#FFB347" opacity="0.22"/>']
        for sx in (x - 150, x - 50, x + 50):   # three seated head+shoulder shadows
            s.append(f'<ellipse cx="{sx}" cy="{y + 20}" rx="34" ry="42" fill="#0A0604" opacity="0.92"/>'
                     f'<path d="M{sx - 62},{y + 170} Q{sx - 58},{y + 70} {sx},{y + 62} Q{sx + 58},{y + 70} {sx + 62},{y + 170} Z" fill="#0A0604" opacity="0.92"/>')
        tx = x + 160   # the 4th: tall, standing, arm down onto the 3rd shadow's shoulder
        s.append(f'<ellipse cx="{tx}" cy="{y - 205}" rx="40" ry="50" fill="#050302"/>'
                 f'<path d="M{tx - 22},{y - 160} L{tx + 22},{y - 160} Q{tx + 78},{y - 140} {tx + 74},{y - 60} L{tx + 66},{y + 170} L{tx - 60},{y + 170} L{tx - 70},{y - 60} Q{tx - 76},{y - 140} {tx - 22},{y - 160} Z" fill="#050302"/>'
                 f'<path d="M{tx - 62},{y - 110} Q{tx - 120},{y - 20} {x + 70},{y + 72} L{x + 52},{y + 88} Q{tx - 140},{y - 10} {tx - 72},{y - 70} Z" fill="#050302"/>')
        lx, ly = x, y + 230   # hurricane lamp on the floor
        s.append(f'<ellipse cx="{lx}" cy="{ly - 40}" rx="130" ry="120" fill="#FFB347" opacity="0.35"/>'
                 f'<rect x="{lx - 40}" y="{ly + 40}" width="80" height="22" rx="6" fill="#B71C1C" stroke="#111" stroke-width="5"/>'
                 f'<ellipse cx="{lx}" cy="{ly - 5}" rx="38" ry="52" fill="#FFE0A0" stroke="#111" stroke-width="5" opacity="0.95"/>'
                 f'<path d="M{lx},{ly - 30} q-12,22 0,40 q12,-18 0,-40 Z" fill="#FF8F00"/>'
                 f'<rect x="{lx - 30}" y="{ly - 72}" width="60" height="16" rx="5" fill="#B71C1C" stroke="#111" stroke-width="5"/>'
                 f'<path d="M{lx - 30},{ly - 72} q30,-50 60,0" fill="none" stroke="#111" stroke-width="5"/>')
        return "".join(s)
    if kind == "door_bar_feet":
        # নিশির ডাক ৮: door barred from inside (wooden খিল across, left) + bed edge with bare feet, dew drops and grass blades (right)
        x, y, w, h = 300, 250, 170, 330
        s = [f'<rect x="{x - 18}" y="{y - 18}" width="{w + 36}" height="{h + 18}" fill="#2B1D14" stroke="#111" stroke-width="7"/>',
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5D4037" stroke="#1A1A1A" stroke-width="6"/>',
             f'<line x1="{x + w / 2}" y1="{y + 6}" x2="{x + w / 2}" y2="{y + h - 6}" stroke="#2E1F15" stroke-width="6"/>',
             f'<rect x="{x - 40}" y="{y + 150}" width="{w + 80}" height="26" rx="5" fill="#A1887F" stroke="#111" stroke-width="6"/>',
             f'<rect x="{x - 52}" y="{y + 140}" width="22" height="46" fill="#3E2A1E" stroke="#111" stroke-width="5"/>',
             f'<rect x="{x + w + 30}" y="{y + 140}" width="22" height="46" fill="#3E2A1E" stroke="#111" stroke-width="5"/>']
        bx, by = 560, 520   # bed edge + quilt + two bare feet sticking out
        s.append(f'<rect x="{bx - 40}" y="{by + 40}" width="420" height="60" fill="#6D4C41" stroke="#111" stroke-width="6"/>'
                 f'<path d="M{bx - 40},{by + 42} Q{bx + 60},{by - 30} {bx + 170},{by + 10} L{bx + 170},{by + 46} L{bx - 40},{by + 46} Z" fill="#3949AB" stroke="#111" stroke-width="6"/>')
        for i, (fx, fy) in enumerate(((bx + 215, by + 4), (bx + 300, by + 14))):
            s.append(f'<path d="M{fx - 45},{fy + 30} Q{fx - 40},{fy - 10} {fx},{fy - 22} Q{fx + 40},{fy - 30} {fx + 48},{fy + 6} Q{fx + 50},{fy + 34} {fx},{fy + 36} Z" fill="#E0AC7E" stroke="#111" stroke-width="5"/>')
            for t in range(5):   # toes
                s.append(f'<circle cx="{fx + 44}" cy="{fy - 18 + t * 10}" r="{7 - t * 0.6:.1f}" fill="#E0AC7E" stroke="#111" stroke-width="3.5"/>')
            for gx_, gy_, rot in ((fx - 20, fy + 10, -30), (fx + 12, fy - 6, 20), (fx + 28, fy + 22, -10)):   # grass blades
                s.append(f'<path d="M{gx_},{gy_} q6,-22 2,-40 q8,18 4,40 Z" fill="#66BB6A" stroke="#1B5E20" stroke-width="2.5" transform="rotate({rot},{gx_},{gy_})"/>')
            for dx_, dy_ in ((-28, -4), (-6, 20), (20, -14), (36, 18), (-14, 32)):   # dew drops (glistening)
                s.append(f'<ellipse cx="{fx + dx_}" cy="{fy + dy_}" rx="5" ry="7" fill="#E1F5FE" stroke="#4FC3F7" stroke-width="2"/>'
                         f'<circle cx="{fx + dx_ - 1.5}" cy="{fy + dy_ - 2.5}" r="1.8" fill="#FFF"/>')
        s.append(f'<ellipse cx="{bx + 320}" cy="{by + 130}" rx="9" ry="12" fill="#B3E5FC" opacity="0.85"/>')   # drip on the floor
        return "".join(s)
    if kind == "banyan_loop":
        # banyan tree on a foggy night field, a dashed white loop of walking around it (কানাভুলো) — centred near (560,475)
        x, y = 560, 475
        s = [f'<ellipse cx="{x}" cy="{y + 215}" rx="300" ry="70" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-dasharray="34 22" opacity="0.95"/>',
             f'<path d="M{x + 250},{y + 250} l46,-10 l-22,40 Z" fill="#FFFFFF"/>',
             f'<path d="M{x - 45},{y + 220} L{x - 35},{y - 40} L{x + 35},{y - 40} L{x + 45},{y + 220} Z" fill="#6D4C41" stroke="#1A1A1A" stroke-width="8"/>']
        for dx in (-150, -95, 95, 150):   # aerial roots
            s.append(f'<path d="M{x + dx},{y - 60} L{x + dx + (6 if dx > 0 else -6)},{y + 215}" stroke="#5D4037" stroke-width="12" stroke-linecap="round"/>')
        for cx_, cy_, r in ((x - 150, y - 110, 110), (x + 150, y - 110, 110), (x, y - 170, 140), (x - 70, y - 70, 100), (x + 70, y - 70, 100)):
            s.append(f'<circle cx="{cx_}" cy="{cy_}" r="{r}" fill="#2E7D32" stroke="#1A1A1A" stroke-width="8"/>')
        for cx_, cy_, r in ((x - 110, y - 150, 30), (x + 40, y - 210, 34), (x + 160, y - 90, 26)):
            s.append(f'<circle cx="{cx_}" cy="{cy_}" r="{r}" fill="#43A047"/>')
        s.append(f'<ellipse cx="{x - 220}" cy="{y + 150}" rx="190" ry="34" fill="#E3F2FD" opacity="0.35"/>'
                 f'<ellipse cx="{x + 230}" cy="{y + 120}" rx="210" ry="30" fill="#E3F2FD" opacity="0.30"/>')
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


# ------------------------------------------------------------------ "bold" clickbait layout (owner, 7 Dec)
# Style rules: references/thumbnails/STYLE.md. Huge 1–2 line headline at the top (white + one yellow number/word
# + one red shock word, thick black outline, drop shadow), a red ribbon sub-line, big expressive faces of OUR
# family, one dramatic prop in the middle, a red arrow, glow + vignette, small series tag. Our art only.
FONT_BOLD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "HindSiliguri-Bold.ttf")

def _measure(text, size):
    from PIL import ImageFont
    try:
        f = ImageFont.truetype(FONT_BOLD, size, layout_engine=ImageFont.Layout.RAQM)
    except Exception:
        f = ImageFont.truetype(FONT_BOLD, size)
    return f.getlength(text)

def _fit(text, size, maxw):
    while size > 30 and _measure(text, size) > maxw:
        size -= 2
    return size

def _headline(x, y, text, size, colors, anchor="middle"):
    parts = text.split(" ")
    tsp = "".join(f'<tspan fill="{next((c for k, c in colors.items() if k in w), "#FFFFFF")}">{cr.esc(w)}{" " if i < len(parts) - 1 else ""}</tspan>'
                  for i, w in enumerate(parts))
    sw = max(10, int(size * 0.17))
    common = f'xml:space="preserve" font-family="Hind Siliguri" font-weight="700" font-size="{size}" text-anchor="{anchor}"'
    shadow = f'<text {common} x="{x + size * 0.06:.0f}" y="{y + size * 0.08:.0f}" fill="#000" stroke="#000" stroke-width="{sw}" stroke-linejoin="round" opacity="0.55">{cr.esc(text)}</text>'
    return shadow + f'<text {common} x="{x}" y="{y}" stroke="#111" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke">{tsp}</text>'

def _ribbon(cx, y, text, maxw, fill="#D50000", color="#FFEB3B"):
    size = _fit(text, 44, maxw - 60)
    w = _measure(text, size) + 60
    return (f'<g transform="rotate(-2,{cx},{y})"><path d="M{cx - w / 2 - 18},{y - size * 0.95:.0f} L{cx + w / 2 + 18},{y - size * 0.95:.0f} '
            f'L{cx + w / 2},{y + size * 0.42:.0f} L{cx - w / 2},{y + size * 0.42:.0f} Z" fill="{fill}" stroke="#111" stroke-width="6" stroke-linejoin="round"/>'
            + cr.txt(cx, y, text, size, color, "#111", 7) + "</g>")

def _marks(x, y, mood, k=1.0):
    if mood == "angry":   # anger vein
        return (f'<g transform="translate({x},{y}) scale({k})" stroke="#E50914" stroke-width="11" fill="none" stroke-linecap="round">'
                '<path d="M-30,-8 Q-12,-10 -8,-30"/><path d="M8,-30 Q12,-12 30,-8"/><path d="M30,8 Q12,12 8,30"/><path d="M-8,30 Q-12,12 -30,8"/></g>')
    if mood in ("shock", "worry"):
        return (f'<g transform="translate({x},{y}) rotate(12) scale({k})">' + cr.txt(0, 0, "!!", 96, "#FFEB3B", "#111", 12, font="DejaVu Sans") + "</g>"
                f'<path d="M{x - 40},{y + 70} q-14,22 0,30 q14,-8 0,-30 Z" fill="#81D4FA" stroke="#111" stroke-width="4"/>')
    if mood == "sad":
        return f'<path d="M{x},{y} q-16,26 0,36 q16,-10 0,-36 Z" fill="#81D4FA" stroke="#111" stroke-width="4"/>'
    return ""

def _arrow(x1, y1, x2, y2):
    import math
    mx, my = (x1 + x2) / 2 - (y2 - y1) * 0.25, (y1 + y2) / 2 + (x2 - x1) * 0.25
    a = math.atan2(y2 - my, x2 - mx)
    hx, hy = x2 - 46 * math.cos(a), y2 - 46 * math.sin(a)
    p1 = (hx + 34 * math.cos(a + math.pi / 2), hy + 34 * math.sin(a + math.pi / 2))
    p2 = (hx + 34 * math.cos(a - math.pi / 2), hy + 34 * math.sin(a - math.pi / 2))
    path = f'M{x1},{y1} Q{mx:.0f},{my:.0f} {hx:.0f},{hy:.0f}'
    head = f'M{x2},{y2} L{p1[0]:.0f},{p1[1]:.0f} L{p2[0]:.0f},{p2[1]:.0f} Z'
    return (f'<path d="{path}" fill="none" stroke="#111" stroke-width="30" stroke-linecap="round"/><path d="{head}" fill="#111" stroke="#111" stroke-width="12" stroke-linejoin="round"/>'
            f'<path d="{path}" fill="none" stroke="#FF1744" stroke-width="18" stroke-linecap="round"/><path d="{head}" fill="#FF1744"/>')

def build_bold(spec):
    import math
    shorts = spec.get("safe") == "shorts"          # Shorts surfaces show only x 438–842
    L, R = (446, 834) if shorts else (36, 1244)
    cxm = (L + R) / 2
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}" viewBox="0 0 {TW} {TH}">',
         '<defs><radialGradient id="vg" cx="0.5" cy="0.55" r="0.75"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
         '<stop offset="1" stop-color="#000" stop-opacity="0.7"/></radialGradient>'
         '<radialGradient id="gr" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FF1744" stop-opacity="0.85"/><stop offset="1" stop-color="#FF1744" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="gb" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#2979FF" stop-opacity="0.85"/><stop offset="1" stop-color="#2979FF" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="go" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#FF9100" stop-opacity="0.9"/><stop offset="1" stop-color="#FF9100" stop-opacity="0"/></radialGradient>'
         '</defs>']
    # scene: reuse the reel backgrounds (1080x1920) scaled into 16:9, then a colour grade
    scene = spec.get("scene", "room")
    k = TW / cr.W
    s.append(f'<g transform="scale({k:.4f}) translate(0,{-spec.get("scene_y", 560)})">{cr.bg(scene)}</g>')
    s.append(f'<rect width="{TW}" height="{TH}" fill="{spec.get("tint", "#1A0A3A")}" opacity="{spec.get("tint_op", 0.35)}"/>')
    # burst rays behind the prop
    px, py = spec.get("prop_at", [640, 470])
    ghost = bool(spec.get("ghost"))   # নিশির ডাক style A (bhoot-series §6): dark, one side light, no rays/marks/yellow
    for i in range(0 if ghost else 18):
        a1, a2 = i * math.pi / 9, i * math.pi / 9 + math.pi / 18
        s.append(f'<path d="M{px},{py} L{px + 1200 * math.cos(a1):.0f},{py + 1200 * math.sin(a1):.0f} L{px + 1200 * math.cos(a2):.0f},{py + 1200 * math.sin(a2):.0f} Z" fill="#FFF59D" opacity="0.10"/>')
    drama = spec.get("drama")
    if drama == "police":
        s.append('<circle cx="80" cy="200" r="330" fill="url(#gr)"/><circle cx="1200" cy="200" r="330" fill="url(#gb)"/>')
    elif drama == "fire":
        s.append('<ellipse cx="640" cy="720" rx="760" ry="330" fill="url(#go)"/>')
    # prop
    ps = spec.get("prop_scale", 1.0)
    prop_svg = f'<g transform="translate({px},{py}) scale({ps}) translate(-560,-475)">{prop(spec["prop"])}</g>' if spec.get("prop") else ""
    if not spec.get("prop_front"):
        s.append(prop_svg)
    if spec.get("shadow"):   # ghost: faceless shadow on a faintly lit wall behind the hero, {"x","y","scale"} (only a shadow, never a ghost body)
        w_ = spec["shadow"]
        s.append('<defs><radialGradient id="wl" cx="0.5" cy="0.4" r="0.5"><stop offset="0" stop-color="#8FA6E0" stop-opacity="0.75"/><stop offset="1" stop-color="#8FA6E0" stop-opacity="0"/></radialGradient></defs>'
                 f'<g transform="translate({w_["x"]},{w_["y"]}) scale({w_.get("scale", 1)})"><ellipse cx="0" cy="90" rx="210" ry="300" fill="url(#wl)"/>'
                 '<ellipse cx="0" cy="0" rx="52" ry="66" fill="#05070F"/><path d="M-16,50 L16,50 L20,84 Q84,96 92,170 L104,620 L-104,620 L-92,170 Q-84,96 -20,84 Z" fill="#05070F"/></g>')
    # characters: big busts, faces ~ 250–320 px
    marks = []
    for c in spec.get("chars", []):
        st = cr.style_of(c); sc = c.get("scale", 1.05)
        fig = cr.person({"id": c.get("type", "t")}, st, 0.3, 0, sc, "stand", c.get("mood", "shock"), c.get("arm", "up"),
                        0.0, (0, 0), c.get("face", "left"), 0, 0, False, c.get("tilt", 0))
        head_y = cr.FLOOR - 735 * sc
        s.append(f'<g transform="translate({c["x"]},{c.get("head_y", 470) - head_y:.0f})">{fig}</g>')
        if spec.get("marks", not ghost):
            side = 1 if c["x"] < 640 else -1
            marks.append(_marks(c["x"] + side * -150 * sc, c.get("head_y", 470) - 150 * sc, c.get("mood", "shock"), sc))
    if spec.get("prop_front"):   # prop over the characters (e.g. a plate held up in front of the hero)
        s.append(prop_svg)
    s += marks
    if spec.get("arrow"):
        s.append(_arrow(*spec["arrow"]))
    if ghost:   # "dark": 0..1 darkness away from the light; "glow": [x,y] light source (window/lamp); "glow_r" radius
        gx, gy = spec.get("glow", [px, py]); gr_ = spec.get("glow_r", 330); gc = spec.get("glow_color", "#9DB4FF")
        s.append(f'<defs><radialGradient id="hole" cx="{gx}" cy="{gy}" r="{gr_}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#000"/>'
                 f'<stop offset="0.35" stop-color="#000"/><stop offset="1" stop-color="#FFF"/></radialGradient>'
                 f'<mask id="dk"><rect width="{TW}" height="{TH}" fill="url(#hole)"/></mask>'
                 f'<radialGradient id="lt" cx="{gx}" cy="{gy}" r="{gr_}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{gc}" stop-opacity="0.28"/>'
                 f'<stop offset="1" stop-color="{gc}" stop-opacity="0"/></radialGradient></defs>')
        s.append(f'<rect width="{TW}" height="{TH}" fill="#000" opacity="{spec.get("dark", 0.6)}" mask="url(#dk)"/>')
        s.append(f'<rect width="{TW}" height="{TH}" fill="url(#lt)"/>')
        if spec.get("side_shade", 0):   # light comes from the glow side: shade the far side of the face
            left = gx > TW / 2
            s.append(f'<defs><linearGradient id="ss" x1="{0 if left else 1}" y1="0" x2="{1 if left else 0}" y2="0">'
                     f'<stop offset="0.25" stop-color="#000" stop-opacity="{spec["side_shade"]}"/><stop offset="0.52" stop-color="#000" stop-opacity="0"/></linearGradient></defs>'
                     f'<rect width="{TW}" height="{TH}" fill="url(#ss)"/>')
    s.append(f'<rect width="{TW}" height="{TH}" fill="url(#vg)"/>')
    # dark band behind the headline so it always reads
    s.append(f'<rect x="0" y="0" width="{TW}" height="{spec.get("band_h", 150 if len(spec["lines"]) == 1 else 250)}" fill="#000" opacity="0.30"/>')
    colors = spec.get("colors", {})
    y = 0
    for i, ln in enumerate(spec["lines"]):
        size = _fit(ln, spec.get("size", 128 if not shorts else 76) if i == 0 else spec.get("size2", 104 if not shorts else 64), R - L)
        y += size * (0.98 if i == 0 else 1.02) + (8 if i == 0 else 0)
        s.append(_headline(cxm, int(y), ln, size, colors))
    if spec.get("sub"):
        s.append(_ribbon(cxm, int(y + 70), spec["sub"], R - L))
    if spec.get("tag"):   # small series tag, bottom-left (bottom-right is under YouTube's time stamp)
        tg = spec["tag"]; ts = 26; tw = _measure(tg, ts) + 34
        tx = L + 6 if not shorts else cxm - tw / 2
        tf, tc, tsk = ("#111", "#FFFFFF", "#FF2A2A") if ghost else ("#FFD400", "#111", "#111")
        s.append(f'<rect x="{tx:.0f}" y="{TH - 54}" width="{tw:.0f}" height="40" rx="8" fill="{tf}" stroke="{tsk}" stroke-width="4"/>'
                 + cr.txt(tx + tw / 2, TH - 24, tg, ts, tc, None, 0))
    s.append("</svg>")
    return "".join(s)

def build(spec):
    if spec.get("layout") == "bold":
        return build_bold(spec)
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
