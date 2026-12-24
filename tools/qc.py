#!/usr/bin/env python3
"""Automatic quality check before upload — free (ffprobe + ffmpeg only). Owner approved 6 Dec 2026.

Run it on the FINAL watermarked MP4, right before push/upload, after the 3-frame visual check:
  python3 tools/qc.py videos/<YYYY-MM-DD>-<slug>.mp4            # Shorts (9:16) — checks 7–20 s (9 Dec)
  python3 tools/qc.py videos/<file>.mp4 --torko                  # morning debate reel — checks 25–45 s
  python3 tools/qc.py videos/<file>.mp4 --hashi                  # 7-day comedy reel — checks 12–32 s
  python3 tools/qc.py videos/<file>.mp4 --long                   # LONG (16:9) — checks 2:30–4:30

It checks what a person easily misses:
  size/aspect, frame rate, audio present, length, black frames, frozen picture,
  silent start (the hook must speak at once), loudness (YouTube ≈ -14 LUFS) and peaks.

Exit code 0 = PASS (warnings may be listed), 1 = FAIL → fix and render again; never upload a FAIL.
A WARN is a judgement call: look at it, write one line in the log if you post anyway.
"""
import json, re, subprocess, sys

SHORT = dict(size=(1080, 1920), dur=(7.0, 20.0))   # 9 Dec 2026: ghost-series Shorts 8–20 s (rules/bhoot-series.md §3)
TORKO = dict(size=(1080, 1920), dur=(25.0, 45.0))  # 17 Dec 2026: morning debate reels (rules/torko-series.md)
HASHI = dict(size=(1080, 1920), dur=(12.0, 32.0))  # 24 Dec 2026: 7-day comedy reels (rules/hashi-series.md)
LONG = dict(size=(1920, 1080), dur=(150.0, 270.0))


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.stdout + p.stderr


def probe(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path])
    return json.loads(out)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        sys.exit(2)
    path, long_ = args[0], "--long" in sys.argv
    spec = LONG if long_ else TORKO if "--torko" in sys.argv else HASHI if "--hashi" in sys.argv else SHORT
    fails, warns, info = [], [], []

    meta = probe(path)
    v = next((s for s in meta["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in meta["streams"] if s["codec_type"] == "audio"), None)
    dur = float(meta["format"].get("duration", 0))
    if not v:
        print("FAIL: no video stream"); sys.exit(1)
    w, h = int(v["width"]), int(v["height"])
    num, den = (int(x) for x in v.get("avg_frame_rate", "0/1").split("/"))
    fps = num / den if den else 0
    info.append(f"{w}x{h}, {fps:.0f} fps, {dur:.1f} s, audio={'yes' if a else 'NO'}")

    if (w, h) != spec["size"]:
        fails.append(f"size {w}x{h}, expected {spec['size'][0]}x{spec['size'][1]} ({'LONG 16:9' if long_ else 'Shorts 9:16'})")
    if fps < 23:
        fails.append(f"frame rate {fps:.1f} is too low")
    if not a:
        fails.append("no audio stream")
    lo, hi = spec["dur"]
    if dur > hi and long_:
        # LONG = owner's own recording; it is never cut or sped up, so this is only a note.
        warns.append(f"long: {dur:.1f} s (plan 3–4 min); owner voice decides the length — never cut/speed it")
    elif dur > hi + 0.5:
        fails.append(f"too long: {dur:.1f} s (max {hi:.0f}) — cut lines, never speed up the voice")
    elif dur > hi:
        warns.append(f"just over the limit: {dur:.1f} s — cut a few words if easy")
    elif dur < lo:
        warns.append(f"short: {dur:.1f} s (normal ≥ {lo:.0f})")

    # Picture: black frames and frozen picture (one decode pass).
    vf = "blackdetect=d=0.4:pix_th=0.08,freezedetect=n=0.001:d=2.5"
    out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-an", "-vf", vf, "-f", "null", "-"])
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", out)
    for s, e in blacks:
        fails.append(f"black picture {float(s):.1f}–{float(e):.1f} s")
    fstarts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", out)]
    fends = [float(x) for x in re.findall(r"freeze_end: ([\d.]+)", out)] + [dur]
    for s, e in zip(fstarts, fends):
        (fails if e - s >= 5 else warns).append(f"picture does not move {s:.1f}–{e:.1f} s ({e - s:.1f} s)")

    if a:
        # Silent start: the hook must be heard within the first 0.8 s.
        out = run(["ffmpeg", "-hide_banner", "-nostats", "-t", "3", "-i", path, "-vn",
                   "-af", "silencedetect=n=-40dB:d=0.3", "-f", "null", "-"])
        ms = re.search(r"silence_start: (-?[\d.]+)", out)
        if ms and float(ms.group(1)) <= 0.05:
            me = re.search(r"silence_end: ([\d.]+)", out)
            first = float(me.group(1)) if me else 3.0
            if first > 0.8:
                warns.append(f"silent start: first sound at {first:.1f} s{'+' if not me else ''} (hook should start at once)")
        # Long silences anywhere (dead air).
        out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn",
                   "-af", "silencedetect=n=-45dB:d=2", "-f", "null", "-"])
        for s, e in re.findall(r"silence_start: ([\d.]+).*?silence_end: ([\d.]+)", out, re.S):
            if float(s) > 0.05:
                warns.append(f"dead air {float(s):.1f}–{float(e):.1f} s")
        # Loudness (EBU R128). YouTube/FB normalise to about -14 LUFS.
        out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn",
                   "-af", "ebur128=peak=true", "-f", "null", "-"])
        summ = out[out.rfind("Summary:"):] if "Summary:" in out else ""
        mi = re.search(r"I:\s+(-?[\d.]+) LUFS", summ)
        mp = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", summ)
        if mi:
            lufs = float(mi.group(1))
            info.append(f"loudness {lufs:.1f} LUFS")
            if lufs < -20 or lufs > -10:
                fails.append(f"loudness {lufs:.1f} LUFS (should be about -14)")
            elif lufs < -16.5 or lufs > -12:
                warns.append(f"loudness {lufs:.1f} LUFS (target -14)")
        if mp and mp.group(1) != "-inf":
            peak = float(mp.group(1))
            info.append(f"true peak {peak:.1f} dBFS")
            if peak > -0.5:
                warns.append(f"true peak {peak:.1f} dBFS (may clip; target ≤ -1.5)")

    print("QC", path)
    print("  " + "; ".join(info))
    for x in fails:
        print("  FAIL:", x)
    for x in warns:
        print("  WARN:", x)
    print("RESULT:", "FAIL" if fails else ("PASS with warnings" if warns else "PASS"))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
