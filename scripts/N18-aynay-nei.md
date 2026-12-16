# নিশির ডাক পর্ব ১৮ — "দাদু হাত ধরে, আয়নায় টুম্পা নেই?!" — FINAL SCRIPT (script doctor, 16 Dec 2026 11:4x IST) — Sun 20 Dec EVENING slot (strategist dates of 16 Dec; a missed slot shifts all by one, order stays)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 13.5–14.5 s (≤ 20), 19 spoken words, 4 scenes, 2 characters (টুম্পা, দাদু) + নিশি (never shown — only টুম্পার own voice from the dark behind them). No line over 8 words.
Spec flags (same as N1–N17): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `veranda` at night, fog beyond the railing · **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [540, 760], "glow_color": "#9DB4FF"}` (cold moonlight falling on the glass) · ambience `amb_night` 0.12 + low wind · music Night Vigil (`suspense__night-vigil.mp3`; N17 Darkest Child, N16 Ghost Story → no repeat) 0.08. Slow push-in always; the cloth on the floor stirs in the wind; never still > 2.5 s.
**Mirror (the whole episode):** a tall wooden-framed mirror leaning on the veranda wall, svg prop `"behind": true`, x≈330–750, y≈430–1290 (down to the floor line), silver-blue glass, the same veranda posts and fog drawn faintly inside · **reflection of দাদু:** a second cast id `dadu_m` (`"type": "grandpa"`, same colours, no lines) standing INSIDE the glass area, x≈540, scale ≈0.5, with a cold tint · **টুম্পার reflection is never drawn.** White চাদর lying on the floor at the mirror's foot (it has just slipped off). No extra figure in the glass — that was N17's scare.
Continuity: the night after পর্ব ১৭ (a voice behind the cloth: "টুম্পা… আমায় ঢাকলি কেন?"). দাদু has had the mirror taken out of the bedroom and left on the veranda, covered. Now the চাদর has slipped off by itself. New place (veranda, not the room of N15–N17). Scare type changes: N16 = silent proof in dust, N17 = one figure TOO MANY in the mirror → N18 = somebody MISSING from it, then the missing one speaks. Leads to N19: দাদু takes টুম্পা away from the house the same night, through a closed-down fair.
Data fix (strategist/watcher 16 Dec): frame 1 = AWAKE characters + an impossible thing you can SEE (N2/N4/N5 openings held 5.3–6.5 s on FB; off-screen-voice openings 3.1–3.9 s) · viewers leave at ~4–6 s → the second visible shock (দাদু holds her hand, in the glass his hand is empty) lands at ~5 s · crowded "পাশে শুয়ে, তবু বাইরে গলা" hook avoided. Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = টুম্পা and দাদু in front of the mirror; the glass shows ONLY দাদু; টুম্পা: "দাদু… আয়নায় তুমি আছ, আমি নেই!"** | **28** | **27** (top) |
| 2 | whisper | টুম্পার own voice from behind the cloth | 20 | 25 |
| 3 | knock | two knocks from inside the glass | 23 | 26 |
| 4 | rule broken | "never uncover it" — the cloth slides off by itself | 21 | 22 |
| 5 | known voice | মায়ের গলা from the mirror, glass shows an empty veranda | 19 | 24 |
**Keep #1** (both scorers' top): দাদু's reflection beside the gap makes the missing person clear with the sound off in one second. #4 survives as the cloth already on the floor.

## Scenes
1. (0–3.4 s) medium-wide, HARD start on the full picture: দাদু x≈190 pose stand (mood worry, look right), টুম্পা x≈890 pose stand, arm point at the glass (mood shock, awake) · mirror between them, only `dadu_m` in it · sfx at 0.0 s: one low glass hum (ffmpeg `sine=f=110:d=1.0,volume=-20dB`, fade out) + wind · voice at 0.3 s
   - টুম্পা: "দাদু… আয়নায় তুমি আছ, আমি নেই!"
2. (3.4–6.6 s) cut closer: দাদু steps in and takes টুম্পা's hand (দাদু x≈330, টুম্পা x≈600, arms toward each other, hands meeting), the mirror now at the right edge x≈700–1010 · at ~5 s the glass shows `dadu_m` with his arm out, fingers closed on nothing · sfx ~5.2 s `clock_creepy` (−14 dB)
   - দাদু: "হাতটো দে। ছাড়বি না কিন্তু।"
3. (6.6–9.4 s) push-in on the glass only: the reflected arm of দাদু, hand closed round empty air (svg arm like N9's ARM, pale sleeve) · moonlight flickers once · no sfx
   - টুম্পা: "আয়নায় তোমার হাত… ফাঁকা!"
4. (9.4–14 s) back to scene 1's exact framing (loop frame), they still hold hands, both looking at the glass · ~0.7 s hush with wind + one floorboard creak (`door_open` soft, −16 dB) behind the camera · নিশি speaks from BEHIND them; দাদু's and টুম্পা's eyes slide toward the viewer (`look: front`), টুম্পার mouth stays shut (sound-off proof) → HARD CUT on the last word → "দাদু…" loops into the first "দাদু…"
   - নিশি (টুম্পার গলা, পেছন থেকে): "দাদু… আমি তো এখানে…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N18.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | দাদু… আয়নায় তুমি আছ, আমি নেই! |
| 2 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [serious] low, steady | হাতটো দে। ছাড়বি না কিন্তু। |
| 3 | টুম্পা | Bhumi G | [whispers] [scared] breath before the last word | আয়নায় তোমার হাত… ফাঁকা! |
| 4 | নিশি (টুম্পার গলা, পেছনে) | Bhumi G + echo filter (bhoot §4) | [whispers] [sad] very slow | দাদু… আমি তো এখানে… |
EL ≈ 100 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind + creak under it).

## YouTube SEO (template H4 "প্রমাণ" — N17 H2, N16 H4 → not twice in a row)
title: দাদু হাত ধরে, আয়নায় টুম্পা নেই?! 😱 | নিশির ডাক পর্ব ১৮ | Bhuter Cartoon
(Strategist's "আয়নার সামনে টুম্পা, আয়নায় টুম্পা নেই?!" = same shape as N17's title and over 38 characters → shortened to the hand, which is on screen at ~5 s; the empty place in the glass is there at 0.0 s.)
category: 24
desc:
রাতের বারান্দায় ঢাকা দেওয়া আয়নার চাদর নিজে থেকেই খসে পড়ল। আয়নায় দাদু আছেন, টুম্পা নেই — অথচ দাদু তার হাত ধরেই দাঁড়িয়ে। তখনই পেছন থেকে টুম্পার গলা। তাহলে দাদু কার হাত ধরে আছেন?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে পেছনে ফিরে তাকাতে? কমেন্টে লেখো 👇
পরের পর্ব: ভাঙা মেলার মাইকে কার গলা? — পর্ব ১৯ চাইলে কমেন্টে লেখো "১৯", সাবস্ক্রাইব করে রাখো
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 18
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
দাদু হাত ধরে, আয়নায় টুম্পা নেই?! 😱
আয়নায় দাদুর মুঠো ফাঁকা… আর ঠিক তখনই পেছন থেকে টুম্পার গলা!
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে পেছনে ফিরে তাকাতে? 👇
পর্ব ১৯ আসছে — চাইলে কমেন্টে লেখো "১৯", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
moonlit mirror: in the glass only দাদু with his hand out, fingers round nothing; in front টুম্পার shocked face · words ["আমি কই?"] red "কই" · `"layout":"bold"` + `"safe":"shorts"` (face + empty hand inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), mythlok "Nishi Daak" (https://mythlok.com/nishi-daak); pages found again by search 16 Dec. The mirror, the missing reflection and the empty hand are our fiction (never claimed folklore or real). No harm shown: দাদু holds টুম্পা's hand from scene 2 to the end; danger only hinted.
