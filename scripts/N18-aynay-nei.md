# নিশির ডাক পর্ব ১৮ — "দাদু হাত ধরে, রাস্তায় টুম্পার ছাপ নেই?!" — FINAL SCRIPT v2 (script doctor, 17 Dec 2026 IST) — Wed 23 Dec EVENING slot (a missed slot shifts all by one, order stays)
**v2 change (checker 17 Dec):** v1 was a second mirror scare right after N17 (bhoot §9.5: never the same kind of scare twice in a row) → same shock (টুম্পা is missing from the proof), now in the dust of the road instead of the glass. The last line is unchanged, so N19 still follows.
Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13.5–14.5 s (≤ 20), 21 spoken words, 4 scenes, 2 characters (টুম্পা, দাদু) + নিশি (never shown — only টুম্পার own voice behind them). No line over 8 words.
Spec flags (same as every episode): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). No full white flash at cuts (checker OPEN 16 Dec). bg `village` at night, light fog low at the sides, **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [540, 1180], "glow_color": "#9DB4FF"}` (moonlight lying on the pale road) · ambience `amb_night` 0.12 + low wind · music Night Vigil (`suspense__night-vigil.mp3`; N17 Darkest Child, N19 Echoes of Time → no repeat) 0.08. Slow push-in always; fog drifts; never still > 2.5 s.
**Road + prints (svg, `"behind": true`):** a pale dusty village path, wide at the bottom of the frame, narrowing to the dark house far behind. On it **one single line of big bare footprints** (dark, ≥ 70 px long near the camera, smaller going back) on দাদুর side. টুম্পার side of the road is smooth and clearly lit — the empty half must read in one second with the sound off. No prints under captions (keep them y < 1400).
Continuity: the night after পর্ব ১৭ (the voice behind the cloth: "আমায় ঢাকলি কেন?"). দাদু takes টুম্পা out of the house by the village road. New place (N15–N17 room → road). Scare type: N16 = dust shape under a bed, N17 = one too many in the mirror → N18 = somebody who leaves no trace. Leads to N19: the same road goes through the closed-down fair.
Data: frame 1 = awake characters + an impossible thing you can SEE + one short line (watcher 12 + 17 Dec); second shock at ~6.6 s, after the usual 4–6 s drop has been held by line 2. Footprints last used in N3 (FB 5.3 s). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine |
|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = দাদু and টুম্পা hand in hand, one line of prints behind two people; টুম্পা points down** | **27** |
| 2 | whisper | টুম্পার own voice from the fog behind | 20 |
| 3 | knock | two knocks from the dark house far behind | 17 |
| 4 | rule broken | দাদু: "পেছনে তাকাবি না" — she looks | 22 |
| 5 | known voice | মায়ের গলা from the field: "টুম্পা, ফিরে আয়" | 21 |
**Keep #1:** two bodies / one line of prints is clear without sound. #2 stays as the cliffhanger.

## Scenes
1. (0–3.6 s) HARD start on the full picture, seen from the front, the road behind them: দাদু x≈330, টুম্পা x≈740, pose stand scale ≈0.7, hands joined; টুম্পা looks back and points down at the road (mood shock), দাদু mood worry · sfx at 0.0 s: one dry step on dust = `knock_wood` one hit, lowpass 500, −10 dB · voice at 0.3 s
   - টুম্পা: "দাদু… রাস্তায় আমার পায়ের ছাপ নেই!"
2. (3.6–6.6 s) cut closer on দাদু (mood shock → firm): looks at the road, then closes his other hand over hers (arms toward each other) · no sfx
   - দাদু: "হাতটো ছাড়বি না। সামনে চল।"
3. (6.6–9.6 s) cut to the road itself, push-in: a second, **smaller** line of prints appears one by one, about 0.4 s apart, coming towards them from the house · each print = the 0.0 s step sound, softer · only টুম্পার pointing arm at the edge of the frame
   - টুম্পা: "ওই তো আমার ছাপ… একাই আসছে!"
4. (9.6–14 s) back to scene 1's exact framing, they still hold hands; the small prints have stopped right behind টুম্পা · ~0.7 s hush (wind only) · নিশি speaks from BEHIND them; both pairs of eyes slide toward the viewer (`look: front`), টুম্পার mouth stays shut · HARD CUT on the last word → "দাদু…" loops into the first "দাদু…"; frame 1 shows the clean road again
   - নিশি (টুম্পার গলা, পেছন থেকে): "দাদু… আমি তো এখানে…"
Never show a body, feet or a shadow on the second line of prints.

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N18.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | দাদু… রাস্তায় আমার পায়ের ছাপ নেই! |
| 2 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [serious] low, steady | হাতটো ছাড়বি না। সামনে চল। |
| 3 | টুম্পা | Bhumi G | [whispers] [scared] breath before "একাই" | ওই তো আমার ছাপ… একাই আসছে! |
| 4 | নিশি (টুম্পার গলা, পেছনে) | Bhumi G + echo filter (bhoot §4) | [whispers] [sad] very slow | দাদু… আমি তো এখানে… |
EL ≈ 100 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4.

## YouTube SEO (template H4 "প্রমাণ" — N17 H2, N19 H5 → not twice in a row; the empty side of the road is on screen at 0.0 s)
title: দাদু হাত ধরে, রাস্তায় টুম্পার ছাপ নেই?! 😱 | নিশির ডাক পর্ব ১৮ | Bhuter Cartoon
category: 24
desc:
রাতের রাস্তায় দাদু টুম্পার হাত ধরে হাঁটছেন, অথচ ধুলোয় পায়ের ছাপ শুধু একজনের। তখনই পেছন থেকে টুম্পার গলা। তাহলে দাদু কার হাত ধরে আছেন?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে পেছনে ফিরে তাকাতে? কমেন্টে লেখো 👇
পরের পর্ব: ভাঙা মেলার মাইকে কার গলা? — পর্ব ১৯ চাইলে কমেন্টে লেখো "১৯", সাবস্ক্রাইব করে রাখো
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 18
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
দাদু হাত ধরে, রাস্তায় টুম্পার ছাপ নেই?! 😱
হাঁটছে দুজন, ছাপ পড়ছে একজনের… আর ঠিক তখনই পেছন থেকে টুম্পার গলা!
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে পেছনে ফিরে তাকাতে? 👇
পর্ব ১৯ আসছে — চাইলে কমেন্টে লেখো "১৯", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
moonlit road, one line of prints, টুম্পার shocked face looking down · words ["আমার ছাপ কই?"] red "কই" · `"layout":"bold"` + `"safe":"shorts"` (face + prints inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and must not be answered — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The missing footprints are our fiction (never claimed as folklore or real). No harm shown: দাদু holds টুম্পার hand to the end; টুম্পা (19) is an adult.
