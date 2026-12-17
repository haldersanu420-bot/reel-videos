# নিশির ডাক পর্ব ২৩ — "আমরা বাইরে, ঘরে তবু আমরাই বসে?!" — FINAL SCRIPT (script doctor, 17 Dec 2026 IST) — Wed 23 Dec MORNING slot (a missed slot shifts all by one, order stays)
Plan: strategist 16 Dec 23:50 (H4). Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 18 spoken words, 4 scenes, 3 characters on screen (টুম্পা, দাদু, মা) + নিশি (only a black window shadow and টুম্পার গলা). No line over 8 words.
Spec flags (same as N1–N22): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `village` at night (the yard), **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [540, 720], "glow_color": "#FFB347"}` (the lit window; scene 2–4 glow moves to the door gap) · ambience `amb_night` 0.12 · music Night Vigil (`suspense__night-vigil.mp3`; N22 Darkest Child, N21 Lost Frontier → no repeat) 0.08. Slow push-in always; window light flickers; never still > 2.5 s.
**House front (svg, `"behind": true`):** mud-plaster wall, one BIG window x≈270–810, y≈420–1000, warm yellow, two thin bars only. Inside it **two flat black outlines sitting side by side: left an old man (bald top, stooped, shawl), right a long-haired girl** — each head ≈170 px wide. Reuse N9's `shadow()` drawing (N21 scene 4 = the same two shapes). No faces, no eyes. Door at the right edge, closed in scene 1.
**The outside pair must match the outlines:** same hair, same shawl line, same left/right order as the window — that match is the whole scare with the sound off.
Continuity: they walked home from the tea stall of পর্ব ২২. The two shapes on the back seat of পর্ব ২১ have arrived home first. Scare type changes: N21 = vehicle, N22 = extra object → N23 = doubles + a mother who must choose. Place: the রায়বাড়ি yard (last used N12; here the door, not the fire).
**Plan change (1 line why):** the voice from inside (line 3) is added so the "who is real?" doubt is heard as well as seen; watcher 17 Dec — the voice goes one step closer (বাবা → মা → টুম্পার নিজের গলা) and the cut comes with the hand on the bolt.
Data: frame 1 = awake characters + visible impossible thing + one short line (watcher 12 + 17 Dec); "নকল আপনজন" stories are running outside (strategist 16 Dec; those are long videos, for shorts it is a guess).
Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = the two in the dark yard, the same two as black outlines in the lit window; টুম্পা: "আমরা উঠোনে… ঘরেও আমরাই বসে!"** | **28** | **27** (top) |
| 2 | known voice | টুম্পা knocks; her own voice answers: "কে?" | 25 | 24 |
| 3 | sound | the bolt slams by itself, a whisper inside | 22 | 26 |
| 4 | known person, wrong fact | মা opens a crack: "তোরা তো কখন ফিরেছিস!" | 25 | 25 |
| 5 | rule | দাদু: "আজ নিজের বাড়িতে ঢুকতে নেই" | 17 | 21 |
**Keep #1** (both scorers' top). Gemini's warning — the outlines may be too small on a phone — is fixed above: the window fills half the width. #4 is the second beat, #2 becomes line 3, #3's bolt is the loop sound.

## Scenes
1. (0–3.2 s) HARD start on the full picture: lit window, two black outlines · in front, lower in the frame so they never cover the outlines: দাদু x≈200, টুম্পা x≈880, pose stand scale ≈0.65; টুম্পা arm point up at the window (mood shock), দাদু mood shock, look up · sfx at 0.0 s: **door bolt** = `door_close`, −8 dB · voice at 0.4 s
   - টুম্পা: "আমরা উঠোনে… ঘরেও আমরাই বসে!"
2. (3.2–6.4 s) cut to the door: it opens a hand's width, মা's face in the warm gap (mood worry, look left at them) · sfx ~3.2 s `door_open` low · her eyes go from দাদু to টুম্পা
   - মা: "তোরা? তোরা তো কখন ফিরেছিস!"
3. (6.4–9.6 s) back to the window, push-in: **the girl's outline has stood up and turned her head towards the door; the old man's outline has not moved** · outside, the real টুম্পা in the corner, frozen (arm up, mood shock, mouth not moving — the line is not hers) · no sfx
   - নিশি (টুম্পার গলা, ঘরের ভেতর থেকে): "মা, খিল দাও… ওটা নিশি!"
4. (9.6–14 s) close on the door gap: মা between the two, half her face in warm light, half in blue night; on the wall behind her the long-haired outline is now right there, in the passage · her hand goes to the bolt · ~0.6 s hush before the line · she looks out, looks in, looks out · right after the last word the door starts to close → the same bolt sound as 0.0 s → HARD CUT → loops to frame 1 (they stand outside again, the two sit inside)
   - মা: "আমার টুম্পা… কোনটা?"
The outline never touches anyone and never shows a face. Never answer which one is real.

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N23.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | আমরা উঠোনে… ঘরেও আমরাই বসে! |
| 2 | মা | মহিলা — Kahani G (ZthnDvLLxYzM9qeFVSJe), NO echo | [confused] normal speed, then slower | তোরা? তোরা তো কখন ফিরেছিস! |
| 3 | নিশি (টুম্পার গলা, ঘরের ভেতর) | Bhumi G + echo filter (bhoot §4) , only the aecho part softer (`aecho=0.8:0.7:60|120:0.2|0.1`, rest of the chain the same) | [whispers] calm, slow, NOT scared | মা, খিল দাও… ওটা নিশি! |
| 4 | মা | Kahani G, NO echo | [whispers] [scared] long stop after "টুম্পা" | আমার টুম্পা… কোনটা? |
EL ≈ 95 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (night + her breath). Lines 1 and 3 are the same voice: the calm of line 3 is what makes it wrong.

## YouTube SEO (template H4 "প্রমাণ" — N22 H2, N21 H1 → not twice in a row; hook = 31 characters ✓; the outlines in the window are on screen at 0.0 s)
title: আমরা বাইরে, ঘরে তবু আমরাই বসে?! 😱 | নিশির ডাক পর্ব ২৩ | Bhuter Cartoon
category: 24
desc:
মাঝরাতে বাড়ি ফিরে দাদু আর টুম্পা দেখল, জানলার ভেতরে তারা দুজনেই বসে আছে! ভেতর থেকে টুম্পার গলা বলছে "মা, খিল দাও"। মায়ের আসল টুম্পা কোনটা?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি মায়ের জায়গায় হলে কী করতে? কমেন্টে লেখো 👇
পরের পর্ব: দেয়ালের পুরনো ছবিতে ছিল ৬ জন, আজ গুনে ৭ — পর্ব ২৪ চাইলে কমেন্টে লেখো "২৪", সাবস্ক্রাইব করে রাখো
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 23
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
আমরা বাইরে, ঘরে তবু আমরাই বসে?! 😱
উঠোনে দাঁড়িয়ে টুম্পা, ঘরের ভেতরেও টুম্পার গলা। আর মায়ের হাত দরজার খিলে…
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি মায়ের জায়গায় হলে কী করতে? 👇
পর্ব ২৪ আসছে — চাইলে কমেন্টে লেখো "২৪", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
lit window with the two black outlines, মায়ের scared face in front · words ["আসল কোনটা?"] red "কোনটা?" · `"layout":"bold"` + `"safe":"shorts"` (window + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and must not be answered — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The doubles in the window are our fiction (never claimed as folklore or real). No harm shown; টুম্পা (19) is an adult.
**Next:** পর্ব ২৪ = the family photo (strategist's plan). Leave open which টুম্পা came in.
