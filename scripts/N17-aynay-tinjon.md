# নিশির ডাক পর্ব ১৭ — "মা-মেয়ে দুজন, আয়নায় তিনজন?!" — FINAL SCRIPT (script doctor, 12 Dec 2026 17:2x IST) — Thu 17 Dec MORNING slot (NOT yet in the strategist plan — script doctor's own plan from the N16 cliff, same bhoot rules; strategist may swap it; if the owner picks a new ghost for Season 2, this waits)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 13.5–14.5 s (≤ 20), 18 spoken words, 4 scenes, 3 characters (টুম্পা, মা, দাদু) + নিশি (never shown — in the mirror ONLY a dark shadow with two pale eyes, bhoot §1; then a voice behind the cloth). No line over 8 words.
Spec flags (same as N1–N16): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `room`, first grey light of a foggy winter morning (still dark), the tall wooden আলমারি from N16 now centre-left, its door wide open and the long mirror on the inside of the door facing camera · **mirror prop:** svg rect x≈380–700, y≈380–1250, silver-grey with a soft sheen; inside it the reflections of টুম্পা and মা (mirrored copies of their sprites, 85% opacity) and BEHIND মা's reflection a third figure = a black human silhouette, edges blurred, two pale eyes (svg, opacity 0.75) — it exists ONLY in the mirror, never in the room · a white চাদর (bedsheet prop) on দাদু's arm in sc 3, thrown over the mirror in sc 4 (svg cloth drop, 0.4 s) · **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [540, 800], "glow_color": "#9DB4FF"}` (cold light from the window, catching the mirror) · ambience `amb_night` 0.12 + low wind · music Darkest Child (`suspense__darkest-child.mp3`; N16 Ghost Story, N15 Lost Frontier → no repeat) 0.08. Slow push-in always; the shadow's eyes blink once in sc 2; never still > 2.5 s.
Continuity: the morning after পর্ব ১৬ (the dust trail ended inside the আলমারি; its door creaked wider). In the grey dawn মা opens the আলমারি to take a warm শাল for টুম্পা — the mirror inside the door faces them. Scare type changes: N15 = a voice inside the room, N16 = silent proof in dust → N17 = a REFLECTION that should not be there (count wrong in the mirror) + the voice moves INTO the mirror. Setting change: dawn, standing at the open আলমারি (new). Leads to N18: the mirror is covered — but who is "inside"? (strategist to plan; it is never shown, only voice/shadow). 1 Poush (Thu 17 Dec, log calendar) is only the date — no custom or ritual claimed.
Data fix: watcher 12 Dec — frame 1 = AWAKE characters + a strange thing you can SEE + one short line (FB N2/N4/N5 openings 5.3–6.5 s vs sleeping/off-screen-voice opens 3.1–3.9 s) → টুম্পা and মা awake at the mirror, the third figure visible at 0.0 s; H2 counting shape = N5's (৭টা থালা, 6.0 s FB, 1,057 plays); strategist 12 Dec — impossible thing in line 1, line 2 by 2.5 s, ≤4 lines; ~0.8 s hush before the last beat; end sound = first sound (মা's voice "টুম্পা…" → loop to টুম্পা's "মা…"). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen (count)** | **frame 1 = টুম্পা and মা at the open আলমারি; in its mirror THREE figures — the third a black shadow with two eyes behind মা; 0.0 s low mirror "hum" + wind; টুম্পা: "মা… আয়নায় আমরা তিনজন কেন?"** | **28** | **25** (top) |
| 2 | door | the আলমারি door creaks open by itself, nobody near | 19 | 22 |
| 3 | reflection wrong | মা moves, her reflection does not | 24 | 24 |
| 4 | known voice | মায়ের গলা from inside the আলমারি calling টুম্পা | 21 | 23 |
| 5 | writing | the mirror fogs from inside, "টুম্পা" appears | 18 | 23 |
**Keep #1** (both scorers' top): a wrong count is the clearest sound-off shock (N5 shape), and the third figure stays a shadow (bhoot §1). #3 would need মা's full double = showing নিশি as a person (§1); #5 repeats N14's glass writing; #4 repeats the voice-outside opens.

## Scenes
1. (0–3.5 s) medium shot from behind-left: টুম্পা x≈760 pose stand wrapped in a লেপ (mood scared, finger pointing), মা x≈880 pose stand holding a folded শাল (mood worry) · the open mirror shows them + the third shadow behind মা's reflection · sfx at 0.0 s: low sine hum (ffmpeg `sine=f=110:d=1.2,volume=-20dB`, fade out) + wind · voice at 0.4 s
   - টুম্পা: "মা… আয়নায় আমরা তিনজন কেন?"
2. (3.5–7 s) push-in on মা's face, frozen, eyes on the mirror only (she does NOT turn round) · in the mirror the shadow's two eyes blink once · মা's hand finds টুম্পা's
   - মা: "পেছনে তাকাস না… চুপ করে দাঁড়া।"
3. (7–10 s) cut: দাদু x≈300 pose walk (mood serious) at the doorway with a white চাদর · sfx ~7.3 s `door_open` soft (−14 dB)
   - দাদু: "আয়নাটা ঢাক! এক্ষুনি!"
4. (10–14.2 s) the চাদর drops over the mirror (`whoosh_real` low, −12 dB) · ~0.8 s hush (wind only) · close on টুম্পা · from BEHIND the cloth, in মা's voice, slow and hurt · the real মা stands beside টুম্পা, mouth shut (sound-off proof) → HARD CUT → loops to frame 1 (টুম্পা's "মা…")
   - নিশি (মায়ের গলা, চাদরের ওপার থেকে): "টুম্পা… আমায় ঢাকলি কেন?"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N17.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | মা… আয়নায় আমরা তিনজন কেন? |
| 2 | মা | মহিলা — Kahani G (ZthnDvLLxYzM9qeFVSJe) | [whispers] [serious] frozen | পেছনে তাকাস না… চুপ করে দাঁড়া। |
| 3 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [urgent] low | আয়নাটা ঢাক! এক্ষুনি! |
| 4 | নিশি (মায়ের গলা, চাদরের ওপার) | Kahani G + echo filter (bhoot §4), muffled extra `lowpass=f=1800` (behind cloth) | [whispers] [sad] very slow | টুম্পা… আমায় ঢাকলি কেন? |
EL ≈ 105 credits (EL ~2,546 left before N8–N16 — checker OPEN 10 Dec warns EL may run out ~16–17 Dec; then owner voice/N17.mp3 by table order, 1 s gaps). Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4.

## YouTube SEO (template H2 "সংখ্যা/গোনা" — N16 H4, N15 H3 → not twice in a row)
title: মা-মেয়ে দুজন, আয়নায় তিনজন?! 😱 | নিশির ডাক পর্ব ১৭ | Bhuter Cartoon
(hook = 28 chars ✓; two people in the room, three in the mirror — on screen at 0.0 s.)
category: 24
desc:
কুয়াশার ভোরে মা আলমারি খুলতেই আয়নায় টুম্পা দেখল — ঘরে ওরা দুজন, আয়নায় তিনজন। মায়ের ঠিক পেছনে একটা কালো ছায়া, দুটো চোখ। দাদু আয়না ঢেকে দিলেন… তখন চাদরের ওপার থেকে মায়ের গলা। ওটা কে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
রাতে আয়নার দিকে তাকাতে তোমার কখনো ভয় লেগেছে? কমেন্টে লেখো 👇
পরের পর্ব: দাদু হাত ধরে হাঁটছেন, অথচ রাস্তায় টুম্পার পায়ের ছাপ নেই — পর্ব ১৮ চাইলে কমেন্টে লেখো "১৮", সাবস্ক্রাইব করে রাখো
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 17
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
মা-মেয়ে দুজন, আয়নায় তিনজন?! 😱
আলমারির আয়নায় মায়ের পেছনে একটা কালো ছায়া… দাদু আয়না ঢাকতেই চাদরের ওপার থেকে মায়ের গলা!
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
রাতে আয়নার দিকে তাকাতে তোমার কখনো ভয় লেগেছে? 👇
পর্ব ১৮ আসছে — চাইলে কমেন্টে লেখো "১৮", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
the open আলমারি mirror in cold light: টুম্পা's frightened face in front, in the mirror behind মা the black shadow with two pale eyes · words ["আয়নায় তিনজন?"] red "তিনজন" · `"layout":"bold"` + `"safe":"shorts"` (face + mirror shadow inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), mythlok "Nishi Daak" (https://mythlok.com/nishi-daak), rechecked 12 Dec 17:2x. The mirror, the third shadow and covering the mirror are our fiction (never claimed folklore, custom or real). No harm shown: nobody is touched, টুম্পা holds মা's hand the whole time, the figure is only a shadow in the glass; danger only hinted.
