# নিশির ডাক পর্ব ৫ — "৬ জনের বাড়ি, থালা সাজানো ৭টা?!" — FINAL SCRIPT (script doctor, 9 Dec 2026 17:2x IST) — Fri 11 Dec MORNING slot
Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 11–13 s (≤ 20), 17 spoken words, 4 scenes, 3 characters on screen (মা, টুম্পা, মামা) + নিশি only as a voice.
Spec flags (same as N1–N4): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `room` night, **`dim` 0.35** (bhoot §2 = 0.3–0.4; checker 9 Dec: N2–N4's 0.55–0.65 + grade = too dark), `"grade": {"dark": 0.5, "glow": [540, 980], "glow_color": "#FFB347"}` (one hurricane lamp on the floor between the plates), ambience `amb_night` 0.12 + `clock_creepy` very low under all, music Night Vigil (`suspense__night-vigil.mp3`, mystical/somber — N1 Darkest Child, N3 Lost Frontier, N4 Echoes of Time) 0.08. Slow push-in always, lamp flicker; never still > 2.5 s.
Continuity: the 3rd night, dinner on the floor, the evening after পর্ব ৪ (মামা heard "আমি তো… তোর পেছনেই" on the বারান্দা — tonight he sits inside, pale). Scare type changes: N3 = footprints at dawn (outdoor), N4 = phone on the বারান্দা → N5 = counting gone wrong indoors (an extra object) + the voice from N4 at the window.
Who speaks at the window: the same old-woman voice as N4 (Nishi imitating মামার মা) — so the series links up; nothing implies anyone died.
Data fix (watcher 9 Dec + FB): N1 FB avg watch 3.3 s of 11.3 s → people leave in the first 3 s. So: frame 1 already shows the 7 plates AND মা's lit face/eyes (lamp light on faces, not a black frame), first sound 0.0 s, first word 0.3 s.
Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | known voice | জানলা থেকে বুড়ির গলায় "খোকা… খেতে দে" | 20 | 20 |
| 2 | knock | অন্ধকারে থালায় চামচের তিনটে টোকা | 18 | 20 |
| 3 | whisper | ফিসফিস "আমিও খাব…" | 17 | 19 |
| 4 | **impossible detail seen** | **৭টা থালা পর্দায় সারি করে; মা আঙুলে গুনছেন: "ছ'জন খাব… থালা সাতটা কেন?"** | **26** | **25** |
| 5 | rule broken | দাদু: "রাতে বাড়তি থালা সাজাতে নেই!" | 21 | 21 |
**Keep #4:** the wrong count is visible in frame 1 (7 plates, counting finger) — works with sound off, and the title promise (৬ জন / ৭ থালা) is on screen in the first second.

## Scenes
1. (0–3 s) bg `room` night, floor dinner: 7 steel plates in one row (svg prop, the 7th nearest the dark window at right) + hurricane lamp in the middle · মা x≈420 pose sit, mood worry → shock, arm point (counting along the plates), look down · sfx at 0.0 s: `knock_wood` softened (lowpass 1500, one tap = steel-plate clink feel) — voice at 0.3 s
   - মা: "ছ'জন খাব… থালা সাতটা কেন?"
2. (3–5.5 s) cut: টুম্পা x≈700 pose sit, mood shock, arm up (palms out, "not me") · push-in
   - টুম্পা: "আমি তো ছ'টাই রেখেছিলাম!"
3. (5.5–9 s) cut low angle on the 7th plate by the window: rice already served on it (white mound, nothing else — no gore) · মামা x≈820 pose sit, mood shock, look at plate · lamp flickers
   - মামা: "সাত নম্বরটায়… ভাত বাড়ল কে?"
   - then 0.8 s near-silence (clock stops, only a low hum) → window shutter creak (`door_open` slowed, asetrate 0.8, lowpass) at ~8.6 s; all three look RIGHT (set look right)
4. (9–12.5 s) push-in on the dark window (two pale eye-glints only, no face, no body) · the voice from outside, close · cut right after the last word → loop to the clink + মা's count
   - নিশি (মামার মায়ের গলা, echo): "খোকা… আমার থালাটা কই?"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N5.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | মা | মহিলা — Kahani G (ZthnDvLLxYzM9qeFVSJe) | [whispers] [scared] slow, counting | ছ'জন খাব… থালা সাতটা কেন? |
| 2 | টুম্পা | মহিলা কমবয়সী — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [scared] fast, breathy | আমি তো ছ'টাই রেখেছিলাম! |
| 3 | মামা | পুরুষ — Jeet (WL0VSf3NOKCWZFuRJNoV) | [scared] [whispers] shaky | সাত নম্বরটায়… ভাত বাড়ল কে? |
| 4 | নিশি (মামার মায়ের গলা) | Kahani G pitched older (asetrate 0.92) + echo filter (bhoot §4), same as N4 line 4 | [whispers] very slow, sweet, drawn | খোকা… আমার থালাটা কই? |
EL ≈ 95 credits. Gaps ≤ 0.5 s except the planned 0.8 s before line 4 (hum + creak under it).

## YouTube SEO (template H2 — N4 used H5)
title: ৬ জনের বাড়ি, থালা সাজানো ৭টা?! 😱 | নিশির ডাক পর্ব ৫ | Bhuter Cartoon
category: 24
desc:
রাতের খাওয়া — বাড়িতে ছ'জন, অথচ থালা সাতটা, আর সাত নম্বর থালায় কেউ ভাত বেড়ে রেখেছে! জানলা থেকে কে জানতে চাইল "আমার থালাটা কই"?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
সপ্তম থালাটা কার? কমেন্টে লেখো 👇
পরের পর্ব: দাদুর পুরনো খাতায় নিশির কথা… — সাবস্ক্রাইব করে রাখো
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 5

## Facebook + Instagram caption (Bangla, same on both)
৬ জনের বাড়ি, থালা সাজানো ৭টা?! 😱
তৃতীয় রাতের খাওয়া… সাত নম্বর থালায় ভাত বাড়া — আর জানলার বাইরে সেই গলা।
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
সপ্তম থালাটা কার? 👇
পর্ব ৬ আসছে আজ সন্ধ্যায় — ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
lamp-lit row of 7 steel plates, the 7th by a black window with two pale eye-glints; মা's scared face at left · words ["৭টা থালা?"] red "৭টা" · `"layout":"bold"` + `"safe":"shorts"` (all key things in x 438–842).

## Source
Nishi imitates a familiar voice to call a person out at night (folk belief) — Wikipedia "Ghosts in Bengali culture", Culture Trip "Ghostly Bengali Legends". The 7th plate is our fiction; never claimed real. No harm shown.
