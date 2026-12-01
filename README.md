# reel-videos

Hosting + render toolkit for the Bengali YouTube Shorts agents.

- `tools/render_reel.py project.json out.mp4` — renders a 1080x1920 reel with Ken Burns scenes, Hind Siliguri Bengali subtitles, hook text, CTA, voice + soft music bed. See `examples/project.json`.
- `fonts/` — Hind Siliguri (OFL).
- `videos/` — finished MP4s. Public raw link for YouTube upload:
  `https://raw.githubusercontent.com/haldersanu420-bot/reel-videos/main/videos/<file>.mp4`
- `tools/tts.py "<text>" out.mp3 [bn-IN-BashkarNeural|bn-IN-TanishaaNeural]` — free Microsoft Bengali voice (needs speech.platform.bing.com allowed).
- No emoji in on-screen text (no emoji font).
