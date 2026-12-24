#!/usr/bin/env python3
"""Tighten voice clips for comedy (free): cut the tag/laugh noise before the first word, long gaps and the silent tail; word times follow.
Usage: python3 tools/tighten.py <folder>  (l0.mp3 + l0.json … -> overwrites both; keeps l0.orig.mp3)   gap kept inside a line = 0.16 s,
or per line in <folder>/gaps.json, e.g. {"1": 0.4} (a held pause before a punch word)."""
import glob, json, os, re, shutil, subprocess, sys
W = os.path.abspath(sys.argv[1]); gaps = json.load(open(W + "/gaps.json")) if os.path.exists(W + "/gaps.json") else {}
tot = 0
for f in sorted(glob.glob(W + "/l*.json")):
    i = re.findall(r"l(\d+)\.json$", f)[0]; mp = f"{W}/l{i}.mp3"; org = f"{W}/l{i}.orig.mp3"; oj = f"{W}/l{i}.orig.json"
    if not os.path.exists(org): shutil.copy(mp, org); shutil.copy(f, oj)
    ws = json.load(open(oj)); d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", org]))
    e = subprocess.run(["ffmpeg", "-i", org, "-af", "silencedetect=n=-38dB:d=0.12", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([-\d.]+)", e)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)] + [d]
    keep = float(gaps.get(i, .16)); a = max(0, ws[0]["start"] - .03); b = d; cuts = []
    for s, t in zip(st, en):
        if t >= d - .05: b = min(b, s + .06)
        elif s > a and t - s > keep + .03: cuts.append((s + keep / 2, t - keep / 2))
        elif s <= a < t: a = max(a, t - .03)
    seg, x = [], a
    for s, t in cuts: seg.append((x, s)); x = t
    seg.append((x, b))
    fl = ";".join(f"[0]atrim={s:.3f}:{t:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.004,afade=t=out:st={max(0, t-s-.006):.3f}:d=0.006[a{k}]" for k, (s, t) in enumerate(seg))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", org, "-filter_complex", fl + ";" + "".join(f"[a{k}]" for k in range(len(seg))) + f"concat=n={len(seg)}:v=0:a=1", "-b:a", "192k", mp], check=True)
    def mp_t(t):
        o = 0
        for s, u in seg:
            if t <= s: return o
            if t < u: return o + t - s
            o += u - s
        return o
    out = [{**w, "start": round(mp_t(w["start"]), 3), "end": round(max(mp_t(w["end"]), mp_t(w["start"]) + .05), 3)} for w in ws]
    json.dump(out, open(f, "w"), ensure_ascii=False); n = sum(t - s for s, t in seg); tot += n; print(f"l{i} {d:.2f} -> {n:.2f} s")
print(f"voice total {tot:.1f} s")
