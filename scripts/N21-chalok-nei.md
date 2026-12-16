# নিশির ডাক পর্ব ২১ — "বাসে চালক নেই, তবু ভেতরে বাবার গলা?!" — FINAL SCRIPT (script doctor, 16 Dec 2026 17:3x IST) — Tue 22 Dec MORNING slot (a missed slot shifts all by one, order stays)
PROVISIONAL PLAN by script doctor (N21 was not planned): built from N20's cliffhanger + the trend radar idea of 16 Dec ("কুয়াশায় খালি বাস থেকে বাবার গলা 'উঠে আয়'"). Strategist may change the plan before production.
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 14–15 s (≤ 20), 21 spoken words, 4 scenes, 2 characters on screen (টুম্পা, দাদু) + real বাবা only as a phone voice + নিশি (never shown — only বাবার গলা from inside the bus). No line over 8 words.
Spec flags (same as N1–N20): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `village` at night, thick fog, **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [540, 900], "glow_color": "#FFB347"}` (the headlights) · ambience `amb_night` 0.10 + low engine idle (ffmpeg `anoisesrc=c=brown`, lowpass 120, tremolo f=9, −24 dB) · music Lost Frontier (`mystery__lost-frontier.mp3`; N20 Ghost Story, N19 Echoes of Time → no repeat) 0.08. Slow push-in always; fog slides across the lights; never still > 2.5 s.
**Bus (svg, `"behind": true`):** an old village bus seen from the front, x≈230–850, y≈380–1300, rounded dark-blue body, two round yellow headlights, one wide windscreen with a weak yellow bulb inside. **The driver's seat and steering wheel are large and plainly EMPTY, in the middle of the lit windscreen** — the brightest thing in the picture, so it reads on a small phone with the sound off. The wheel turns a little by itself (`"sway"` 6, pivot = wheel centre). No route board text, no number plate, no company name.
Continuity: the same shelter as পর্ব ২০; the voice has just said there will be no dawn. Lights come out of the fog: the first bus they were waiting for. The big clock still hangs at the edge of frame in scene 1 (7:00). Scare type changes: N19 = dead machine, N20 = wrong time → N21 = a vehicle that came for them. Not the N1 pattern again (watcher AVOID): the hook is the empty seat, not a voice beside/outside; the real বাবা is proven elsewhere by phone (watcher DO 16 Dec, n=3; our N4 phone episode = 6,372 FB plays).

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = the bus in the fog, lights on, lit driver's seat empty, টুম্পা pointing: "দাদু… বাসে তো চালকই নেই!"** | **27** | **24** (top) |
| 2 | known voice | বাবার গলা from a dark bus: "টুম্পা… উঠে আয়…" | 23 | 19 |
| 3 | sound | the bus door opens by itself, creak | 21 | 19 |
| 4 | knock | horn + knocking on the window from inside | 20 | 22 |
| 5 | rule broken | "রাতের শেষ বাসে উঠতে নেই" | 16 | 11 |
**Keep #1** (both scorers' top). Gemini's warning — the empty seat may be missed on a small screen — is fixed above: the seat is centred and is the brightest thing. #2 becomes the second beat; #5 is an invented "folk rule".

## Scenes
1. (0–3 s) wide, HARD start on the full picture: bus already there, engine idling, empty lit seat, wheel moving · টুম্পা x≈850 pose stand, arm point (mood shock), দাদু x≈210 pose stand (mood worry) · sfx at 0.0 s: short low horn (ffmpeg two sines 220+277 Hz, 0.35 s, lowpass 900, −12 dB) · voice at 0.4 s
   - টুম্পা: "দাদু… বাসে তো চালকই নেই!"
2. (3–6.6 s) cut to the side door: it folds open by itself, black inside, yellow light on the step · sfx ~3.1 s `door_open` · টুম্পা takes half a step forward, দাদু holds her wrist (arm point)
   - নিশি (বাবার গলা, ভেতর থেকে): "টুম্পা… উঠে আয়… বাড়ি যাব…"
3. (6.6–10 s) close: phone lights up in টুম্পার hand — screen shows **"বাবা"** + green call icon (reuse `phone()` from scripts/specs/N4-spec-maker.py, name changed, no real app look) · sfx ~6.7 s `message_tone` low · she looks from the phone to the open door (mood shock)
   - বাবা (ফোনে): "আমি তো বাড়িতে! তোরা এখনো পৌঁছাসনি?"
4. (10–14.5 s) slow push along the bus to the last window, fogged and yellow: **two dark outlines sit inside — an old man and a long-haired girl, the same shapes as দাদু and টুম্পা** (reuse N9's flat-silhouette drawing, black, no faces) · ~0.7 s hush (engine only) before the line · on her last word the bus lights go out and come on again with the 0.0 s horn → HARD CUT → loops to frame 1
   - টুম্পা: "পেছনের সিটে… আমরাই বসে আছি!"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N21.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | দাদু… বাসে তো চালকই নেই! |
| 2 | নিশি (বাবার গলা, বাসের ভেতর) | Baba Nitai - Bankura (QOYr3nypdizA1FfLykaD) + echo filter (bhoot §4) | [whispers] slow, drawn out, too gentle | টুম্পা… উঠে আয়… বাড়ি যাব… |
| 3 | বাবা (ফোনে, আসল) | Baba Nitai, NO echo; phone tone `highpass=f=400,lowpass=f=3400` | [worried] normal speed, awake | আমি তো বাড়িতে! তোরা এখনো পৌঁছাসনি? |
| 4 | টুম্পা | Bhumi G | [whispers] [scared] breath before "আমরাই" | পেছনের সিটে… আমরাই বসে আছি! |
EL ≈ 110 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (engine under it). Lines 2 and 3 are the same voice: the difference (slow + echo vs quick + phone) must be obvious — listen to them back to back.

## YouTube SEO (template H1 "অসম্ভব গলা" — N20 H2, N19 H5 → not twice in a row)
title: বাসে চালক নেই, তবু ভেতরে বাবার গলা?! 😱 | নিশির ডাক পর্ব ২১ | Bhuter Cartoon
(hook = 36 characters ✓; empty seat at 0.0 s, বাবার গলা at ~3.3 s.)
category: 24
desc:
কুয়াশা ফুঁড়ে একটা বাস এসে দাঁড়াল। আলো জ্বলছে, চালকের সিট ফাঁকা, আর ভেতর থেকে বাবার গলা — "টুম্পা… উঠে আয়…"। অথচ ফোনে বাবা বলছেন, তিনি বাড়িতে। তাহলে বাসে কে? আর পেছনের সিটে ওরা কারা?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে ওই বাসে উঠতে? কমেন্টে লেখো 👇
পরের পর্ব: পেছনের সিটে যারা বসে, তারা কারা? — পর্ব ২২ চাইলে কমেন্টে লেখো "২২", সাবস্ক্রাইব করে রাখো
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 21
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
বাসে চালক নেই, তবু ভেতরে বাবার গলা?! 😱
কুয়াশায় ফাঁকা বাস ডাকছে "উঠে আয়…" — অথচ বাবা তো বাড়িতে, ফোনের ওপারে!
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে ওই বাসে উঠতে? 👇
পর্ব ২২ আসছে — চাইলে কমেন্টে লেখো "২২", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
the bus front in fog with the empty lit driver's seat, টুম্পার shocked face in front · words ["চালক কই?"] red "কই" · `"layout":"bold"` + `"safe":"shorts"` (seat + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and must not be answered — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The driverless bus and the two figures are our fiction (never claimed as folklore or real). No harm shown: দাদু holds টুম্পা back, nobody boards, no accident; danger only hinted.
**For the strategist (N22, open question):** who are the two on the back seat? Not planned yet.
