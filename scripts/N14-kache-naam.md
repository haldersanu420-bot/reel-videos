# নিশির ডাক পর্ব ১৪ — "কাচের ওপারে কে লিখছে বাবলুর নাম?!" — FINAL SCRIPT v2 (script doctor, 12 Dec; hook changed 16 Dec 2026 11:4x IST) — Fri 18 Dec EVENING slot (strategist dates of 16 Dec; a missed slot shifts all by one, order stays)
**v2 change (strategist + watcher 16 Dec):** "পাশে ঘুমিয়ে, তবু বাইরে গলা" openings are now crowded and slow (0.7–0.9K views/day) → title, line 1 and frame 1 lead with the WRITING on the glass; the cough is only a sound until line 2, where দাদু asleep beside them becomes the second shock (~3.5 s, just before the usual 4–6 s drop).
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 14–14.5 s (≤ 20), 19 spoken words, 4 scenes, 3 characters (বাবলু, টুম্পা, দাদু — asleep, no line) + নিশি (never shown — only a cough in দাদু's voice and a fingertip squeaking on fogged glass). No line over 8 words.
Spec flags (same as N1–N13): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `room` at night (লোডশেডিং — no lamp, only cold light through the window) · **window prop = ঘষা/fogged glass pane** (svg rect x≈690–990, y≈330–760, white opacity 0.35 with blur; the moonlit fog outside glows through it) · **writing prop:** the letters "বাবলু" appear one stroke at a time as a clear streak wiped through the fog (svg mask/clip reveal, ~0.25 s per letter), slight drip under each letter · **`dim` 0.35** · `"grade": {"dark": 0.55, "glow": [840, 540], "glow_color": "#9DB4FF"}` (cold light from the glass only) · ambience `amb_night` 0.12 + low wind · music Echoes of Time (`suspense__echoes-of-time.mp3`; N13 Night Vigil, N12 Darkest Child → no repeat) 0.08. Slow push-in always; the fog behind the glass drifts; never still > 2.5 s.
Continuity: the night after পর্ব ১৩ (দাদু: "কাল রাতে… আমিও সাড়া দিয়েছি…"). Now nobody lets দাদু sleep alone — বাবলু and টুম্পা lie on either side of him in one লেপ. দাদু sleeps deeply (snoring softly — he is fine). Scare type changes: N12 = something seen outdoors (hands at the fire), N13 = proof by daylight (ring in ash) → N14 = a sound that cannot be (দাদুর কাশি outside while দাদু is visibly in the bed) + writing appearing live on the glass, indoors, in a power cut. Leads to N15: the name after বাবলু is টুম্পা's.
Data fix: strategist 12 Dec — drop ~5 s → impossible thing VISIBLE in frame 1 ("বাব" already on the fogged glass, the finger-streak still moving), line 2 by 2.5 s; watcher — one clear object mid-frame (the glass), ~1 s silence before the last reveal, end sound = first sound (the cough → loop). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **known sound + impossible detail seen** | **frame 1 = দাদু asleep between the two kids, behind them the fogged glass with the first stroke of "ব" being wiped from outside; 0.0 s দাদুর কাশি outside; বাবলু: "দাদু পাশে ঘুমিয়ে… বাইরে কাশছে কে?"** | **28** | 27 (+ #2 28) |
| 2 | impossible detail only | finger writing "বাবলু" on the glass, squeak | 27 | 28 |
| 3 | knock | two knocks on the window, silence | 17 | 23 |
| 4 | whisper | দাদুর গলায় "বাবলু…" from outside | 21 | 26 |
| 5 | rule broken | টুম্পা: "দাদু বলেছিল জানলা খুলবি না…", latch already open | 22 | 29 |
**v2 (16 Dec): lead with #2** (27 / Gemini 28), and #1's cough + sleeping দাদু move to line 2. The table shows the 12 Dec scoring. #5 (Gemini's top) is skipped: an open latch hints the danger is already inside with the kids (too close to "child harm" for §1) and the rule was the scare of N2/N11; #4 repeats the voice-outside open of N1/N7.

## Scenes
1. (0–3.5 s) bg room, night, power cut · medium shot on বাবলু x≈330 (awake, head up on elbow, mood scared, pointing) and the fogged glass large beside him, with "বাব" ALREADY on it and the fingertip streak drawing "লু" from the outside · দাদু is not clear yet (only the লেপ at the bottom edge) · sfx at 0.0 s: cough ×2 in দাদু's voice, outside (EL Dadu "[coughs]" or a 0.8 s cough clip, then `aecho=0.8:0.7:60|120:0.35|0.2,lowpass=f=3200`), no snore yet · voice at 0.4 s
   - বাবলু: "কাচের ওপারে… আমার নাম লিখছে কে?"
2. (3.5–7 s) pull back to the wide: one লেপ, দাদু x≈540 pose sleep (eyes shut, snoring softly — the reveal) between বাবলু x≈330 and টুম্পা x≈750 pose lie (mood shock, pointing down at দাদু) · on the glass "বাবলু" is finished and drips; squeak on the last strokes (sfx: ffmpeg squeak `sine=f=1800:d=0.18,vibrato=f=30:d=0.6,volume=-18dB` ×1–2, between lines — or `door_knob` pitched up, −16 dB) · snore under the line
   - টুম্পা: "দাদুর কাশি বাইরে… দাদু তো এখানে!"
3. (7–10 s) close on বাবলু shaking দাদু's shoulder · দাদু only turns over, keeps snoring · a second outside cough (≥ 2 s after the squeaks), closer · sfx `whoosh_real` low (lowpass 800, −12 dB) as the fog outside darkens
   - বাবলু: "দাদু, ওঠো! দাদু!"
4. (10–14.3 s) back to the glass · ~0.8 s hush (wind only) → one new squeak → under "বাবলু" a new streak starts: "টু…" and stops · close on টুম্পা's face, cold light on one side, she whispers · on the last word: the outside cough again (= the 0.0 s sound) → HARD CUT → loops to frame 1
   - টুম্পা: "নিচে আবার লিখছে… টু…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N14.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 0 | নিশি (দাদুর কাশি, বাইরে) | Dadu (QBmeaeLIrxROjKayhGN9) + echo filter (bhoot §4) | [coughs] ×2, dry, slow | (কাশি — no words) |
| 1 | বাবলু | বাচ্চা ছেলে — Bunty (V5edweUl22SRhFZeRyuH) | [whispers] [scared] | কাচের ওপারে… আমার নাম লিখছে কে? |
| 2 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | দাদুর কাশি বাইরে… দাদু তো এখানে! |
| 3 | বাবলু | Bunty | [scared] urgent whisper | দাদু, ওঠো! দাদু! |
| 4 | টুম্পা | Bhumi G | [whispers] [scared] trembling, trailing off | নিচে আবার লিখছে… টু… |
EL ≈ 100 credits (EL ~2,546 left — checker OPEN 10 Dec). Reuse the cough clip for the 2nd/3rd cough (no extra credits). Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind under it).

## YouTube SEO (H1 family, "চেনা জায়গায় অসম্ভব কেউ" — N13 H4, N15 H3 → not twice in a row)
title: কাচের ওপারে কে লিখছে বাবলুর নাম?! 😱 | নিশির ডাক পর্ব ১৪ | Bhuter Cartoon
(Strategist's 16 Dec title. The name being written is on screen at 0.0 s.)
category: 24
desc:
লোডশেডিংয়ের রাত, ঘষা কাচে বাইরে থেকে কেউ আঙুল দিয়ে লিখছে "বাবলু"। সঙ্গে দাদুর কাশি — অথচ দাদু ওদের পাশেই অঘোরে ঘুমোচ্ছেন। তারপর নিচে নতুন লেখা শুরু হল, "টু…"। এবার কার নাম?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
রাতে জানলার কাচে কখনো অদ্ভুত কিছু দেখেছ? কমেন্টে লেখো 👇
পরের পর্ব: এবার টুম্পার পালা? — পর্ব ১৫ চাইলে কমেন্টে লেখো "১৫", সাবস্ক্রাইব করে রাখো
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 14
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
কাচের ওপারে কে লিখছে বাবলুর নাম?! 😱
বাইরে দাদুর কাশি, অথচ দাদু পাশেই ঘুমিয়ে… তারপর কাচে নতুন লেখা শুরু: "টু…"
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
রাতে জানলার কাচে কখনো অদ্ভুত কিছু দেখেছ? 👇
পর্ব ১৫ আসছে — চাইলে কমেন্টে লেখো "১৫", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
dark room, cold blue fogged window with "বাবলু" wiped into the fog (letters dripping), দাদু asleep below it; বাবলু's shocked face at the right edge · words ["কে লিখল?"] red "লিখল" · `"layout":"bold"` + `"safe":"shorts"` (glass + name + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and is said not to call more than twice — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), ScoopWhoop "The Nishi Daak…" (https://www.scoopwhoop.com/amp/culture/nishi-daak-evil-spirit-that-lures-you-by-imitating-familiar-voice/), rechecked 12 Dec. The cough, the writing on the glass and the names are our fiction (never claimed real). No harm shown: দাদু only sleeps (snoring), the kids stay inside under the লেপ; danger only hinted.
