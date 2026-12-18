# নিশির ডাক পর্ব ২৭ — "গাছ ৪টে, রসের হাঁড়ি ঝুলছে ৫টা?!" — FINAL SCRIPT (script doctor, 18 Dec 2026 IST) — Fri 1 Jan EVENING slot (a missed slot shifts all by one, order stays)
Plan: strategist 17 Dec 09:50 (H2 visible count; count block N26–29 = 27 + 29, §9.1 OK). Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 20 spoken words, 4 scenes, 2 characters (টুম্পা, দাদু). No line over 8 words.
Spec flags (same as every episode): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). No full white flash at cuts (checker OPEN 16 Dec). bg `village` before dawn **`dim` 0.38** · `"grade": {"dark": 0.5, "glow": [540, 520], "glow_color": "#9DB4FF"}` (cold blue pre-dawn light in the fog, top middle) · ambience `amb_night` 0.12 · music Darkest Child (`suspense__darkest-child.mp3`; N26 Lost Frontier, N25 Ghost Story → no repeat) 0.08. Slow push-in always; fog slides between the trees; never still > 2.5 s.
**Place (svg, new — the খেজুরতলা):** a field edge with **4 date palms in a row** (dark trunks with the criss-cross cut marks, leaf crowns at the top). On each trunk, just under the crown, a round clay হাঁড়ি tied with rope. **Between tree 3 and tree 4 hangs a 5th হাঁড়ি in the fog — NO tree, its rope goes straight up into the dark/fog and ends out of frame.** The count must read in one second: 4 trunks clearly separate, 5 pots on one line.
New sfx (producer makes once, like fire_crackle): `drip` = "টুপ… টুপ" (a drop into a half-full clay pot, hollow, ~1 drop per 0.7 s). Fallback: `pop_real` pitched down −10 semitones, −12 dB.
Continuity: N26 ended on the bamboo path, front দাদু: "টুম্পা… কার হাত ধরে আছিস বটে?". Now, a little later, near dawn: দাদু and টুম্পা (her hand empty now, holding দাদুর হারিকেন-arm side) come out of the bamboo to the খেজুরতলা on the way to the station. Scare type changes: N25 = phone proof, N26 = a hand/touch double → N27 = a COUNT that is wrong, seen from a distance, no voice imitation at all. Leads to N28: they reach the station.
Data used: the visible count hook gave our best FB watch (N9 7.4 s/52%, N5 6.0 s); frame 1 = awake characters + visible impossible thing + one short line (bhoot §9.1); last line = open doubt while the thing is still on screen (§9.3). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **count (visible)** | **frame 1 = 4 palms, 5 pots, the 5th with no tree; টুম্পা: "দাদু, গাছ চারটে… হাঁড়ি পাঁচটা কেন?"** | **27** | 24 |
| 2 | sound | "টুপ… টুপ" then dead silence | 22 | 25 |
| 3 | elder's order | দাদু: "গুনিস না… চোখ নামা, হাঁট।" | 23 | 23 |
| 4 | sudden thing | a pot drops and rolls to their feet | 20 | 26 (top) |
| 5 | whisper | টুম্পা: "গাছের মাথায় কেউ আছে…" | 21 | 25 |
**Keep #1** — our own data says a visible count holds best and it reads with sound off. Gemini's #4 is a jump with nothing to count and shows the scare at once → out. #3 = the middle beat (an elder's spoken instruction, the watcher's 18 Dec DO; it is NOT presented as folklore), #2 = the turn.

## Scenes
1. (0–3.4 s) HARD start on the full picture: 4 palms + 5 pots high in the frame, fog; টুম্পা x≈420 and দাদু x≈640 lower part, pose stand scale ≈0.55, both looking up (টুম্পা arm point at the 5th pot, mood shock; দাদু mood worry, হারিকেন low and dim) · sfx at 0.0 s: `drip` "টুপ… টুপ" · voice at 0.4 s
   - টুম্পা: "দাদু, গাছ চারটে… হাঁড়ি পাঁচটা কেন?"
2. (3.4–6.6 s) দাদু grabs টুম্পার arm and turns her face down (mood worry → serious); behind them the 5th pot still hangs, `drip` goes on
   - দাদু (ফিসফিস): "গুনিস না… চোখ নামা, হাঁট।"
3. (6.6–9.8 s) push-in on the 5th pot: at 6.8 s the drip **stops dead** (only wind) · the pot swings once, slowly, though no other pot moves · টুম্পা looks up again (mood shock)
   - টুম্পা: "দাদু… টুপটুপ থেমে গেল!"
4. (9.8–14.3 s) close on the 5th pot and its rope going up into the fog · ~0.6 s hush · the rope tightens and the pot rises a little, as if someone above pulls it — nothing is seen above, only fog and dark · on the last word cut → `drip` from 0.0 s restarts → loops to frame 1
   - টুম্পা: "দাদু… ওটা ধরে আছে কে?"
Nothing is ever shown at the top of the rope: no hand, no face, no head, no throat-from-the-tree, no blood. Nobody is hurt.

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N27.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | দাদু, গাছ চারটে… হাঁড়ি পাঁচটা কেন? |
| 2 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), clean, NO echo | [whispers] [serious] firm | গুনিস না… চোখ নামা, হাঁট। |
| 3 | টুম্পা | Bhumi G | [scared] fast whisper | দাদু… টুপটুপ থেমে গেল! |
| 4 | টুম্পা | Bhumi G | [whispers] [terrified] very slow | দাদু… ওটা ধরে আছে কে? |
EL ≈ 80 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind under it).

## YouTube SEO (template H2 "সংখ্যা/গোনা" — N26 H4, N25 H5 → not twice in a row; trees + pots are on screen at 0.0 s)
title: গাছ ৪টে, রসের হাঁড়ি ঝুলছে ৫টা?! 😱 | নিশির ডাক পর্ব ২৭ | Bhuter Cartoon
category: 24
desc:
ভোরের আগে কুয়াশার খেজুরতলা। গাছ চারটে, অথচ রসের হাঁড়ি ঝুলছে পাঁচটা। পাঁচ নম্বরটা ঝুলছে কীসে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে ওপরে তাকাতে, না চোখ নামিয়ে হাঁটতে? কমেন্টে লেখো 👇
পরের পর্ব: ফাঁকা স্টেশন, ফোনে মামা বলছে সে বাড়িতে — তাহলে বেঞ্চে কে বসে? পর্ব ২৮ চাইলে কমেন্টে লেখো "২৮", সাবস্ক্রাইব করে রাখো
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 27

## Facebook + Instagram caption (Bangla, same on both)
গাছ ৪টে, রসের হাঁড়ি ঝুলছে ৫টা?! 😱
ভোরের খেজুরতলায় পাঁচ নম্বর হাঁড়ির নিচে কোনো গাছ নেই। টুপটুপ শব্দটা হঠাৎ থেমে গেল…
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে ওপরে তাকাতে, না চোখ নামিয়ে হাঁটতে? 👇
পর্ব ২৮ আসছে — চাইলে কমেন্টে লেখো "২৮", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
the 5 pots on one line with the 5th in fog and no tree, টুম্পার scared upturned face below · words ["৫ নম্বরটা কার?"] red "কার?" · `"layout":"bold"` + `"safe":"shorts"` (5th pot + face inside x 438–842).

## Source
Folk belief only: Nishi — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). Real background only (not said as a fact on screen): in Bengal winters the সিউলি ties clay pots to date palms in the evening and takes the sap down early in the morning — The Better India (https://thebetterindia.com/food/bengal-nolen-gur-winter-season-climate-change-12717044/), Mongabay India 2020 (https://india.mongabay.com/2020/02/villagers-in-bengal-tap-into-palm-sap-to-boost-livelihoods). The 5th pot is our fiction (never claimed as folklore or real). দাদুর "গুনিস না" is a character's order, not a folk rule. No harm shown.
**Next:** পর্ব ২৮ = ফাঁকা স্টেশন, ফোনে মামা বাড়িতে, বেঞ্চে তবু কে (strategist's plan).
