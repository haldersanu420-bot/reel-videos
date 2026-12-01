#!/usr/bin/env python3
"""Render a vertical Bengali reel (1080x1920) from a project JSON.

Usage:  python3 tools/render_reel.py project.json out.mp4

project.json:
{
  "voice": "voice.mp3",            # optional; if missing, a silent track of "duration" seconds is used
  "duration": 40,                   # used only when there is no voice
  "music": "auto",                 # "auto" = soft generated pad, null = none, or a path to a royalty-free file
  "hook_text": "১ লাখ টাকা: গয়না না FD?",   # big text on the first frame (shown for the first 3 s)
  "scenes": [ {"image": "s1.png", "text": "subtitle chunk(s) spoken during this scene"}, ... ],
  "cta": "ফলো করো"               # optional, shown in the last 2.5 s
}
Scene durations are split in proportion to the length of each scene's text, so the
subtitles follow the voice. Each scene text is split into 2-5 word subtitle chunks.
Images can be any size; they are cropped to 9:16 and slowly zoomed (Ken Burns).
"""
import json, os, subprocess, sys, tempfile, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "fonts")
W, H, FPS = 1080, 1920, 30


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-3000:])
        raise SystemExit(f"command failed: {cmd[0]}")
    return r.stdout


def duration(path):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                      "-of", "csv=p=0", path]).strip())


def ts(t):
    h, rem = divmod(t, 3600); m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def chunks(text, max_words=4):
    words = text.split()
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= max_words or re.search(r"[।?!,]$", w):
            out.append(" ".join(cur)); cur = []
    if cur:
        out.append(" ".join(cur))
    return out


def esc(t):
    return t.replace("{", "(").replace("}", ")").replace("\n", "\\N")


def main(proj_path, out_path):
    base = os.path.dirname(os.path.abspath(proj_path))
    p = json.load(open(proj_path, encoding="utf-8"))
    P = lambda f: f if os.path.isabs(f) else os.path.join(base, f)
    tmp = tempfile.mkdtemp()

    voice = P(p["voice"]) if p.get("voice") else None
    total = duration(voice) + 0.6 if voice else float(p.get("duration", 30))
    scenes = p["scenes"]
    weights = [max(len(s.get("text", "")), 8) for s in scenes]
    lens = [total * w / sum(weights) for w in weights]

    # Word timings written by tools/tts.py (voice.mp3.words.json) -> exact scene cuts + word-by-word subtitles
    words = []
    wpath = voice + ".words.json" if voice else None
    if wpath and os.path.exists(wpath):
        try:
            words = [w for w in json.load(open(wpath, encoding="utf-8")) if str(w.get("text", "")).strip()]
        except Exception:
            words = []
    if words:
        counts = [max(len(s.get("text", "").split()), 1) for s in scenes]
        tot = sum(counts)
        cuts, acc = [0.0], 0
        for c in counts[:-1]:
            acc += c
            k = min(int(round(acc / tot * len(words))), len(words) - 1)
            cuts.append(words[k]["start"])
        cuts.append(total)
        new = [max(cuts[i + 1] - cuts[i], 0.5) for i in range(len(scenes))]
        lens = [x * total / sum(new) for x in new]

    # 1) per-scene Ken Burns clips
    clips = []
    for i, (s, d) in enumerate(zip(scenes, lens)):
        frames = int(d * FPS) + 1
        zin = i % 2 == 0
        z = f"min(1+0.0009*on,1.15)" if zin else f"max(1.15-0.0009*on,1.0)"
        vf = (f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},"
              f"format=yuv420p")
        c = os.path.join(tmp, f"c{i}.mp4")
        run(["ffmpeg", "-y", "-loop", "1", "-i", P(s["image"]), "-vf", vf, "-t", f"{d:.3f}",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-an", c])
        clips.append(c)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
    silent = os.path.join(tmp, "video.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent])

    # 2) ASS subtitles: hook, synced chunks, CTA
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: Sub,Hind Siliguri,82,&H00FFFFFF,&H0000FFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,2,70,70,430,1",
           "Style: SubK,Hind Siliguri,84,&H0000E5FF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,2,70,70,430,1",
           "Style: Hook,Hind Siliguri,104,&H0000E5FF,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,0,0,3,16,0,8,60,60,260,1",
           "Style: Cta,Hind Siliguri,86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H961E1EDC,-1,0,0,0,100,100,0,0,3,18,0,5,80,80,0,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    if p.get("hook_text"):
        ass.append(f"Dialogue: 1,{ts(0)},{ts(3.0)},Hook,,0,0,0,,{{\\fad(0,250)}}{esc(p['hook_text'])}")
    t = 0.0
    if words:
        # 2-4 word lines; the word being spoken turns yellow (karaoke)
        lines, cur = [], []
        for i, w in enumerate(words):
            cur.append(w)
            gap = words[i + 1]["start"] - w["end"] if i + 1 < len(words) else 9
            if len(cur) >= 4 or gap > 0.35 or (len(cur) >= 3 and len("".join(x["text"] for x in cur)) > 16):
                lines.append(cur); cur = []
        if cur:
            lines.append(cur)
        for j, ln in enumerate(lines):
            st = ln[0]["start"]
            en = lines[j + 1][0]["start"] if j + 1 < len(lines) else min(ln[-1]["end"] + 0.6, total)
            parts, prev = [], st
            for k, w in enumerate(ln):
                nxt = ln[k + 1]["start"] if k + 1 < len(ln) else en
                lead = max(int(round((w["start"] - prev) * 100)), 0)
                dur = max(int(round((nxt - w["start"]) * 100)), 1)
                if lead:
                    parts.append(f"{{\\k{lead}}}")
                parts.append(f"{{\\k{dur}}}{esc(w['text'])} ")
                prev = nxt
            ass.append(f"Dialogue: 0,{ts(st)},{ts(en)},SubK,,0,0,0,,{{\\fscx92\\fscy92\\t(0,100,\\fscx100\\fscy100)}}{''.join(parts).strip()}")
    for s, d in ([] if words else zip(scenes, lens)):
        parts = chunks(s.get("text", ""))
        if parts:
            pw = [max(len(x), 4) for x in parts]
            for x, w in zip(parts, pw):
                dd = d * w / sum(pw)
                ass.append(f"Dialogue: 0,{ts(t)},{ts(t+dd)},Sub,,0,0,0,,{{\\fscx92\\fscy92\\t(0,120,\\fscx100\\fscy100)}}{esc(x)}")
                t += dd
        else:
            t += d
    if p.get("cta"):
        ass.append(f"Dialogue: 1,{ts(max(total-2.5,0))},{ts(total)},Cta,,0,0,0,,{{\\fad(200,0)}}{esc(p['cta'])}")
    assf = os.path.join(tmp, "subs.ass")
    open(assf, "w", encoding="utf-8").write("\n".join(ass) + "\n")

    # 3) audio: voice + music bed
    inputs, filt, maps = ["-i", silent], [], []
    idx = 1
    if voice:
        inputs += ["-i", voice]; filt.append(f"[{idx}:a]aresample=44100,volume=1.0[v]"); idx += 1
    else:
        inputs += ["-f", "lavfi", "-t", f"{total}", "-i", "anullsrc=r=44100:cl=stereo"]; filt.append(f"[{idx}:a]anull[v]"); idx += 1
    music = p.get("music", "auto")
    if music == "auto":
        pad = ("aevalsrc='0.05*sin(2*PI*220*t)*(0.6+0.4*sin(2*PI*0.1*t))+0.04*sin(2*PI*277.18*t)+0.035*sin(2*PI*329.63*t)"
               "|0.05*sin(2*PI*220.5*t)+0.04*sin(2*PI*277.5*t)+0.035*sin(2*PI*330*t)':s=44100")
        inputs += ["-f", "lavfi", "-t", f"{total}", "-i", pad]
        filt.append(f"[{idx}:a]lowpass=f=1200,volume={0.35 if voice else 1.0},afade=t=out:st={max(total-1.5,0)}:d=1.5[m]"); idx += 1
        filt.append("[v][m]amix=inputs=2:duration=first:normalize=0[a]")
    elif music:
        inputs += ["-stream_loop", "-1", "-i", P(music)]
        filt.append(f"[{idx}:a]volume={0.12 if voice else 0.8},afade=t=out:st={max(total-1.5,0)}:d=1.5[m]"); idx += 1
        filt.append("[v][m]amix=inputs=2:duration=first:normalize=0[a]")
    else:
        filt.append("[v]anull[a]")
    vf = f"ass={assf}:fontsdir={FONTS}"
    run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filt) + f";[0:v]{vf}[vo]",
         "-map", "[vo]", "-map", "[a]", "-t", f"{total:.3f}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", str(FPS),
         "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out_path])
    print(f"OK {out_path} {total:.1f}s {os.path.getsize(out_path)/1e6:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
