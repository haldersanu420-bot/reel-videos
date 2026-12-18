# নিশির ডাক পর্ব ২৯ — "লেপে আমরা ২ জন, বাইরে পা ৬টা?!" — FINAL SCRIPT (script doctor, 18 Dec 2026 IST) — Sun 3 Jan EVENING slot (a missed slot shifts all by one, order stays)
Plan: strategist 17 Dec 23:50 (H2 visible count, radar idea; count block N26–29 = 27 + 29, not next to each other → §9.1 OK). Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 21 spoken words, 4 scenes, 2 characters (বাবলু, টুম্পা). No line over 8 words.
**Fix to the plan:** the plan's last line said "দিদি…", but বাবলু (24) is টুম্পা's (19) elder brother → he calls her "টুম্পা", she calls him "দাদা" (series bible ages).
Spec flags (same as every episode): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). No full white flash at cuts (checker OPEN 16 Dec). bg `room` (mud upstairs) **`dim` 0.38** · `"grade": {"dark": 0.5, "glow": [200, 1150], "glow_color": "#FFB347"}` (a low হারিকেন on the floor, bottom left) · ambience `amb_night` 0.12 · music Echoes of Time (`suspense__echoes-of-time.mp3`; N28 Night Vigil, N27 Darkest Child → no repeat) 0.08. Slow push-in always; lantern flicker; never still > 2.5 s.
**Place (svg, new — মামাবাড়ির মাটির দোতলা):** low sloping thatch/beam ceiling, mud walls, a small wooden window with fog outside, one low bed seen from the FOOT end at a slight high angle. Not the Roy house rooms used in N1–N25.
**The quilt (svg, core image — the count must read in one second):** one big patterned লেপ (red-and-blue kantha stitches) over the bed. At the TOP: only TWO heads on pillows — বাবলু at left, টুম্পা at right, wide apart, both awake, eyes open. Between them a long পাশবালিশ (bolster) under the quilt. At the BOTTOM: THREE pairs of bare feet stick out — left pair (বাবলু), right pair (টুম্পা), and a MIDDLE pair, thin, pale grey, longer toes, exactly below the bolster. Draw the three pairs clearly separate (gaps between them).
sfx (existing files only): `clock_creepy` at 0.0 s (ticks), `swoosh` −14 dB at 9.6 s (quilt slide). Two sfx, ≥ 2 s apart.
Continuity: N28 ended at the station: মামা on the phone says he is at home, someone in his muffler sits on the bench ("তাইলে… আমরা কাকে নিতে এলাম?"). Next night মা sends বাবলু and টুম্পা to sleep at মামাবাড়ি, away from the Roy house. Scare type changes: N27 = a far-away count, N28 = phone proof + silent double → N29 = a count that is INSIDE your own quilt, close and touchable (but nobody touches). Leads to N30: they come home; দাদুর কুলুঙ্গির পুতুল (strategist's plan).
Data used: visible count hook = our best FB watch (N9 7.4 s/52%, N5 6.0 s); bed-taboo hook gets comments (radar, X_gRCZ07P5w); NOT "খাটের নিচে" (rival 06fGPs5rLpA); last line = open doubt while the thing is still on screen (§9.3). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **count (visible)** | **frame 1 = 3 pairs of feet out of the quilt, only 2 heads; টুম্পা: "দাদা, আমরা তো দুজন… পা ছ'টা কেন?"** | **28** | 27 |
| 2 | known voice | a whisper from under the quilt calls "টুম্পা…" in বাবলু's voice while he sleeps | 22 | 26 |
| 3 | light | the lantern goes out, a rustle under the quilt | 18 | 25 |
| 4 | order | বাবলু: "নড়িস না… লেপ তুলিস না" | 23 | 26 |
| 5 | impossible detail | cold breath fogs out from the middle of the quilt | 24 | 28 (top) |
**Keep #1.** It is the count the title promises, readable in frame 1 with sound off, and the line states the impossible fact at 0.4 s. Gemini's #5 scores high but a breath cloud is hard to read in a dark 9:16 cartoon at first glance → used as a small extra in scene 3 instead. #4 = line 2's mood; #2 = an imitation voice again after many → out.

## Scenes
1. (0–3.6 s) HARD start on the full picture from the foot end: quilt, 2 heads at top, 3 pairs of feet at the bottom in front, lantern glow bottom left · both characters pose sleep (lying), heads raised a little, eyes open; টুম্পা mood shock looking down at the feet, বাবলু mood worry · sfx at 0.0 s: `clock_creepy` · voice at 0.4 s
   - টুম্পা (ফিসফিস): "দাদা, আমরা তো দুজন… পা ছ'টা কেন?"
2. (3.6–6.6 s) push-in on বাবলু's face (look down, then at the bolster between them); he does not move his body
   - বাবলু (ফিসফিস, স্থির): "চুপ… মাঝে তো শুধু পাশবালিশ!"
3. (6.6–9.6 s) close on the three pairs of feet: the MIDDLE pair's toes curl once, slowly · a thin cold breath-cloud rises from the middle of the quilt top (tiny, grey) · lantern flickers
   - টুম্পা (কাঁপা ফিসফিস): "দাদা… ওর আঙুল নড়ছে!"
4. (9.6–14.2 s) wide from the foot end again · ~0.6 s hush (clock only) · 9.6 s `swoosh` −14 dB: the middle pair of feet slowly slides back INSIDE the quilt and the bolster shape lies still · বাবলু and টুম্পা frozen, eyes wide · on the last word cut → `clock_creepy` from 0.0 s → loops to frame 1 (feet out again)
   - বাবলু (ফিসফিস, খুব ধীরে): "টুম্পা… মাঝের পা দুটো কার?"
Nobody touches anybody; the middle thing never shows a face, hand or body above the feet; no harm. Brother and sister lie wide apart with the bolster between them.

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N29.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | দাদা, আমরা তো দুজন… পা ছ'টা কেন? |
| 2 | বাবলু | ছেলে — Bunty (V5edweUl22SRhFZeRyuH) | [whispers] [nervous] firm | চুপ… মাঝে তো শুধু পাশবালিশ! |
| 3 | টুম্পা | Bhumi G | [scared] fast whisper | দাদা… ওর আঙুল নড়ছে! |
| 4 | বাবলু | Bunty | [whispers] [terrified] very slow | টুম্পা… মাঝের পা দুটো কার? |
EL ≈ 80 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (clock under it).

## YouTube SEO (template H2 "সংখ্যা/গোনা" — N28 H5, N27 H2 → not twice in a row; feet + heads on screen at 0.0 s)
title: লেপে আমরা ২ জন, বাইরে পা ৬টা?! 😱 | নিশির ডাক পর্ব ২৯ | Bhuter Cartoon
category: 24
desc:
মামাবাড়ির দোতলায় এক লেপে বাবলু আর টুম্পা। মাথা দুটো, অথচ লেপের নিচ থেকে পা বেরিয়ে আছে ছ'টা। মাঝের পা দুটো কার?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
শীতের রাতে লেপের ভেতর তোমার কখনো মনে হয়েছে, পাশে কেউ আছে? কমেন্টে লেখো 👇
পরের পর্ব: কেউ ছোঁয়নি, তবু দাদুর কুলুঙ্গির মেলার পুতুল জানলার দিকে ফেরা — পর্ব ৩০ চাইলে কমেন্টে লেখো "৩০", সাবস্ক্রাইব করে রাখো
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 29

## Facebook + Instagram caption (Bangla, same on both)
লেপে আমরা ২ জন, বাইরে পা ৬টা?! 😱
মামাবাড়ির শীতের রাত। লেপের মাথায় দুটো মুখ, পায়ের দিকে তিন জোড়া পা। মাঝের জোড়াটা নড়ে উঠল…
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
শীতের রাতে লেপের ভেতর তোমার কখনো মনে হয়েছে, পাশে কেউ আছে? 👇
পর্ব ৩০ আসছে — চাইলে কমেন্টে লেখো "৩০", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
the 3 pairs of feet in front (middle pair pale grey), টুম্পার scared face small at the top · words ["মাঝের পা কার?"] red "কার?" · `"layout":"bold"` + `"safe":"shorts"` (feet + face inside x 438–842).

## Source
Folk belief only: Nishi — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The third pair of feet is our fiction (never claimed as folklore or real). No harm shown, no touching.
**Next:** পর্ব ৩০ = দাদুর কুলুঙ্গির মেলার পুতুল জানলায় ফেরা (strategist's plan, script by Mon 28).
