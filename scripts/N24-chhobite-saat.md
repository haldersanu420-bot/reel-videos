# নিশির ডাক পর্ব ২৪ — "ছবিতে ছিলাম ৬ জন, আজ গুনে ৭?!" — FINAL SCRIPT (script doctor, 17 Dec 2026 IST) — Tue 29 Dec EVENING slot (a missed slot shifts all by one, order stays)
Plan: strategist 16 Dec 23:50 (count hook H2, bhoot §9.1). Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 21 spoken words, 4 scenes, 3 characters (টুম্পা, দাদু, মা). No line over 8 words.
Spec flags (same as every episode): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). No full white flash at cuts (checker OPEN 16 Dec). bg `room` at night, **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [540, 640], "glow_color": "#9DB4FF"}` (cold light on the photo glass) · ambience `amb_night` 0.12 · music Echoes of Time (`suspense__echoes-of-time.mp3`; N23 Night Vigil, N22 Darkest Child → no repeat) 0.08. Slow push-in always; light trembles; never still > 2.5 s.
**Photo (svg, `"behind": true`) = the whole episode:** one big old framed photo on the wall, x≈130–950, y≈330–960, thick dark wood frame, faded cream background so the figures stand out. Six family members in ONE row, shoulder to shoulder (reuse the cast sprites, scale ≈0.3, sepia tint: দাদু, বাবা, মা, মামা, বাবলু, টুম্পা), with small gaps. **The seventh, at the right end, is a flat black outline, half a head taller, no face, no eyes** (N9's `shadow()` drawing). All seven heads on one line → the eye counts them in a second. Characters stand lower in the frame and never cover the photo.
Continuity: the same night as পর্ব ২৩ (মা at the door: "আমার টুম্পা… কোনটা?"). They are all inside now; nobody says which টুম্পা came in, and no line answers it. Scare type changes: N22 = extra object, N23 = doubles + a voice inside → N24 = a silent picture that changes; no Nishi voice at all this time (like N16). Place: বৈঠকখানা wall (new).
Data: a count only works when it can be SEEN in frame 1 (watcher 17 Dec: N9 7.4 s vs N11 4.4 s; N5 6.0 s) → seven figures in one row, not scattered. Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen (count)** | **frame 1 = the photo with 6 people + 1 black faceless figure; টুম্পা points: "ছবিতে ছিলাম ছ'জন… আজ গুনে সাত!"** | **28** | **25** (top) |
| 2 | sound | the photo falls off the wall | 18 | 14 |
| 3 | whisper | মায়ের গলা from inside the photo: "একটু সরে বোস…" | 23 | 20 |
| 4 | impossible movement | দাদুর eyes in the photo turn | 23 | 22 |
| 5 | rule | দাদু: "রাতে পুরনো ছবি গুনতে নেই" | 14 | 15 |
**Keep #1** (both scorers' top). #5 is an invented rule → out.

## Scenes
1. (0–3.4 s) HARD start on the full picture: photo with seven figures · below it টুম্পা x≈850 pose stand scale ≈0.6, arm point up at the black figure (mood shock), দাদু x≈230 mood worry, look up · sfx at 0.0 s: one finger tap on glass = `knock_wood` one hit, `asetrate=44100*1.6`, −9 dB · voice at 0.4 s
   - টুম্পা: "ছবিতে ছিলাম ছ'জন… আজ গুনে সাত!"
2. (3.4–6.6 s) push-in on the right end of the photo: the black figure beside sepia টুম্পা; দাদুর face at the lower edge (mood shock) · the figure is a little closer to টুম্পা than in scene 1 (shift ≈25 px) · no sfx
   - দাদু: "উটো কে বটে? মুখ তো নাই!"
3. (6.6–9.8 s) the light flickers twice (dim, not black) · when it steadies: **six figures, and an empty cream gap at the right end where the seventh stood** · মা x≈760 (mood shock) points · sfx ~6.8 s `door_knob` low (bulb crackle)
   - মা: "আলো কাঁপল… দেখো, আবার ছ'জন!"
4. (9.8–14.5 s) wide, the three seen from the front with the photo behind them; they look at each other, not at the wall · ~0.7 s hush (night only) · **behind them, four thin black fingertips curl slowly over the bottom edge of the frame, from inside** — only the viewer sees it · দাদু whispers; on the last word the tap on glass sounds (same as 0.0 s) → HARD CUT → loops to frame 1 (seven again)
   - দাদু: "তাইলে উ… এখন কুথায়?"
Fingertips stay flat black shadow: no skin, nails or blood. Never show the figure outside the frame and never answer the question.

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N24.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | ছবিতে ছিলাম ছ'জন… আজ গুনে সাত! |
| 2 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [whispers] [serious] | উটো কে বটে? মুখ তো নাই! |
| 3 | মা | মহিলা — Kahani G (ZthnDvLLxYzM9qeFVSJe), NO echo | [whispers] [shocked] | আলো কাঁপল… দেখো, আবার ছ'জন! |
| 4 | দাদু | Dadu | [whispers] very slow, stop after "উ" | তাইলে উ… এখন কুথায়? |
EL ≈ 95 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4.

## YouTube SEO (template H2 "সংখ্যা/গোনা" — N23 H4, N22 H2 → not twice in a row; all seven figures are on screen at 0.0 s)
title: ছবিতে ছিলাম ৬ জন, আজ গুনে ৭?! 😱 | নিশির ডাক পর্ব ২৪ | Bhuter Cartoon
category: 24
desc:
দেয়ালের পুরনো ছবিতে রায়বাড়ির ৬ জন, আজ রাতে গুনে ৭। আলো কাঁপতেই আবার ৬। তাহলে সাত নম্বর এখন কোথায়?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তোমার বাড়ির পুরনো ছবিতে অচেনা কাউকে দেখলে কী করতে? কমেন্টে লেখো 👇
পরের পর্ব: ভিডিও কলে মামা, আর তার ঠিক পেছনে আমাদেরই দরজা — পর্ব ২৫ চাইলে কমেন্টে লেখো "২৫", সাবস্ক্রাইব করে রাখো
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 24
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
ছবিতে ছিলাম ৬ জন, আজ গুনে ৭?! 😱
সাত নম্বরের মুখ নেই। আলো কাঁপতেই সে ছবি থেকে উধাও…
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তোমার বাড়ির পুরনো ছবিতে অচেনা কাউকে দেখলে কী করতে? 👇
পর্ব ২৫ আসছে — চাইলে কমেন্টে লেখো "২৫", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
the framed photo with the black faceless figure at the end of the row, টুম্পার shocked face in front · words ["সাত নম্বরটা কে?"] red "কে?" · `"layout":"bold"` + `"safe":"shorts"` (black figure + face inside x 438–842, so move the figure to the middle for the cover).

## Source
Folk belief only: Nishi calls in a familiar voice and must not be answered — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The changing photograph is our fiction (never claimed as folklore or real). No harm shown.
**Next:** পর্ব ২৫ = মামার ভিডিও কল (strategist's plan).
