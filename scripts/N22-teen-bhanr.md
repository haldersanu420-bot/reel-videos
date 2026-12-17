# নিশির ডাক পর্ব ২২ — "আমরা ২ জন, গরম চায়ের ভাঁড় ৩টে?!" — FINAL SCRIPT (script doctor, 17 Dec 2026 IST) — Tue 22 Dec EVENING slot (a missed slot shifts all by one, order stays)
Plan: strategist 16 Dec 23:50 (count hook H2, bhoot §9.1). Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 22 spoken words, 4 scenes, 2 characters on screen (টুম্পা, দাদু) + নিশি (never shown — only মায়ের গলা behind the locked shutter). No line over 8 words.
Spec flags (same as N1–N21): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `village` at night, light fog, **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [540, 1120], "glow_color": "#FFB347"}` (a small oil lamp on the bench, beside the cups) · ambience `amb_night` 0.12 · music Darkest Child (`suspense__darkest-child.mp3`; N21 Lost Frontier, N20 Ghost Story → no repeat) 0.08. Slow push-in always; steam rises and lamp flickers; never still > 2.5 s.
**Stall (svg, `"behind": true`):** small tin-roof village tea stall, wide shutter x≈170–910, y≈420–1000, pulled fully down, **one big padlock in the middle (≈120 px, light metal so it reads)**. No signboard text, no brand. In front: a wooden bench, top edge y≈1180, full width.
**Cups (svg):** three clay ভাঁড়, each ≈150 px wide, centres x≈360 / 540 / 720, gaps clear so the count reads in half a second on a phone; white steam from all three (two wavy strokes each, `"sway"` 5). They are the brightest thing in frame 1. Fog stays behind the stall, never over the cups or the lock.
Continuity: the two did not board the bus of পর্ব ২১ — they walked away from it and reached a closed tea stall on the road home. One picture tells it; no line explains it. Scare type changes: N20 = wrong time, N21 = the bus and the doubles → N22 = an extra object, then something invisible drinking. Place: tea stall (new).
Data: count hooks are our best FB watch (N9 7.4 s = 52%, N5 6.0 s); frame 1 = awake characters + a visible impossible thing + one short line (watcher 12 + 17 Dec). Voice goes one step closer than N21 (বাবা → মা; watcher 17 Dec).
Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen (count)** | **frame 1 = padlocked stall, empty bench, 3 steaming cups; টুম্পা points: "আমরা দুজন… গরম ভাঁড় তিনটে কেন?"** | **27** | **24** |
| 2 | known voice | মায়ের গলা from inside the locked shutter: "খেয়ে নে…" | 24 | 23 |
| 3 | knock | three knocks from inside the shutter, the lock shakes | 22 | 25 |
| 4 | impossible movement | a cup tilts by itself | 25 | 26 |
| 5 | rule broken | দাদু: "বন্ধ দোকানের চা খেতে নেই" | 16 | 20 |
**Keep #1** although Gemini puts #4 two points higher: the count is the hook type proven on our own page (N9, N5) and it carries the title. #4 is saved for the cliffhanger, #2 is the middle beat, #3's shaking lock goes into scene 3. #5 is an invented "folk rule" → out.

## Scenes
1. (0–3.4 s) HARD start on the full picture: stall, lock, bench, 3 steaming cups · টুম্পা x≈880 pose stand scale ≈0.7, arm point down at the cups (mood shock), দাদু x≈190 pose stand scale ≈0.7 (mood worry, look right) · sfx at 0.0 s: **clay-cup tap** = one `knock_wood` hit, `asetrate=44100*1.5`, −8 dB · voice at 0.4 s
   - টুম্পা: "আমরা দুজন… গরম ভাঁড় তিনটে কেন?"
2. (3.4–6.4 s) cut closer: the big padlock mid-frame, দাদু's face beside it (mood shock), his hand on the lock (arm point) · the lock swings a little (`"sway"` 4) · no sfx
   - দাদু: "দোকানে তো তালা… চা দিলেক কে?"
3. (6.4–10 s) wide again, slow push-in on the shutter: a thin line of yellow light comes on under it, from INSIDE · sfx ~6.4 s `door_knob` low (lock rattle) · both turn their heads to the shutter (mood shock); টুম্পা holds দাদুর sleeve
   - নিশি (মায়ের গলা, শাটারের ভেতর থেকে): "খেয়ে নে, মা… জুড়িয়ে যাবে…"
4. (10–14.5 s) close, seen slightly from above: cups 1 and 2 still full and steaming; **cup 3 slowly tilts by itself towards nobody, its dark tea surface shrinks to empty in ~1.5 s, its steam stops** · ~0.6 s hush before the line (only night + wind) · টুম্পা's shocked face at the top right, eyes on the cup · on the last word cup 3 sets itself down → the same clay-cup tap as 0.0 s → HARD CUT → loops to frame 1 (three full cups)
   - টুম্পা: "দাদু… তিন নম্বরটা… খালি হচ্ছে!"
Draw the tea as an ellipse inside the cup mouth (rx 60 → 0) so the emptying reads with the sound off. Never show a hand, mouth or body at the cup.

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N22.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | আমরা দুজন… গরম ভাঁড় তিনটে কেন? |
| 2 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [whispers] [serious] slow | দোকানে তো তালা… চা দিলেক কে? |
| 3 | নিশি (মায়ের গলা, শাটারের ভেতর) | Kahani G (ZthnDvLLxYzM9qeFVSJe) + echo filter (bhoot §4) | [whispers] slow, sweet, too gentle | খেয়ে নে, মা… জুড়িয়ে যাবে… |
| 4 | টুম্পা | Bhumi G | [whispers] [scared] a breath before "খালি" | দাদু… তিন নম্বরটা… খালি হচ্ছে! |
EL ≈ 105 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind under it).

## YouTube SEO (template H2 "সংখ্যা/গোনা" — N21 H1, N20 H2 → not twice in a row; hook = 33 characters ✓; 2 people + 3 cups on screen at 0.0 s)
title: আমরা ২ জন, গরম চায়ের ভাঁড় ৩টে?! 😱 | নিশির ডাক পর্ব ২২ | Bhuter Cartoon
category: 24
desc:
মাঝরাতের রাস্তায় তালাবন্ধ চায়ের দোকান, অথচ বেঞ্চে তিনটে ভাঁড়ে ধোঁয়া উঠছে। মানুষ মাত্র দুজন। তাহলে তিন নম্বর ভাঁড়টা খাচ্ছে কে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
নির্জন রাস্তায় তোমার জন্য গরম চা সাজানো থাকলে কী করতে? কমেন্টে লেখো 👇
পরের পর্ব: বাড়ি ফিরে টুম্পা দেখল, জানলার ভেতরে সে নিজেই বসে — পর্ব ২৩ চাইলে কমেন্টে লেখো "২৩", সাবস্ক্রাইব করে রাখো
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 22
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
আমরা ২ জন, গরম চায়ের ভাঁড় ৩টে?! 😱
তালাবন্ধ দোকান, তবু বেঞ্চে ধোঁয়া ওঠা চা। আর ভেতর থেকে মায়ের গলা: "খেয়ে নে, মা…"
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
নির্জন রাস্তায় তোমার জন্য গরম চা সাজানো থাকলে কী করতে? 👇
পর্ব ২৩ আসছে — চাইলে কমেন্টে লেখো "২৩", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
three steaming cups in a row under a big padlock, টুম্পার shocked face · words ["৩ নম্বরটা কার?"] red "কার?" · `"layout":"bold"` + `"safe":"shorts"` (lock + cups + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and must not be answered — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The tea stall and the third cup are our fiction (never claimed as folklore or real). Nobody drinks, nobody is harmed.
**Next:** পর্ব ২৩ starts in the রায়বাড়ি yard, the same night.
