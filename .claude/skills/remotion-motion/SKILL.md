---
name: remotion-motion
description: Add or change effects in the Remotion motion layer that sits on top of the cartoon reels (remotion/src/MotionLayer.tsx, tools/motion_layer.py). Use when planning motion.json for a reel, or when adding a new pop-up, tape, callout, zoom, sound or other effect.
---

# Remotion motion layer (our own, kept small)

The rules for using it are in `rules/shorts-make.md` step 7a (Shorts) and `rules/long-video.md` step 4. Read those first. This file covers how to change the code.

Owner's rule (6 Dec 2026): keep the repo small. Do not install the Remotion skill pack (`npx skills add remotion-dev/skills`, about 2 MB of guides we do not use) or other skill packs. Add only what a task needs, as a short note here or in `guides/`.

## Where things are

- `remotion/src/MotionLayer.tsx`: every effect, the safe box (`SAFE_PORTRAIT`, `SAFE_LANDSCAPE`) and the zoom cap (`MAX_ZOOM` 1.08).
- `remotion/src/types.ts`: the motion.json format. A new effect type goes here and in `TYPES` in `tools/motion_layer.py`.
- `tools/motion_layer.py`: checks the plan, copies the reel and sounds into `remotion/public/_job/` (deleted after), and renders. `--stills 1.2,14` makes PNGs only.
- `examples/motion_project.json`: a tested plan for `examples/cartoon_project.json`.

## Remotion rules that matter here

- Drive every animation from `useCurrentFrame()` with `interpolate()` or `spring()`. CSS `transition`, `animation` and Tailwind animation classes do not render.
- Get `fps` from `useVideoConfig()` and write times as `seconds * fps`.
- Put a time-limited overlay in a `<Sequence from=… durationInFrames=… layout="none">`, so its frame starts at 0.
- Use `random("seed")` from `remotion`, never `Math.random()`: every frame must render the same way every time.
- Files come from `public/` through `staticFile()`. The Bengali font is `public/HindSiliguri-Bold.ttf`. Hindi uses `@fontsource/noto-sans-devanagari`.
- Media: `<Video>` and `<Audio>` from `@remotion/media`.
- Sounds: only `music/sfx/*.ogg` (credited). Never remotion.media or other internet sounds.

Short guides, only if needed: `guides/timing.md` (easing, springs), `guides/sequencing.md`, `guides/text-highlights.md`, `guides/audio.md` (volume, trimming), `guides/local-fonts.md`, `guides/measuring-text.md`. Full docs: https://www.remotion.dev/docs

## After a change

1. `cd remotion && npx tsc --noEmit && npx eslint src`
2. `python3 tools/motion_layer.py examples/motion_project.json <a cartoon reel> /tmp/ml --stills <times>`. Look at every still: no face, bubble, headline or caption covered, Bengali text joined correctly.
3. Push (CLAUDE.md §10). Commit nothing from `node_modules/`, `out/` or `public/_job/` (`remotion/.gitignore`).
