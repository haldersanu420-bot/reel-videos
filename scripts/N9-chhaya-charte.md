# নিশির ডাক পর্ব ৯ — "৩ জন ঘরে, দেয়ালে ছায়া ৪টে?!" — FINAL SCRIPT (script doctor, 10 Dec 2026 17:2x IST) — Sun 13 Dec MORNING slot
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+" = নিশি continues, same rules). Format A, target 13–14 s (≤ 20), 18 spoken words, 4 scenes, 3 characters (দাদু, টুম্পা, বাবলু) + নিশি (only a voice). No line over 8 words.
Spec flags (same as N1–N8): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `room` at night, **`dim` 0.35**, `"grade": {"dark": 0.5, "glow": [540, 1180], "glow_color": "#FFB347"}` (hurricane lamp on the floor, centre) — scene 4 switches to `"glow": [880, 520], "glow_color": "#9DB4FF"` (cold moonlight from the window after the lamp dies; dark but NOT black, frame stays readable), ambience `amb_night` 0.12, music Night Vigil (`suspense__night-vigil.mp3`; N6 Ghost Story, N7 Darkest Child, N8 Lost Frontier → no repeat) 0.08. Slow push-in always, lamp flicker on the shadows; never still > 2.5 s.
**Plan change (1 line why):** strategist's hook was "৫ জন, ছায়া ৬টা" — but bhoot §8.4 = max 3 characters on screen, so the count is 3 people / 4 shadows (same scare, same H2 pattern, title matches the video).
Continuity: the night after পর্ব ৮ (বাবলু: "ও বলেছে আজ রাতে আবার আসবে"). দাদু keeps watch: everyone in one room, বাবলু between দাদু and টুম্পা so he can't walk out, a hurricane lamp that must not go out. Scare type changes: N7 = voices, N8 = locked-room proof on বাবলু → N9 = counting / shadow (seen, not heard). Setting: lamp-lit floor (N8 = grey dawn by the door). Rule-play: this time Nishi does NOT call — it is already inside; then it calls once.
Data fix: strategist 10 Dec — N2's shape (impossible thing in line 1, দাদু voice, 4 scenes, 14–15 s); N3 FB 71% (impossible thing ON SCREEN in frame 1); watcher 10 Dec — one clear object mid-frame, sound at 0.0 s, the end sound = the first sound (loop). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = 3 people round the lamp, wall behind shows 4 shadows; টুম্পা: "আমরা তো তিনজন… দেয়ালে ছায়া চারটে!"** | **27** | **26** |
| 2 | knock | knock on the door, দাদু: "খিল খুলবি না" | 18 | 18 |
| 3 | known voice | বাবলু's voice calls "দাদু…" from outside while বাবলু sits inside | 24 | 25 |
| 4 | whisper | from under the bed: "আলো নিভিয়ে দে…" | 21 | 22 |
| 5 | rule set | দাদু: "আজ রাতে কেউ ঘুমোবি না" | 16 | 16 |
**Keep #1:** the count (3 bodies vs 4 shadows) is readable in frame 1 with sound off and in the first caption; #3 is too close to N1/N7 (voice outside), so the voice comes only as the cliffhanger.

## Scenes
1. (0–3.5 s) bg `room`, night · hurricane lamp prop on the floor centre (svg, x≈540, y≈1180, warm flame, the brightest thing) · three sitting figures in a row facing the lamp: দাদু x≈300 pose sit mood worry · বাবলু x≈540 pose sit mood neutral (blank, calm) · টুম্পা x≈780 pose sit mood shock, arm point up at the wall · WALL behind them: 4 long dark shadow shapes (svg prop, semi-transparent black, cy≈700) — 3 match the sitters, the 4th is taller, standing, right behind বাবলু's shadow · sfx at 0.0 s: `clock_creepy` (one tick bar, −10 dB) — voice at 0.3 s
   - টুম্পা: "আমরা তো তিনজন… দেয়ালে ছায়া চারটে!"
2. (3.5–7 s) cut closer on দাদু + lamp: দাদু slowly lifts the lamp (arm up), mood shock, look up at the wall · the shadows swing with the lamp — 3 of them move, the 4th does NOT move (keeps still, the scare) · flame flicker
   - দাদু: "কেউ নড়বি না… আলোটো নিভতে দিস না।"
3. (7–10 s) push-in on বাবলু: calm, eyes on the lamp (mood neutral, look front) · on the wall the 4th shadow's hand slowly comes down onto বাবলু's shadow-shoulder · sfx at ~8.5 s: wind gust (`whoosh_real`, lowpass 900, −10 dB) — the flame bends low
   - বাবলু: "ও আজ ডাকবে না… ও ভেতরেই।"
4. (10–13.5 s) the flame dies (lamp glow off) → cold blue moonlight from the window (grade switch, not black) · the three real shadows are gone with the lamp — **only the 4th shadow is still on the wall** · টুম্পা x≈780 freezes (mood shock, look left at the wall) · Nishi voice comes from the wall · after the last word: `clock_creepy` tick (same as 0.0 s) → HARD CUT → loops to frame 1 (lamp alight, 4 shadows)
   - নিশি (in বাবলু's voice): "টুম্পা…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N9.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | আমরা তো তিনজন… দেয়ালে ছায়া চারটে! |
| 2 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [whispers] [serious] slow, firm | কেউ নড়বি না… আলোটো নিভতে দিস না। |
| 3 | বাবলু | ছেলে — Bunty (V5edweUl22SRhFZeRyuH) | [calm] flat, dreamy, slow | ও আজ ডাকবে না… ও ভেতরেই। |
| 4 | নিশি | Bunty (বাবলু's voice) + Nishi filter `aecho=0.8:0.7:60|120:0.35|0.2,lowpass=f=3200,asetrate=44100*0.96,aresample=44100,atempo=1.04` | [whispers] slow, drawn out | টুম্পা… |
EL ≈ 95 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind + lamp hiss under it).

## YouTube SEO (template H2 "সংখ্যা/গোনা" — N8 H4, N7 H3 → not twice in a row)
title: ৩ জন ঘরে, দেয়ালে ছায়া ৪টে?! 😱 | নিশির ডাক পর্ব ৯ | Bhuter Cartoon
(hook = 27 chars ✓; 3 sitters + 4 shadows are on screen in scene 1)
category: 24
desc:
নিশির রাতে দাদু সবাইকে এক ঘরে হারিকেনের আলোয় বসালেন — কিন্তু তিনজনের দেয়ালে ছায়া চারটে! চার নম্বর ছায়াটা কার?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে আলো নিভে গেলে কী করতে? কমেন্টে লেখো 👇
পরের পর্ব: সারারাত ফোনে রেকর্ডিং চলল… তাতে কার গলা? — পর্ব ১০ চাইলে কমেন্টে লেখো "১০", সাবস্ক্রাইব করে রাখো
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 9

## Facebook + Instagram caption (Bangla, same on both)
৩ জন ঘরে, দেয়ালে ছায়া ৪টে?! 😱
নিশির রাতে হারিকেন জ্বেলে পাহারা — আলো নিভল, আর দেয়ালে রয়ে গেল একটাই ছায়া…
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তোমায় কখনো রাতে কেউ নাম ধরে ডেকেছে? 👇
পর্ব ১০ আসছে — ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
dark room, orange lamp glow from below, টুম্পা's scared face at the side, 4 shadows on the wall (4th tall, standing) · words ["ছায়া ৪টে!"] red "৪টে" · `"layout":"bold"` + `"safe":"shorts"` (lamp + 4th shadow inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and lures the one who answers; it is said not to call more than twice — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), rechecked 10 Dec. The lamp watch, the extra shadow and the voice are our fiction; never claimed real. No harm shown; বাবলু (24) and টুম্পা (19) are adults.
