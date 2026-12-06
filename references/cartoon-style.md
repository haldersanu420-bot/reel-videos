# কার্টুন স্টাইল — চ্যানেলের ডিফল্ট স্টাইল (owner-approved 2 Dec 2026)

মালিক এই স্টাইল পছন্দ করেছেন, **এখন থেকে প্রতিটা রিল এই স্টাইলে** (`tools/cartoon_reel.py`)।
মোটা কালো বর্ডারের ফ্ল্যাট 2D চরিত্র, বাঙালি ঘর, ওপরে বড় হেডলাইন, চরিত্রের নাম-ট্যাগ, লাল শব্দওয়ালা ডায়লগ বাবল,
নিচে শব্দে শব্দে হলুদ ক্যাপশন, কথার সাথে মুখ নড়া, পপ-ইন জিনিস, ধীরে ক্যামেরা জুম। সব ফ্রি: Python + rsvg-convert + ffmpeg + edge-tts।
AI ছবি (gen_image.py) আর লাগবে না। চরিত্র আমাদের নিজস্ব — অন্য চ্যানেলের চরিত্র কপি নয়।

```
pip install --break-system-packages edge-tts
python3 tools/cartoon_reel.py cartoon.json out.mp4 --frames 30,200,400,600 sheet.png   # quick preview sheet, LOOK at it
python3 tools/cartoon_reel.py cartoon.json videos/<YYYY-MM-DD>-<slug>.mp4               # full render (~1–2 min)
```
Full working example: `examples/cartoon_project.json` (wedding-card APK scam, 50 s). Copy it and change it.
The renderer makes the voice itself (one TTS clip per sentence, pauses trimmed) — no separate voice.mp3 needed.
It also writes `out.mp4.timing.json` (duration, scene times).

## JSON spec
Top level:
- `badge` (small red pill, e.g. "#সাবধান", "#টাকার_শিক্ষা"), `headline`: [white line, big yellow line] — the hook, shown the whole time (max ~18 chars per line).
- `music` (path in `music/`), `music_volume` (0.10–0.13), `rate` (free-voice speed, default "+8%"), `premade_speed` (ElevenLabs tempo, default 1.0 — keep 1.0–1.05, never above 1.08), `pause_scale` (pauses, default 1.0).
- `cast`: id → `{type, label, voice, pitch}`. `narrator` has only voice/pitch.
  - types: `dad` (glasses, grey moustache, sweater, dhoti), `mom` (saree, bun, bindi), `son` (blue t-shirt), `daughter` (kurti, long hair),
    `uncle` (green shirt), `grandma` (white saree, glasses), `man`, `woman`. Override colours with `top_c`, `bottom_c`, `border_c`, `hair`, `glasses`, `moustache`, `bindi`.
  - Keep the SAME cast ids/types for a recurring family so viewers recognise them (বাবা, মা, ছেলে, মেয়ে).
  - Voices: `bn-IN-BashkarNeural` (male; pitch "+22Hz" = young man, "-6Hz" = older man), `bn-IN-TanishaaNeural` (female; good narrator, mom/daughter; pitch "-8Hz" for grandma).
- `scenes`: list, each:
  - `bg`: `room` | `night` | `veranda` | `village` | a hex colour. `dim` 0–0.5 darkens. `zoom`: [start, end] (default 1.0→1.06). `focus_y`. `hold`: extra silent seconds.
  - `chars`: `{id, x (100–980), scale (0.8 default), pose: stand|sit|sleep, arm: down|point|up|wave|explain|phone, mood: smile|happy|neutral|worry|sad|angry|shock,
     look: front|down|left|right|up, face: left|right, enter: left|right, tap: word (phone glow when this word is said)}`.
     Max 2 characters standing at x≈300 and x≈790; a single character at x≈540–720.
     Characters automatically look at whoever is speaking; the speaker's mouth moves with the voice.
  - `lines`: `{who, text, bubble: true/false, red: "words to colour red", bubble_text, set: {charId: {mood/arm/look…}}}` — `set` changes a character from that line on (shock = small jump).
     Dialogue of a character → `bubble: true`. Narrator lines have no bubble.
     **No text on faces (owner, 3 Dec):** the renderer places every bubble itself — above the head if there is room under the headline, else beside the head, else under the chin with the tail pointing up — and never on any character's face. Yellow captions start at y 1565 (below floor + name tags) and shrink instead of growing upward. Keep big characters (scale ≥ 0.95 + zoom) away from the headline: their heads can slide under it.
  - `props` (appear with a pop at `at` = seconds from scene start, a word in that scene, or "line:N"; optional `until`, `tap`):
    - `chat` {name, msg, file, x, y, tap} — WhatsApp-style chat card (no brand logos).
    - `popup` {lines[3], red, yes, no, tap} — big phone with a permission popup; a finger presses "yes" on `tap`.
    - `sms` {from, lines[2]} — big phone with a red bank alert + falling ₹ coins.
    - `compare` {good, bad} — ✓ card vs ✗ card (e.g. ".jpg / .pdf" vs ".apk"; any short text).
    - `helpline` {number, sub} — big phone number card.
    - `warning` {x, y, size, border} — red ⚠ + pulsing red frame.
    - `card` {lines, red, size, bg, x, y} — pill info card (amount, date, lesson line).
    - `hearts` {x, y}; `svg` {svg, cx, cy} — any custom SVG drawn by you (no copyrighted logos/characters).
- Bengali text in props must be short. English/digits use font DejaVu Sans automatically only in `chat.file`, `compare`, `helpline`.

## Voice — STORY-TELLING pace, not rushed (owner, 3 Dec — replaces the old "fast" rule); ElevenLabs while free credits last
Owner (3 Dec): reels were told too fast, it didn't feel like a story. Now: natural speed with real pauses (built in: 0.28 s between sentences, 0.5 s on speaker change, 0.75 s on scene change). Free voice: edge-tts `"rate": "+8%"`. Do NOT set rate above +10% or premade_speed above 1.05 to make a script fit — cut words instead. Emotion comes from ElevenLabs tags ([whispering], [shouting], [sad]) and pauses, not speed.
**CHHONDO / rhythm (owner, 3 Dec 14:35):** never one flat speed — fast here, slow there, like a storyteller. The renderer sets a tempo + pauses per line automatically: short panicky/excited dialogue ending "!" or mood shock/angry → fast (×1.08, short pause after); lines starting কিন্তু/অথচ/হঠাৎ/তখনই → slow with a pause before; the twist line (scene `"twist": true`, the line with "মোড়") → slow + 0.7 s pause before; "মনে রেখো"/lesson → calm ×0.93; questions → 0.5 s hang after; long narrator explaining → ×0.96; CTA → ×1.03. Override per line: `"pace": "fast"|"normal"|"slow"|0.95`, `"pause_before": 0.6`, `"pause_after": 0.4`.
Script doctor/producer: write for rhythm — mix very short punchy lines (3–5 words) with one longer explaining line, use "…" for a held pause, mark the twist scene `"twist": true`, and in ElevenLabs text use [whispering]/[excited]/[sad]/[shouting] where the feeling changes.
ElevenLabs (better, more natural) is used ONLY while the free monthly credits last — never buy credits/upgrade:
1. Network check (free): `curl -sS -o /dev/null -w "%{http_code}" https://elevenlabsusercontent.com/` — if curl fails with
   "CONNECT tunnel failed, response 403", the sandbox cannot download ElevenLabs audio → skip ElevenLabs, use edge-tts. Note it in the log.
2. Credits check: ElevenLabs `account_get_usage` → left = character_limit − character_count. Count the characters of all line texts.
   Use ElevenLabs only if left ≥ total + 1500. Otherwise edge-tts.
3. For EACH line: `creative_generate_speech` (model_id `eleven_v4`, `generations_count` 1, one shared flow_id for the reel;
   never call twice for the same line — that charges twice), then ONE `creative_get_flow_run_status` call when done to read
   `media[0].url` and `media[0].words`. Put them on the line: `"audio": {"url": "<media url>", "words": [<words array as given>]}`.
   You can add ElevenLabs v4 tags in the prompt text for emotion, e.g. `[shouting] বাবা, ওটা খুলো না!`, `[whispering]`, `[excited]`.
4. Render as usual. The renderer downloads the clips, keeps natural speed (`"premade_speed": 1.0`), trims pauses and syncs mouths/captions.
   If ANY clip can't be downloaded it prints `WARN … -> free voice for whole reel` and uses edge-tts for everything (never mixed).
   The log line "voice engine: elevenlabs|edge-tts" says which was used — write it in the reel log.
ElevenLabs voice casting (same every reel):
| role | voice_id | name |
|---|---|---|
| narrator | TMEKx8dp8tMyjFHMU2YO | Palak M (Kolkata, upbeat) |
| dad / older man | focRz1Qun8dVsHF20Ca4 | owner's West-Bengal village-uncle voice |
| son / young man | 43eZeUNnv7baPqgMdKGX | Mahtab Sayem |
| mom / woman / daughter | bAflOx3qWJ0dSskWpOUH | Israt |
Keep the `voice`/`pitch` edge-tts fields in cast too (used for fallback).

## Sound effects + retention editing (automatic)
The renderer adds synthesised sound effects (free, no licence): boom + whoosh on the first frame (headline slams in),
whoosh on every scene change, pop on every bubble/prop, ding for chat/SMS, click on taps, buzz + screen shake for warnings,
boom + shake + small jump when someone goes into "shock", coins clinking, error beep on ✗, phone ring for helplines.
Extra per scene: `"sfx": [{"type": "heartbeat"|"riser"|"sparkle"|"ding"|"boom"|"whoosh"|"pop"|"click"|"coin"|"buzz"|"ring"|"error", "at": word|seconds}]`
— use `riser` just before a twist and `heartbeat` for suspense. MORE real sounds (laughs, victory/fail stingers, boing, door, dog, notification…) and `"ambience": "amb_village"|"amb_night"|…` loops: list in music/CREDITS.md. Use 2–4 extra ones per reel where they fit the story (a laugh on a joke, `fail` on a mistake, `victory` on the lesson) — not on every line.
**Clean sound (owner, 3 Dec — sounds were piling on top of each other):** the renderer now plays ONE sound at a time: min 1.6 s apart (`sfx_gap`), max 12 per reel (`max_sfx`), your spec sounds win over automatic ones; no pop on every bubble (`"bubble_pop": true` to bring back), no boom at the start, sfx default volume 0.7 and ducked under the voice, ambience 0.07. Never put two spec sounds within 2 s, and never a sound on top of the key word of a line — put it in the pause before/after. `"sfx": false` turns them off.
Music is a soft bed (`music_volume` default 0.10, use 0.08–0.11), ducked hard under the voice; final mix normalised to −14 LUFS (Shorts loudness).
A yellow progress bar runs along the bottom (people watch to the end).

## Story rules for this style
- **VIRAL v2 (owner, 3 Dec 18:37) — replaces 50–65 s:** 6–7 scenes, **30–40 s, 55–70 spoken words** (story pace — fewer words, not faster voice). Scene 1 ≤ 2.5 s; something changes every 2–3 s (cut, zoom, new prop/card). Twist at 60–70%. Answer to the hook only in the last ~8 s. Spoken ending = ≤8-word A/B comment question + loop line; share/follow/teaser only as cards, not spoken. If the render is >42 s, cut lines and re-render. Full rules: rules/shorts-make.md §4a.
- Open mid-action with a character's shouted line (bubble). One twist. End: lesson by narrator + last bubble line that loops back to the first line.
- The headline = the hook text (sound-off viewers).
- Check the preview sheet: nothing covered (bubbles vs headline/props), Bengali correct, props readable. Fix x / `until` / `at` and re-check.

## LONG VIDEOS — 16:9, 3–4 min, YouTube only (owner, 3 Dec)
- Owner: not only Shorts — 2 long videos a week, 3–4 minutes, landscape 16:9, posted ONLY on YouTube (no Facebook, no Instagram). Shorts stay 9:16 everywhere as before.
- Render: add `"aspect": "16:9"` to the spec → `cartoon_reel.py` outputs 1920x1080 (same characters, bubbles, props; mirrored background fills the sides; small episode badge top-right; captions at the bottom; no big headline — the thumbnail carries it). Same watermark step (`tools/watermark.py apply/check` works on 16:9).
- Script: 3–4 min = ~400–520 spoken words, 20–30 scenes. Structure: hook in first 10 s (cold open) → promise ("আজ জানবে…") → 3–4 chapters, each with a mini-twist or question so viewers don't leave → big twist ~70% → lesson → comment question + subscribe + teaser. Chhondo/pace rules above still apply (no speed-up; cut words instead).
- Voice: ElevenLabs only if chars left ≥ script chars + 1500 (one long video ≈ 2,500–3,000 chars); otherwise free edge-tts for the whole video — never mix engines inside one video.
- Upload: YouTube normal video (not #Shorts): title ≤ 70 chars with keyword, description with chapters (00:00 …), music credit, tags; thumbnail 1280x720 normal layout (full width, not the Shorts centre strip).
- Test command: `python3 tools/cartoon_reel.py spec.json out.png --frames 300,700` → look at the sheet before the full render.
