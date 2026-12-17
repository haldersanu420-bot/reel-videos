# নিশির ডাক পর্ব ৬ — "দাদুর পুরনো খাতায় নিশির কথা?!" — FINAL SCRIPT (script doctor, 9 Dec 2026 17:2x IST) — Fri 11 Dec EVENING slot
Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 22 spoken words, 4 scenes, 2 characters on screen (টুম্পা, দাদু) + নিশি only as a voice.
Spec flags (same as N1–N5): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `room` night, **`dim` 0.35** (bhoot §2), `"grade": {"dark": 0.5, "glow": [560, 820], "glow_color": "#FFB347"}` (hurricane lamp beside the open diary), ambience `amb_night` 0.12 + wind, music Ghost Story (`horror__ghost-story.mp3`; N5 = Night Vigil, so no repeat) 0.08. Slow push-in always, lamp flicker; never still > 2.5 s.
Continuity: same 3rd night, after পর্ব ৫'s dinner ("আমার থালাটা কই?"). Everyone else is in the other room; টুম্পা opens দাদুর old tin trunk. Scare type changes: N4 = phone, N5 = extra plate (object count) → N6 = a written record from the past that matches tonight + দাদুর voice outside calling বাবা. Setting: lamp-lit corner with the trunk (N5 = dinner floor).
Data fix (watcher 9 Dec + FB N1 3.3 s): frame 1 = টুম্পা's lit face + the diary page readable on screen, sound 0.0 s, first word 0.3 s.
Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | known voice | বাইরে দাদুর গলায় "নিতাই…", অথচ দাদু ঘরে | 23 | 24 |
| 2 | knock | খাতা রাখা টিনের তোরঙ্গে টোকা | 17 | 21 |
| 3 | whisper | অন্ধকারে ফিসফিস "নিশি আমায়…" | 18 | 20 |
| 4 | **impossible detail seen** | **হলুদ পুরনো খাতা পর্দায়, "১৯৮২" লেখা; টুম্পা পড়ে: "নিশি আমায় তিন রাত ডেকেছিল" — আজ তৃতীয় রাত** | **25** | **26** |
| 5 | rule broken | দাদু খাতা কেড়ে নেন: "এ খাতা খুলতে নেই!" | 22 | 21 |
**Keep #4:** the diary page (১৯৮২) is readable on screen in frame 1, and "তিন রাত" ties straight to our story (tonight = 3rd night). #1 is used as the cliffhanger instead, so both strong beats are in the reel.

## Scenes
1. (0–3.5 s) bg `room` night, corner with an open tin trunk · টুম্পা x≈600 pose sit, mood worry, look down, holding an old yellow notebook (svg prop: cloth-bound খাতা, "১৯৮২" on the cover corner, one handwritten line visible) · sfx at 0.0 s: page flip (`swoosh` very low, short) — voice at 0.3 s
   - টুম্পা: "দাদুর খাতা… 'নিশি আমায় তিন রাত ডেকেছিল।'"
2. (3.5–6 s) close on the notebook: she flips to the end — the last page torn out (ragged edge) · টুম্পা mood shock
   - টুম্পা: "শেষ পাতাটা… ছেঁড়া!"
3. (6–10 s) দাদু enters right (enter right, x≈820), mood scared/angry, snatches the notebook (arm point → book moves to দাদু) · lamp flickers
   - দাদু: "রেখে দে কেনে! আজ তিন নম্বর রাত বটে।"
   - then 0.8 s near-silence (wind stops, low hum) — both look at the dark window (set look left)
4. (10–14 s) push-in on দাদু's frozen face lit by the lamp; the voice comes from OUTSIDE the window in দাদু's own voice · cut right after the last word → loop to the page flip
   - নিশি (দাদুর গলা, echo, outside): "নিতাই… বাইরে আয় বাপ।"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N6.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মহিলা কমবয়সী — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] reading slowly, curious → scared | দাদুর খাতা… 'নিশি আমায় তিন রাত ডেকেছিল।' |
| 2 | টুম্পা | Bhumi G | [scared] [whispers] | শেষ পাতাটা… ছেঁড়া! |
| 3 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [angry] [scared] sharp whisper | রেখে দে কেনে! আজ তিন নম্বর রাত বটে। |
| 4 | নিশি (দাদুর গলা) | Dadu + echo filter (bhoot §4: aecho, lowpass 3200, asetrate 0.96, atempo 1.04), from outside (−3 dB, slight reverb) | [whispers] very slow, sweet, drawn | নিতাই… বাইরে আয় বাপ। |
EL ≈ 110 credits. Gaps ≤ 0.5 s except the planned 0.8 s before line 4 (hum under it).

## YouTube SEO (template H4-type "প্রমাণ" — written proof; N5 used H2, N4 H5, so no repeat)
title: দাদুর পুরনো খাতায় নিশির কথা?! 😱 | নিশির ডাক পর্ব ৬ | Bhuter Cartoon
category: 24
desc:
টুম্পা দাদুর ১৯৮২-র খাতায় পড়ল "নিশি আমায় তিন রাত ডেকেছিল" — শেষ পাতাটা ছেঁড়া। আজও তো তৃতীয় রাত… আর বাইরে থেকে দাদুর গলায় কে ডাকল বাবাকে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
খাতার ছেঁড়া পাতায় কী লেখা ছিল? কমেন্টে লেখো 👇
পরের পর্ব: ঘুমের ঘোরে কে সাড়া দিল… — পর্ব ৭ চাইলে কমেন্টে লেখো "৭", সাবস্ক্রাইব করে রাখো
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 6

## Facebook + Instagram caption (Bangla, same on both)
দাদুর পুরনো খাতায় নিশির কথা?! 😱
১৯৮২-র খাতা: "নিশি আমায় তিন রাত ডেকেছিল…" — শেষ পাতা ছেঁড়া। আর আজ তৃতীয় রাত।
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
খাতার ছেঁড়া পাতায় কী লেখা ছিল? 👇
পর্ব ৭ আসছে কাল সকালে — ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
lamp light on an old yellow notebook "১৯৮২" with a torn last page; দাদু's scared face, dark window behind · words ["ছেঁড়া পাতা?"] red "ছেঁড়া" · `"layout":"bold"` + `"safe":"shorts"`.

## Source
Nishi calls in a familiar voice at night (folk belief) — Wikipedia "Ghosts in Bengali culture", Culture Trip "Ghostly Bengali Legends". The diary, 1982 and "three nights" are our fiction; never claimed real. Danger only hinted (a call to go outside), nothing shown.
