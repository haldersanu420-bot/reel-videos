#!/usr/bin/env python3
"""Scored soundtrack for a finished cartoon reel (owner 23 Dec 2026: music + sound effects must pull people in).
The voice stays EXACTLY as rendered; only the music and the effects are replaced. Rules: rules/torko-series.md §4খ.

Usage: python3 tools/soundtrack.py mix.json cartoon.json in.mp4 out.mp4      (picture is copied, not re-encoded)

mix.json: {
 "music": "/path/music.mp3",
 "sections": [{"at": 0, "src": 8.0, "under": 10}, ...]   video second -> second in the music file (use the music's bar lines);
        "under" = how many dB the music sits below the voice in the speech band (10 = lively, 13 = calm);
        "stop": 0.25 = silence just before this section, so the next hit lands hard; "fade": seconds of fade-in
 "music_db": -8,   whole music bed up/down (default -8 = soft, owner's taste; don't go above)
 "sfx": [{"f": "impact.mp3" | "pop_real", "at": 7.92, "db": -8, "align": "peak"|"start"|"end", "len": 1.0, "rate": 1.0}, ...]
        peak = its loudest moment lands on "at"; db = its peak level next to the voice peak
}  Relative files are looked up next to mix.json, bare names in music/sfx/."""
import importlib.util, json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfiltfilt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
def load(f, rate=1.0):
    af = [] if rate == 1.0 else ["-af", f"asetrate={int(SR*rate)},aresample={SR}"]
    raw = subprocess.check_output(["ffmpeg", "-v", "fatal", "-i", f, "-vn", "-ac", "2", "-ar", str(SR), *af, "-f", "f32le", "-"])
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def filt(x, lo, hi, kind="band"):
    return sosfiltfilt(butter(2, [lo, hi] if kind == "band" else (lo or hi), kind, fs=SR, output="sos"), x, axis=0).astype(np.float32)
db = lambda v: 10 ** (v / 20)
rms = lambda x: float(np.sqrt(np.mean(x ** 2)) + 1e-9)

def main(mixf, specf, vin, vout):
    mix = json.load(open(mixf)); base = os.path.dirname(os.path.abspath(mixf))
    sp = importlib.util.spec_from_file_location("cr", os.path.join(ROOT, "tools", "cartoon_reel.py")); cr = importlib.util.module_from_spec(sp); sp.loader.exec_module(cr)
    v, _, sents = cr.build_audio(json.load(open(specf)))
    n = int(len(v) / cr.SR * SR)
    v = np.interp(np.arange(n) / SR, np.arange(len(v)) / cr.SR, v).astype(np.float32)
    voice = np.stack([v, v], 1)
    # voice envelope 0..1 (slow release) -> gentle ducking of the music, only in the speech band
    a = np.abs(v); k = int(.02 * SR); e = np.sqrt(np.convolve(a ** 2, np.ones(k) / k, "same")); e = np.clip(e / (np.percentile(e, 90) + 1e-9), 0, 1)
    hop = 441; g = e[::hop]; s = np.zeros_like(g); cur = 0
    for i, x in enumerate(g):
        cur = x if x > cur else cur * .93 + x * .07
        s[i] = cur
    duck = np.interp(np.arange(n), np.arange(len(s)) * hop, s)[:, None]
    m = load(mix["music"] if os.path.isabs(mix["music"]) else os.path.join(base, mix["music"]))
    low, mid, hi = filt(m, None, 160, "low"), filt(m, 160, 3500), filt(m, 3500, None, "high")
    m = low * .75 + mid + hi * 1.5                      # phone speakers: a little less sub, more sparkle
    bed = np.zeros((n, 2), np.float32); secs = mix["sections"]
    vb = filt(voice, 300, 3500)
    for i, sec in enumerate(secs):
        t0 = sec["at"]; t1 = secs[i + 1]["at"] - secs[i + 1].get("stop", 0) if i + 1 < len(secs) else n / SR
        x0, x1 = int(t0 * SR), min(int(t1 * SR), n); seg = m[int(sec["src"] * SR):][:x1 - x0].copy(); L = len(seg)
        if not L: continue
        seg *= rms(vb[x0:x0 + L]) / rms(filt(seg, 300, 3500)) * db(-sec.get("under", 11))
        pk = np.percentile(np.abs(seg), 99.5)
        if pk > .5: seg *= .5 / pk                      # bass-heavy bars never swamp the voice
        fi = int(max(.004, sec.get("fade", 0)) * SR); fo = int(.03 * SR)
        seg[:fi] *= np.linspace(0, 1, fi)[:, None]; seg[-fo:] *= np.linspace(1, 0, fo)[:, None]
        bed[x0:x0 + L] += seg
    mb = filt(bed, 300, 3500); bed = (bed - mb) * (1.1 - .1 * duck) + mb * (1.3 - .3 * duck)   # music swells between words
    bed *= db(mix.get("music_db", -8))                    # owner 23 Dec 23:56: louder than this feels too loud
    print(f"  music bed vs voice, all frequencies: {20*np.log10(rms(bed)/rms(voice)):.1f} dB")
    fx = np.zeros((n + SR * 4, 2), np.float32); vp = np.percentile(a, 99.9)
    for c in mix["sfx"]:
        f = os.path.join(base, c["f"]) if c["f"].endswith((".mp3", ".wav", ".ogg")) else os.path.join(ROOT, "music", "sfx", c["f"] + ".ogg")
        x = load(f, c.get("rate", 1.0)); x /= np.abs(x).max() + 1e-9
        big = np.abs(x).max(1); st = int(np.argmax(big > .04)); x, big = x[st:], big[st:]
        if c.get("len"): x = x[:int(c["len"] * SR)]
        fo = min(int(.08 * SR), len(x)); x[-fo:] *= np.linspace(1, 0, fo)[:, None]
        al = c.get("align", "peak"); off = {"peak": int(np.argmax(big[:len(x)])), "start": 0, "end": len(x)}[al]
        p = int(c["at"] * SR) - off
        if p < 0: x = x[-p:]; p = 0
        fx[p:p + len(x)] += x[:len(fx) - p] * vp * db(c.get("db", -8))
    out = voice + bed + fx[:n]
    out[-int(.02 * SR):] *= np.linspace(1, 0, int(.02 * SR))[:, None]
    for sx in sents:                                     # report: is every line clearly above the music + effects?
        q = slice(int(sx["s"] * SR), int(sx["e"] * SR)); o = filt((bed + fx[:n])[q], 300, 3500)
        r = 20 * np.log10(rms(vb[q]) / rms(o)); print(f"  {sx['s']:5.1f}s voice over music+sfx {r:4.1f} dB" + ("  <-- LOW, raise 'under' or cut sfx" if r < 12 else ""))
    raw = vout + ".f32"; out.astype(np.float32).tofile(raw)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vin, "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", raw, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", f"acompressor=threshold=0.35:ratio=2:attack=8:release=120:makeup=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample={SR}", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", vout], check=True)
    os.remove(raw); bed.tofile(vout + ".bed.f32") if "--stems" in sys.argv else None; print("OK", vout)
if __name__ == "__main__":
    if len(sys.argv) < 5: sys.exit(__doc__)
    main(*sys.argv[1:5])
