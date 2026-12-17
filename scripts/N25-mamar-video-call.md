# নিশির ডাক পর্ব ২৫ — "ভিডিও কলে মামা, পেছনে আমাদেরই দরজা?!" — FINAL SCRIPT (script doctor, 17 Dec 2026 IST) — Wed 30 Dec EVENING slot (a missed slot shifts all by one, order stays)
Plan: strategist 16 Dec 23:50 (H5, the phone-proof of this block, bhoot §9.2). Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 18 spoken words, 4 scenes, 3 characters (বাবলু, টুম্পা; মামা only on the phone screen). No line over 8 words.
Spec flags (same as every episode): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). No full white flash at cuts (checker OPEN 16 Dec). bg `room` at night = the passage just inside the front door, **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [540, 760], "glow_color": "#9DB4FF"}` (phone light) · ambience `amb_night` 0.12 · music Ghost Story (`horror__ghost-story.mp3`; N24 Echoes of Time, N23 Night Vigil → no repeat) 0.08. Slow push-in always; the call picture shakes a little; never still > 2.5 s.
**The door must be recognised in one second (svg):** deep blue double door, **one big white painted star-shaped flower across both leaves** and a thick brass chain on the left leaf. Draw it once and use the SAME drawing twice: (a) the real door, left part of the room, x≈60–400, y≈420–1250; (b) small, inside the phone, right behind মামা.
**Phone (svg):** one big phone in the centre, x≈420–900, y≈380–1180, video-call picture only: মামা (sprite, scale ≈0.45, muffler) in front of door (b), fog at the edges. A plain red round button at the bottom; no app name, logo or other text on the screen.
Continuity: later the same night as পর্ব ২৪ ("তাইলে উ… এখন কুথায়?"). মামা is on his way and calls from the station. Scare type changes: N23 = doubles, N24 = a picture that changes → N25 = two places at once, proved by a phone. Leads to N26: দাদু and টুম্পা go to fetch মামা.
Data: phone stories hold FB (N4 "মা কলিং" 6.4K plays, 5.3 s) and run outside (CBXBlZN8YwU); frame 1 = awake characters + visible impossible thing + one short line. Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = মামা on the call, the family's own door behind him, the same door in the room; বাবলু: "মামা, তোমার পেছনে… আমাদেরই দরজা কেন?"** | **27** | **27** (top) |
| 2 | knock | two knocks on the door, the same two in the phone | 25 | 21 |
| 3 | known voice | মামার গলা outside while he is on the phone | 20 | 19 |
| 4 | phone | 3 a.m. ring, "মামা ভিডিও কলিং" | 18 | 14 |
| 5 | whisper | মামা: "দরজা খুলিস না" | 22 | 22 |
**Keep #1** (both scorers' top). #2 is the middle shock, #5 the cliffhanger; #3 is the crowded old shape (bhoot §9.4) → out.

## Scenes
1. (0–3.6 s) HARD start on the full picture: real door left, phone centre, বাবলু x≈960 lower right, pose stand scale ≈0.6, arm point at the screen (mood shock) · sfx at 0.0 s: **two knocks** `knock_wood`, −8 dB, low and dull · voice at 0.4 s
   - বাবলু: "মামা, তোমার পেছনে… আমাদেরই দরজা কেন?"
2. (3.6–6.6 s) push-in on the phone: মামা laughs it off (mood neutral → worry), looks at the camera, never behind him · the flower on door (b) fills the space over his shoulder
   - মামা (ফোনে): "কী বলিস? আমি তো স্টেশনে!"
3. (6.6–9.8 s) wide: real door and phone side by side · 6.7 s **two knocks, and both doors shake in the same instant** (same `"sway"` timing, chains jump) · টুম্পা x≈960 (mood shock) looks from door to phone
   - টুম্পা: "টোকা পড়ল… ফোনেও, দরজাতেও!"
4. (9.8–14.5 s) close on the phone: মামা has stopped smiling, very close to the camera, eyes wide · ~0.6 s hush (only line hiss) · behind him door (b) is now open by a hand's width, black inside · he whispers, the picture breaks into blocks on the last word and freezes · at once the two knocks from 0.0 s → HARD CUT → loops to frame 1
   - মামা (ফোনে, গলা কেটে কেটে): "দরজা… খুলিস… না…"
Nobody is ever seen in the black gap. The real door stays shut and chained to the end; মামা is not touched or hurt.

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N25.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | বাবলু | ছেলে — Bunty (V5edweUl22SRhFZeRyuH) | [whispers] [scared] | মামা, তোমার পেছনে… আমাদেরই দরজা কেন? |
| 2 | মামা (ফোনে) | পুরুষ — Jeet (WL0VSf3NOKCWZFuRJNoV) + phone filter (`highpass=f=350,lowpass=f=3200`), NO echo | [casual] half laughing | কী বলিস? আমি তো স্টেশনে! |
| 3 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] fast | টোকা পড়ল… ফোনেও, দরজাতেও! |
| 4 | মামা (ফোনে) | Jeet + phone filter, two 0.1 s drop-outs | [whispers] [scared] very slow | দরজা… খুলিস… না… |
EL ≈ 100 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (line hiss under it).

## YouTube SEO (template H5 "যন্ত্র/আধুনিক" — N24 H2, N23 H4 → not twice in a row; phone + door are on screen at 0.0 s)
title: ভিডিও কলে মামা, পেছনে আমাদেরই দরজা?! 😱 | নিশির ডাক পর্ব ২৫ | Bhuter Cartoon
category: 24
desc:
মাঝরাতে মামার ভিডিও কল। মামা বলছে সে স্টেশনে, অথচ পর্দায় তার পেছনে রায়বাড়ির দরজা। তাহলে টোকা দিচ্ছে কে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে দরজা খুলতে, না কল কেটে দিতে? কমেন্টে লেখো 👇
পরের পর্ব: কুয়াশার রাস্তায় দাদুর হাত ধরে টুম্পা, অথচ সামনে দাদুরই পিঠ — পর্ব ২৬ চাইলে কমেন্টে লেখো "২৬", সাবস্ক্রাইব করে রাখো
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 25
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
ভিডিও কলে মামা, পেছনে আমাদেরই দরজা?! 😱
টোকা পড়ছে একসঙ্গে দু'জায়গায়: ফোনে আর দরজায়। মামা ফিসফিস করছে, "দরজা খুলিস না…"
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে দরজা খুলতে, না কল কেটে দিতে? 👇
পর্ব ২৬ আসছে — চাইলে কমেন্টে লেখো "২৬", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
phone with মামা and the blue flower door behind him, বাবলুর scared face beside it · words ["মামা কোথায়?"] red "কোথায়?" · `"layout":"bold"` + `"safe":"shorts"` (phone + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and must not be answered — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The video call and the double door are our fiction (never claimed as folklore or real). No harm shown.
**Next:** পর্ব ২৬ = দাদুর হাত, দাদুর পিঠ (strategist's plan).
