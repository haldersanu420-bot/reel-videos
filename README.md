# reel-videos

Render toolkit and file host for the automated Bengali reel team (channel "Shouvranil Halder", series "রায়বাড়ির গল্প").

**Agents: read `CLAUDE.md` first.** It holds the core rules (what never to do, who does what) and a table of which `rules/*.md` files your role must also read; together they hold every rule. This README only says what the tools are.

## Main pipeline (default since 2 Dec 2026): cartoon reels

1. **Spec** a reel as JSON: scenes, characters, dialogue, headline, props, music, sfx. Full example: `examples/cartoon_project.json`. Spec rules: `references/cartoon-style.md`. Cast and voices: `references/series-bible.md`. Format reference: `references/style-reference.md`.
2. **Preview** a few frames first (needs 2 or more frame numbers):
   `python3 tools/cartoon_reel.py cartoon.json raw.mp4 --frames 0,50,120 sheet.png`
3. **Render** to a raw file:
   `python3 tools/cartoon_reel.py cartoon.json raw.mp4`
   - Shorts: 1080x1920 (default). Long videos: `"aspect": "16:9"` in the spec gives 1920x1080.
   - Voice: free Microsoft edge-tts by default, or per-line `"audio"` clips (ElevenLabs Shorts, or the owner's own recording for long videos in `voice/<id>.mp3`).
4. **Watermark** (mandatory, last step before any upload):
   `python3 tools/watermark.py apply raw.mp4 videos/<YYYY-MM-DD>-<slug>.mp4`
   then check it: `python3 tools/watermark.py check videos/<file>.mp4 /tmp/wm.png`
5. **Thumbnail**: `python3 tools/thumbnail.py thumb.json thumbnails/<name>.jpg` (1280x720; Shorts use `"layout":"center"`, long videos full width). Keep the spec JSON next to the JPG.
6. **Host** the MP4 for upload by pushing it to `videos/`. Public raw link:
   `https://raw.githubusercontent.com/haldersanu420-bot/reel-videos/main/videos/<file>.mp4`
   Delete the MP4 again once every platform has it (never delete anything in `voice/`).

## Backup path (only if the cartoon renderer cannot run)

- `tools/tts.py "<text>" out.mp3 [voice] [rate]` — free Microsoft Bengali voice; also writes `out.mp3.words.json` with word timings.
- `tools/render_reel.py project.json out.mp4` — older Ken Burns renderer with karaoke subtitles. Use drawn SVG scenes. Example: `examples/project.json`.
- `tools/gen_image.py` — old AI-image helper (Pollinations). **Not used any more**: the rules say no AI images.

## Folders

| Folder | What it holds |
|---|---|
| `tools/` | renderers, watermark, thumbnail, TTS |
| `fonts/` | Hind Siliguri (OFL) Bengali font |
| `music/` | Kevin MacLeod tracks (CC BY 4.0); exact credit line in `music/CREDITS.md` must go in every description. `music/sfx/` = CC0 sounds and ambience loops |
| `assets/` | horse logo and watermark images |
| `scripts/` | long-video scripts (`<id>-<slug>.md`) with the owner's VOICE TEXT |
| `voice/` | owner's own recordings for long videos (`voice/L1.mp3` …) |
| `thumbnails/` | thumbnail JPGs and their specs |
| `videos/` | finished MP4s, only until they are posted |
| `log/` | old work-log entries (`archive-YYYY-MM.md`); the live log is in agent memory |
| `connector/` | Gemini connector (Cloudflare Worker `reel-videos`) |

No emoji in on-screen text (no emoji font).
