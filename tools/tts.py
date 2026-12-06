#!/usr/bin/env python3
"""Free Bengali voiceover with Microsoft Edge neural voices.

Usage: python3 tools/tts.py "<Bengali text>" out.mp3 [voice] [rate]
  voice: bn-IN-BashkarNeural (male, default) | bn-IN-TanishaaNeural (female)
  rate:  e.g. "+8%" (default) for a slightly faster, reel-friendly pace
Also writes out.mp3.words.json: the time of every spoken word
([{"start": s, "end": s, "text": "..."}]). tools/render_reel.py picks it up
automatically and shows word-by-word highlighted subtitles in perfect sync.
Needs: pip install --break-system-packages edge-tts, and the network setting that allows
speech.platform.bing.com. Trusts the session proxy CA bundle when present.
"""
import asyncio, json, os, ssl, sys

CA = "/root/.ccr/ca-bundle.crt"
PROXY = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")  # cloud sessions reach the TTS host only via the proxy
if os.path.exists(CA):
    _orig = ssl.create_default_context

    def _ctx(*a, **k):
        c = _orig(*a, **k)
        c.load_verify_locations(CA)
        return c

    ssl.create_default_context = _ctx

import edge_tts  # noqa: E402


async def main(text, out, voice="bn-IN-BashkarNeural", rate="+8%"):
    words = []
    try:
        com = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary", proxy=PROXY)
    except TypeError:  # older edge-tts without the boundary option
        com = edge_tts.Communicate(text, voice, rate=rate, proxy=PROXY)
    with open(out, "wb") as f:
        async for ch in com.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                s = ch["offset"] / 1e7
                words.append({"start": round(s, 3), "end": round(s + ch["duration"] / 1e7, 3), "text": ch["text"]})
    if words:
        json.dump(words, open(out + ".words.json", "w", encoding="utf-8"), ensure_ascii=False)
    print("OK", out, f"({len(words)} word timings)")


if __name__ == "__main__":
    asyncio.run(main(*sys.argv[1:5]))
