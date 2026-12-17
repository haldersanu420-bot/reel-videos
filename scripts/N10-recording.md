# নিশির ডাক পর্ব ১০ — "ফোনের রেকর্ডিংয়ে নিজের গলায় নিজের নাম?!" — FINAL SCRIPT (script doctor, 10 Dec 2026 17:2x IST) — Sun 13 Dec EVENING slot (PROVISIONAL: strategist N10 line; if the owner picks a new ghost for Season 2 from N10, this waits)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 13–15 s (≤ 20), 17 spoken words, 4 scenes, 2 characters (টুম্পা, বাবলু) + নিশি (only a voice from the phone). No line over 8 words.
Spec flags (same as N1–N9): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `room` at night, **`dim` 0.35**, `"grade": {"dark": 0.55, "glow": [600, 900], "glow_color": "#B9F6CA"}` (the only light = টুম্পার phone screen on her face, under the quilt), ambience `amb_night` 0.10, music Echoes of Time (`suspense__echoes-of-time.mp3`; N8 Lost Frontier, N9 Night Vigil → no repeat) 0.08. Slow push-in always, phone light pulses with the waveform; never still > 2.5 s.
Continuity: the morning-dark after পর্ব ৯ (lamp died, the 4th shadow called "টুম্পা…" in বাবলু's voice). টুম্পা had left her phone recording all night to catch the voice. Next night, under the quilt, she plays it back. Scare type changes: N8 = proof on the body, N9 = shadow/counting → N10 = device/recording (H5). Setting: quilt + phone glow, close-up (N9 = lamp-lit floor, wide). Rule-play: two calls = Nishi (rule), the THIRD call should be a real person — but it is in টুম্পা's own voice.
Data fix: strategist 10 Dec — N2's shape (rule/impossible thing in line 1, 4 scenes, 14–15 s); N3 FB 71% (impossible thing on screen in frame 1); watcher 10 Dec — sound at 0.0 s, end sound = first sound (loop). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **known voice (recorded) + impossible detail seen** | **frame 1 = phone screen "রেকর্ডিং · 02:14 AM" waveform, playback whispers "টুম্পা…" in বাবলু's voice; টুম্পা: "কাল রাতে… এটা কেউ শোনেনি!"** | **26** | **27** |
| 2 | phone call | phone rings, caller "দাদা", no network | 17 | 17 |
| 3 | knock | knock on টুম্পার window | 18 | 19 |
| 4 | rule spoken | টুম্পা: "নিশি দু'বারের বেশি ডাকে না" | 15 | 15 |
| 5 | own voice | frame 1 = টুম্পার নিজের গলা phone থেকে নাম ধরে | 27 | 28 |
**Keep #1** (Gemini liked #5 by 1 point): #5 is the strongest moment, but used first it spends the cliffhanger in second 1; #1 is clear with sound off (timestamp + waveform on screen, the name in the caption) and saves "own voice" for the last line, which then loops back to the first call. #2 too close to N4 (মায়ের ফোন), #4 repeats N2.

## Scenes
1. (0–3.5 s) bg `room`, night, close · টুম্পা x≈600 pose sit (quilt over head as a hood — svg quilt shape), arm phone, mood scared · BIG phone screen prop (svg, cx≈540, cy≈820): red dot "● REC", time "02:14 AM" (digits, DejaVu ok), a moving waveform · at 0.0 s the phone plays (phone filter: `highpass=f=300,lowpass=f=3400` after the Nishi filter) — sound starts with the call
   - নিশি (phone, বাবলু's voice): "টুম্পা…"
   - টুম্পা: "কাল রাতে… এটা কেউ শোনেনি!"
2. (3.5–7 s) wider: বাবলু x≈300 sits up on the next bed (pose sit, mood worry, look right at the phone) · phone timer jumps "02:15 AM" · second call from the phone
   - নিশি (phone, বাবলু's voice): "টুম্পা…"
   - বাবলু: "ওটা আমার গলা না, টুম্পা।"
3. (7–10 s) push-in on টুম্পা, relief creeping in (mood worry → neutral), she counts on two fingers (arm up) · light steadier for a beat
   - টুম্পা: "দু'বার… তিনবার ডাকলে তবে মানুষ।"
4. (10–14 s) the waveform spikes again — "02:16 AM" · third call, but in টুম্পা's OWN voice · টুম্পা freezes (set mood shock), the phone light falls on her face only; বাবলু looks slowly at her, not at the phone · after the word, the phone hiss holds 0.4 s → HARD CUT → loops to frame 1's first call
   - নিশি (phone, টুম্পার নিজের গলা): "টুম্পা…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N10.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | নিশি | Bunty (বাবলু's voice, V5edweUl22SRhFZeRyuH) + Nishi filter + phone filter | [whispers] slow, drawn out | টুম্পা… |
| 2 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | কাল রাতে… এটা কেউ শোনেনি! |
| 3 | নিশি | same as #1 (reuse the take, timer different) | [whispers] | টুম্পা… |
| 4 | বাবলু | ছেলে — Bunty | [scared] low, firm | ওটা আমার গলা না, টুম্পা। |
| 5 | টুম্পা | Bhumi G | [whispers] counting, a little relieved | দু'বার… তিনবার ডাকলে তবে মানুষ। |
| 6 | নিশি | **Bhumi G (টুম্পার নিজের গলা)** + Nishi filter + phone filter | [whispers] slow, drawn out | টুম্পা… |
Nishi filter = bhoot-series §4: `aecho=0.8:0.7:60|120:0.35|0.2,lowpass=f=3200,asetrate=44100*0.96,aresample=44100,atempo=1.04`. EL ≈ 100 credits (lines 1/3 one take). Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 6 (phone hiss under it).

## YouTube SEO (template H5 "যন্ত্র/আধুনিক" — N9 H2, N8 H4 → not twice in a row)
title: ফোনের রেকর্ডিংয়ে নিজের গলায় নিজের নাম?! 😱 | নিশির ডাক পর্ব ১০ | Bhuter Cartoon
(hook = 36 chars ✓; the recording and her own voice are both in the video)
category: 24
desc:
সারারাত ফোনে রেকর্ডিং চালিয়ে রেখেছিল টুম্পা — দু'বার বাবলুর গলায় ডাক, আর তৃতীয়বার… টুম্পার নিজের গলায়! তৃতীয় ডাকটা কার?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে এই রেকর্ডিং আবার শুনতে? কমেন্টে লেখো 👇
পরের পর্ব: দু'বারে থামে… এবার ডাকল চারবার — পর্ব ১১ চাইলে কমেন্টে লেখো "১১", সাবস্ক্রাইব করে রাখো
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 10

## Facebook + Instagram caption (Bangla, same on both)
ফোনের রেকর্ডিংয়ে নিজের গলায় নিজের নাম?! 😱
দু'বার বাবলুর গলায় ডাক — নিশি তো দু'বারের বেশি ডাকে না। তাহলে তৃতীয়বার টুম্পার গলায় কে?
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে সাড়া দিতে? 👇
পর্ব ১১ আসছে — ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
dark, টুম্পা under the quilt lit green-white by the phone, phone screen "02:16 AM" + spiky waveform in the middle · words ["আমার গলা?!"] red "আমার" · `"layout":"bold"` + `"safe":"shorts"` (phone + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice; it is said not to call more than twice, so a third call is taken to be a real person — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), rechecked 10 Dec. The recording and the own-voice third call are our fiction; never claimed real. No harm shown; টুম্পা (19) and বাবলু (24) are adults.
