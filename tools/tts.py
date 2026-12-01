#!/usr/bin/env python3
"""Free Bengali voiceover with Microsoft Edge neural voices.

Usage: python3 tools/tts.py "<Bengali text>" out.mp3 [voice] [rate]
  voice: bn-IN-BashkarNeural (male, default) | bn-IN-TanishaaNeural (female)
  rate:  e.g. "+8%" (default) for a slightly faster, reel-friendly pace
Needs: pip install --break-system-packages edge-tts, and the network setting that allows
speech.platform.bing.com. Trusts the session proxy CA bundle when present.
"""
import asyncio, os, ssl, sys

CA = "/root/.ccr/ca-bundle.crt"
if os.path.exists(CA):
    _orig = ssl.create_default_context

    def _ctx(*a, **k):
        c = _orig(*a, **k)
        c.load_verify_locations(CA)
        return c

    ssl.create_default_context = _ctx

import edge_tts  # noqa: E402


async def main(text, out, voice="bn-IN-BashkarNeural", rate="+8%"):
    await edge_tts.Communicate(text, voice, rate=rate).save(out)
    print("OK", out)


if __name__ == "__main__":
    asyncio.run(main(*sys.argv[1:5]))
