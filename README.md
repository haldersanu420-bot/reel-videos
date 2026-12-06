# reel-videos

Hosting + render toolkit for the Bengali YouTube Shorts agents.

- `tools/render_reel.py project.json out.mp4` — renders a 1080x1920 reel with Ken Burns scenes, Hind Siliguri Bengali subtitles, hook text, CTA, voice + soft music bed. See `examples/project.json`.
- `fonts/` — Hind Siliguri (OFL).
- `videos/` — finished MP4s. Public raw link for YouTube upload:
  `https://raw.githubusercontent.com/haldersanu420-bot/reel-videos/main/videos/<file>.mp4`
- `tools/tts.py "<text>" out.mp3 [bn-IN-BashkarNeural|bn-IN-TanishaaNeural]` — free Microsoft Bengali voice (needs speech.platform.bing.com allowed). Also writes `out.mp3.words.json` (time of every word); `render_reel.py` then uses it automatically for exact scene cuts and word-by-word highlighted (karaoke) subtitles. Keep the words file next to the mp3.
- `tools/watermark.py apply in.mp4 out.mp4` — MUST be the last step on every reel before upload (owner's copyright rule): burns in the corner badge (horse logo + © শুভ্রনীল হালদার) and the moving faint mark. `check out.mp4 sheet.png` makes a frame sheet to look at. Logo: assets/logo_horse.svg (+ logo_horse_full.svg with name).
- `tools/gen_image.py "<English scene prompt>" out.png [seed]` — free AI scene image (Pollinations), watermark cropped, 1080x1920. Use the same seed range within one reel for a consistent look. Falls back: draw SVG.
- `music/` — royalty-free tracks (Kevin MacLeod, CC BY 4.0); credit line in `music/CREDITS.md` must go in the description. Pick by mood; set "music": "../music/<file>" (path relative to project.json) or copy next to it.
- No emoji in on-screen text (no emoji font).

**Agents: read `CLAUDE.md` first — it holds the core rules (do / do not) and a table of which `rules/*.md` files your role must also read.**
