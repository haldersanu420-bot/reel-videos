# নিশির ডাক পর্ব ১৯ — "মেলার মাইক বন্ধ, তবু মায়ের গলা?!" — FINAL SCRIPT (script doctor, 16 Dec 2026 11:4x IST) — Mon 21 Dec MORNING slot (strategist dates of 16 Dec; a missed slot shifts all by one, order stays)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 13.5–14.5 s (≤ 20), 19 spoken words, 4 scenes, 2 characters (টুম্পা, দাদু) + নিশি (never shown — only মায়ের গলা from a dead loudspeaker). No line over 8 words.
Spec flags (same as N1–N18): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `village` at night, thick fog, **`dim` 0.4** · `"grade": {"dark": 0.5, "glow": [300, 1000], "glow_color": "#FFB347"}` (the only warm light = দাদুর হারিকেন; reuse `lamp()` from scripts/specs/N9-spec-maker.py) · ambience `amb_night` 0.12 + low wind · music Echoes of Time (`suspense__echoes-of-time.mp3`; N18 Night Vigil, N17 Darkest Child → no repeat) 0.08. Slow push-in always; lantern flame sways; never still > 2.5 s.
**Fairground (svg, `"behind": true`):** two or three shuttered stalls under tarpaulin, a still নাগরদোলা as a black outline far back, loose paper bunting — everything unlit · **loudspeaker = the one clear object, mid-frame:** a big grey horn on a bamboo pole, x≈600, y≈420, size ≈300 px; when it "speaks" it trembles (`"sway"` 3) and 3 thin pale sound arcs pulse from its mouth (svg, no text), so sound-off viewers see it is the horn that talks · no real fair is named, no shop names or signs.
**The wire:** keep the pole below the horn out of frame (or behind the stall roof) in sc 1–3 — the cut end is the last shot's reveal, so it must not be seen earlier.
Continuity: the same night as পর্ব ১৮ (টুম্পার own voice behind them: "দাদু… আমি তো এখানে…"). দাদু did not look back — he kept hold of টুম্পার hand, lit the হারিকেন and walked on, to take her to a relative's for the night; the short way goes through the village fair that has already packed up. NEW PLACE (outdoors, fairground; N15–N17 room, N18 village road). Scare type changes: N17 = wrong reflection, N18 = missing footprints (v2) → N19 = a machine that cannot work, speaking in মায়ের গলা. Leads to N20: they wait for morning, and it does not come.
Data fix (strategist/watcher 16 Dec): N4 is the same family of hook (a device with no network, মায়ের গলা; FB 6,372 plays, 5.3 s, 11 follows) → repeated with a new device and place; frame 1 = AWAKE characters + the visible impossible thing, টুম্পা speaks first (openings with only an off-screen voice held 3.1–3.9 s); viewers leave at ~4–6 s → the horn itself speaks at ~3.3 s and দাদু's answer comes by 6 s. Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = dark shut fair, the dead horn trembling with sound arcs, টুম্পা + দাদু staring up at it, crackle at 0.0 s; টুম্পা: "মাইক তো বন্ধ… মা ডাকছে কীভাবে?"** | **27** | **26** (top) |
| 2 | known voice | মায়ের গলা from the horn first, over an empty fair | 22 | 23 |
| 3 | impossible detail (other) | the empty নাগরদোলা turns by itself | 24 | 25 |
| 4 | knock | knocking from inside a shut stall | 18 | 21 |
| 5 | rule broken | "মেলা ভাঙলে পেছনে তাকাতে নেই" — she looks | 19 | 20 |
**Keep #1** (both scorers' top): same words as the title in the first 3 seconds, and the voice of #2 becomes the second beat. #5 also invents a "folk rule" we cannot source.

## Scenes
1. (0–3.3 s) wide, HARD start on the full picture: horn mid-frame with arcs already pulsing · দাদু x≈250 pose stand, হারিকেন raised (arm up, mood worry), টুম্পা x≈830 pose stand, arm point up (mood shock) · sfx at 0.0 s: 0.35 s loudspeaker crackle (ffmpeg `anoisesrc=d=0.35:c=pink:a=0.5,highpass=f=900,lowpass=f=3500,volume=-14dB`) · voice at 0.4 s
   - টুম্পা: "মাইক তো বন্ধ… মা ডাকছে কীভাবে?"
2. (3.3–6.3 s) push-in on the horn, fog moving behind it, arcs pulse with each word, the horn trembles · no people in frame
   - নিশি (মায়ের গলা, মাইক থেকে): "টুম্পা… বাড়ি আয়…"
3. (6.3–9.3 s) cut close: দাদু pulls টুম্পা in beside him (দাদু x≈380, টুম্পা x≈700), she is about to answer, his palm is up (arm up, mood serious) · sfx ~6.4 s `whoosh_real` low (lowpass 800, −14 dB) as the fog rolls over the stalls
   - দাদু: "মা তো বাড়িতে… সাড়া দিবি না!"
4. (9.3–14 s) দাদু lifts the হারিকেন, camera tilts down the bamboo pole from the horn: the wire hangs loose, its end cut clean, swaying in the light (`"sway"` 5) · ~0.7 s hush (wind only) before he speaks · the arcs start pulsing again above on his last word, crackle (= the 0.0 s sound) → HARD CUT → loops to frame 1
   - দাদু: "মাইকের তারটো তো… কাটা!"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N19.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | মাইক তো বন্ধ… মা ডাকছে কীভাবে? |
| 2 | নিশি (মায়ের গলা, মাইকে) | মহিলা — Kahani G (ZthnDvLLxYzM9qeFVSJe) + echo filter (bhoot §4), then horn tone `highpass=f=450,lowpass=f=2800` | [whispers] [sad] slow, drawn out | টুম্পা… বাড়ি আয়… |
| 3 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [whispers] [urgent] | মা তো বাড়িতে… সাড়া দিবি না! |
| 4 | দাদু | Dadu | [whispers] [scared] long stop before the last word | মাইকের তারটো তো… কাটা! |
EL ≈ 100 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind under it). Check line 2 is still easy to understand after both filters; if not, drop the horn tone, keep the echo.

## YouTube SEO (template H5 "যন্ত্র" — N18 H4, N17 H2 → not twice in a row)
title: মেলার মাইক বন্ধ, তবু মায়ের গলা?! 😱 | নিশির ডাক পর্ব ১৯ | Bhuter Cartoon
(The dead loudspeaker is on screen at 0.0 s, মায়ের গলা at ~3.3 s.)
category: 24
desc:
মেলা ভেঙে গেছে, দোকান বন্ধ, চারদিকে কুয়াশা। অথচ বাঁশের মাথার মাইক থেকে মায়ের গলা — "টুম্পা… বাড়ি আয়…"। মা তো বাড়িতে। দাদু হারিকেন তুলে দেখলেন, মাইকের তারটাই কাটা। তাহলে ডাকছে কে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
ফাঁকা জায়গায় কখনো চেনা গলা শুনেছ? কমেন্টে লেখো 👇
পরের পর্ব: ঘড়িতে সকাল, বাইরে তবু রাত? — পর্ব ২০ চাইলে কমেন্টে লেখো "২০", সাবস্ক্রাইব করে রাখো
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 19
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
মেলার মাইক বন্ধ, তবু মায়ের গলা?! 😱
ভাঙা মেলার কুয়াশায় মাইক ডাকছে "টুম্পা… বাড়ি আয়…" — অথচ মাইকের তারটাই কাটা!
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
ফাঁকা জায়গায় কখনো চেনা গলা শুনেছ? 👇
পর্ব ২০ আসছে — চাইলে কমেন্টে লেখো "২০", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
fog, the big grey horn on its bamboo pole above টুম্পার shocked face lit by the হারিকেন · words ["মাইকে কে?"] red "কে" · `"layout":"bold"` + `"safe":"shorts"` (horn + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and must not be answered — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), mythlok "Nishi Daak" (https://mythlok.com/nishi-daak); pages found again by search 16 Dec. The fair, the loudspeaker and the cut wire are our fiction (never claimed folklore or real; no real fair named). No harm shown: দাদু keeps টুম্পা beside him, nobody answers the call; danger only hinted.
