#!/usr/bin/env python3
"""Retention gate for "নিশির ডাক" Shorts (owner 9 Dec 2026: average view must reach 70–80%).
Run on the FINAL watermarked MP4, after tools/qc.py, before Facebook/Instagram/YouTube:

  python3 tools/retention_check.py videos/<file>.mp4            # ghost, 7–20 s
  python3 tools/retention_check.py videos/<file>.mp4 --torko    # morning debate, 25–45 s
  python3 tools/retention_check.py videos/<file>.mp4 --hashi    # 7-day comedy, 12–32 s

FAIL (exit 1) = fix and render again; never post a FAIL. WARN = fix if you can, else one line in the log.
Checks (all free, ffmpeg only):
  1 length 7–20 s (Season 1 rule; short reels loop and reach 80%+)
  2 sound starts by 0.3 s, loud sound (voice/knock) by 0.6 s — no silent or slow start
  3 no dead air: no gap > 0.9 s below -32 dB after the first sound (ambience alone is not enough)
  4 frame 1 not black/blank, no black frames anywhere (black end cards break the loop)
  5 picture changes at least every ~2.5 s (push-in, flicker, cut) — a still picture loses people
  6 loop: last frame vs first frame similarity (low = the jump back to the start feels like a new video)
"""
import re, subprocess, sys


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.stdout + p.stderr


def duration(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).strip())


def silences(f, db, d):
    out = run(["ffmpeg", "-hide_banner", "-i", f, "-af", f"silencedetect=n={db}dB:d={d}", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return list(zip(starts, ends + [None] * (len(starts) - len(ends))))


def first_sound(f, db):
    s = silences(f, db, 0.05)
    if s and s[0][0] <= 0.02:
        return s[0][1] if s[0][1] is not None else 999.0
    return 0.0


def frame_luma(f, t):
    out = run(["ffmpeg", "-hide_banner", "-ss", str(t), "-i", f, "-frames:v", "1",
               "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"])
    m = re.search(r"YAVG=([\d.]+)", out)
    return float(m.group(1)) if m else -1


def main(f, torko=False, hashi=False):
    fails, warns, info = [], [], []
    dur = duration(f)
    info.append(f"length {dur:.1f} s")
    lo, hi = (12.0, 32.0) if hashi else (25.0, 45.0) if torko else (7.0, 20.5)   # --torko = morning debate reel (rules/torko-series.md)
    if not lo <= dur <= hi:
        fails.append(f"length {dur:.1f} s — must be {lo:.0f}–{hi:.0f} s (cut words/scenes, never speed up the voice)")

    t0 = first_sound(f, -45)
    t1 = first_sound(f, -24)
    info.append(f"first sound {t0:.2f} s, first loud sound {t1:.2f} s")
    if t0 > 0.3:
        fails.append(f"silent start: first sound at {t0:.2f} s (must be ≤ 0.3 s)")
    if t1 > 0.6:
        fails.append(f"slow start: first loud sound (voice/knock) at {t1:.2f} s (must be ≤ 0.6 s)")

    gaps = [(a, b) for a, b in silences(f, -32, 0.9) if a > t1 + 0.05 and b is not None and b < dur - 0.1]
    if gaps:
        g = ", ".join(f"{a:.1f}–{b:.1f}s" for a, b in gaps)
        fails.append(f"dead air (no voice/sfx > 0.9 s): {g} — cut the pause or put a sound there")

    y0 = frame_luma(f, 0.05)
    info.append(f"frame-1 brightness {y0:.0f}")
    if y0 < 14:
        fails.append(f"frame 1 is almost black (Y={y0:.0f}) — show the scene at once (window, face, light)")
    out = run(["ffmpeg", "-hide_banner", "-i", f, "-vf", "blackdetect=d=0.2:pix_th=0.04", "-an", "-f", "null", "-"])
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", out)
    if blacks:
        fails.append("black frames at " + ", ".join(f"{float(a):.1f}–{float(b):.1f}s" for a, b in blacks)
                     + " — no black cards (teaser goes in the caption, not the video)")

    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", "fps=4,scale=36:64,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    fr = [raw[i:i + 36 * 64] for i in range(0, len(raw) - 36 * 64 + 1, 36 * 64)]
    times = [0.0]
    last = fr[0] if fr else b""
    for i, cur in enumerate(fr[1:], 1):
        diff = sum(abs(a - b) for a, b in zip(cur, last)) / len(cur)
        if diff > 1.2:            # visible movement vs the last "changed" frame
            times.append(i / 4.0)
            last = cur
    times.append(dur)
    longest = max(b - a for a, b in zip(times, times[1:]))
    info.append(f"picture changes {len(times) - 2}, longest still part {longest:.1f} s")
    if longest > 3.5:
        fails.append(f"picture nearly still for {longest:.1f} s — add a push-in, flicker, cut or movement every ≤ 2.5 s")
    elif longest > 2.5:
        warns.append(f"picture nearly still for {longest:.1f} s (aim ≤ 2.5 s)")

    if torko or hashi:   # editing v2 (owner 23 Dec 2026): a new shot (cut / full-screen graphic) every few seconds, not one long two-shot
        cuts = [0.0]
        for i in range(1, len(fr)):
            if sum(abs(a - b) for a, b in zip(fr[i], fr[i - 1])) / len(fr[i]) > 16 and i / 4.0 - cuts[-1] >= 0.75:
                cuts.append(i / 4.0)
        shot = max(b - a for a, b in zip(cuts, cuts[1:] + [dur]))
        info.append(f"shots {len(cuts)} ({dur / len(cuts):.1f} s each), longest shot {shot:.1f} s")
        if dur / len(cuts) > 4.0 or shot > 6.0:
            fails.append(f"too few cuts: {len(cuts)} shots, longest {shot:.1f} s — need a new shot every ≤ 4 s on average, none > 6 s (rules/torko-series.md §4a)")

    out = run(["ffmpeg", "-hide_banner", "-i", f, "-ss", str(max(dur - 0.1, 0)), "-i", f,
               "-filter_complex", "[0:v]trim=end_frame=1,setpts=PTS-STARTPTS[a];[1:v]trim=end_frame=1,setpts=PTS-STARTPTS[b];[a][b]ssim",
               "-f", "null", "-"])
    m = re.search(r"All:([\d.]+)", out)
    if m:
        s = float(m.group(1))
        info.append(f"loop similarity {s:.2f}")
        if s < 0.45:
            warns.append(f"last frame looks very different from frame 1 (SSIM {s:.2f}) — end on the same room/window so the loop feels seamless")

    print("RETENTION CHECK:", f)
    for x in info:
        print("  ·", x)
    for x in warns:
        print("  WARN:", x)
    for x in fails:
        print("  FAIL:", x)
    print("RESULT:", "FAIL" if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    files = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(files) != 1:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(files[0], "--torko" in sys.argv, "--hashi" in sys.argv))
