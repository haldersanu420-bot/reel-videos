# নিশির ডাক পর্ব ১৬ — "টুম্পার খাটের তলায় কারো শোয়ার দাগ?!" — FINAL SCRIPT (script doctor, 12 Dec 2026 17:2x IST) — Wed 16 Dec EVENING slot (NOT yet in the strategist plan — script doctor's own plan from the N15 cliff, same bhoot rules; strategist may swap it; if the owner picks a new ghost for Season 2, this waits)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 13.5–14.5 s (≤ 20), 17 spoken words, 4 scenes, 3 characters (বাবা নিতাই, মা, টুম্পা) + নিশি (never shown — only a body-shape pressed in dust and a creak). No line over 8 words.
Spec flags (same as N1–N15): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `room`, before dawn, লোডশেডিং — the only light is বাবা's টর্চ · **props:** the খাট (right half), raised so the gap under it is visible (svg dark band y≈1120–1300, x≈520–1040); inside the gap a thick grey dust layer with a clear human-shaped hollow lying on its back (svg path, lighter edge = torch catching the dust rim); a folded শাল in the dust beside the head; a dragged trail of smudges leading from the feet LEFT, out from under the খাট toward a tall wooden আলমারি (left edge, its door one finger open) · **`dim` 0.35** · `"grade": {"dark": 0.55, "glow": [760, 1200], "glow_color": "#FFE6A8"}` (torch beam under the খাট; slight hand-shake wobble) · ambience `amb_night` 0.12 · music Ghost Story (`horror__ghost-story.mp3`; N15 Lost Frontier, N14 Echoes of Time → no repeat) 0.08. Slow push-in always + torch wobble; never still > 2.5 s.
Continuity: the same night as পর্ব ১৫ ("ঝুমু…" whispered from under the খাট). বাবা — new hero this time (he had no line since N6) — kneels with the টর্চ while মা holds টুম্পা back at the door. Scare type changes: N14 = sound + writing on glass, N15 = secret broken + a voice inside the room → N16 = silent PROOF seen in torchlight (someone lay right under টুম্পা's bed all night) + it is not there now — its trail leads to the আলমারি. Setting change: low torch angle under a bed (new). Leads to N17: the আলমারির আয়না.
Data fix: watcher 12 Dec — frame 1 = an AWAKE character + a strange thing you can SEE + one short line (FB: N2/N4/N5 with that opening 5.3–6.5 s avg vs N1/N7 sleeping/off-screen-voice opens 3.1–3.9 s) → বাবা awake, the dust body-shape already lit at 0.0 s, no off-screen voice opening; strategist 12 Dec — impossible thing in line 1, line 2 by 2.5 s, ≤4 lines; ~0.8 s hush before the last beat; end sound = first sound (আলমারির ক্যাঁচ → loop). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = বাবা on his knees, torch beam under the খাট lights a human body-shape pressed in thick dust; 0.0 s creak + torch click; বাবা: "খাটের তলায়… কেউ শুয়ে ছিল!"** | **27** | **24** (top) |
| 2 | knock | three knocks from under the খাট, family freezes | 19 | 21 |
| 3 | whisper | "ঝুমু…" again from under the খাট, dark screen | 20 | 23 |
| 4 | rule broken | দাদু: "খাটের তলায় তাকাতে নেই…" while বাবা bends down | 21 | 22 |
| 5 | known object | মায়ের হারানো শাল in the dust, মা: "আমার শাল এখানে কেন?" | 23 | 22 |
**Keep #1** (both scorers' top): sound-off viewers get the shock from the picture alone (a person-shaped hollow, empty), and it is exactly what the watcher's 12 Dec finding asks for. #3 = off-screen voice open (weakest FB opens); #5 is folded into scene 2 as the second beat.

## Scenes
1. (0–3.5 s) low wide angle at floor height · বাবা x≈420 pose kneel (mood scared), torch in hand, beam under the খাট · in the beam: the body-shaped hollow in the dust, empty · sfx at 0.0 s: `door_knob` slowed (asetrate 0.8, −14 dB) = the আলমারি creak (off to the left, nothing moves yet) + torch click · voice at 0.4 s
   - বাবা: "খাটের তলায়… কেউ শুয়ে ছিল!"
2. (3.5–7 s) push-in on the head end of the hollow · the folded শাল in the dust · মা x≈640 pose crouch behind বাবা (mood shock), one hand on her mouth
   - মা: "আমার হারানো শালটা… এখানে কেন?"
3. (7–10.5 s) cut to the door: টুম্পা x≈560 pose stand wrapped in a লেপ (mood scared), looking at her own bed · sfx ~7.5 s `clock_creepy` tick low (−16 dB)
   - টুম্পা: "সারারাত… আমার ঠিক নিচে?"
4. (10.5–14.3 s) torch slides along the dragged smudges from the feet → out from under the খাট → to the আলমারি, its door open one finger · ~0.8 s hush (wind only) · বাবা whispers · on the last word the আলমারি door creaks a little wider (same creak as 0.0 s) → HARD CUT → loops to frame 1
   - বাবা: "দাগটা বেরোয়নি… আলমারিতে ঢুকেছে…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N16.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | বাবা | পুরুষ — Baba Nitai - Bankura (QOYr3nypdizA1FfLykaD) | [whispers] [scared] | খাটের তলায়… কেউ শুয়ে ছিল! |
| 2 | মা | মহিলা — Kahani G (ZthnDvLLxYzM9qeFVSJe) | [whispers] [shocked] | আমার হারানো শালটা… এখানে কেন? |
| 3 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] trembling | সারারাত… আমার ঠিক নিচে? |
| 4 | বাবা | Baba Nitai | [whispers] very slow | দাগটা বেরোয়নি… আলমারিতে ঢুকেছে… |
No নিশি voice this episode (only the creak) → EL ≈ 95 credits (EL ~2,546 left before N8–N15 — checker OPEN 10 Dec; if EL is out, owner voice/N16.mp3 by table order, 1 s gaps). Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind under it).

## YouTube SEO (template H4 "প্রমাণ" — N15 H3, N14 H1 → not twice in a row)
title: টুম্পার খাটের তলায় কারো শোয়ার দাগ?! 😱 | নিশির ডাক পর্ব ১৬ | Bhuter Cartoon
(hook = 35 chars ✓; known person + impossible proof; the dust shape is on screen at 0.0 s.)
category: 24
desc:
লোডশেডিংয়ের রাতে টর্চ জ্বেলে বাবা দেখলেন — টুম্পার খাটের তলায় ধুলোয় একটা মানুষের শোয়ার দাগ, পাশে মায়ের হারানো শাল। কেউ সারারাত ওখানে শুয়ে ছিল… আর দাগটা বেরিয়ে গেছে আলমারির দিকে। ভেতরে কী?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
রাতে খাটের তলায় তাকাতে তোমার ভয় লাগে? কমেন্টে লেখো 👇
পরের পর্ব: আলমারির আয়নায় কে? — পর্ব ১৭ চাইলে কমেন্টে লেখো "১৭", সাবস্ক্রাইব করে রাখো
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 16
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
টুম্পার খাটের তলায় কারো শোয়ার দাগ?! 😱
টর্চের আলোয় ধুলোয় একটা মানুষের দাগ, পাশে মায়ের হারানো শাল… দাগটা গিয়ে থেমেছে আলমারিতে।
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
রাতে খাটের তলায় তাকাতে তোমার ভয় লাগে? 👇
পর্ব ১৭ আসছে — চাইলে কমেন্টে লেখো "১৭", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
floor-level dark shot: বাবা's frightened face lit from below by the torch, the empty body-shape in the dust in front of him · words ["কে শুয়ে ছিল?"] red "শুয়ে" · `"layout":"bold"` + `"safe":"shorts"` (face + dust shape inside x 438–842).

## Source
Folk belief only: Nishi calls at night in a familiar voice — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), mythlok "Nishi Daak" (https://mythlok.com/nishi-daak), rechecked 12 Dec 17:2x. The dust shape, the শাল and the আলমারি trail are our fiction (never claimed folklore or real). No harm shown: nobody is hurt, টুম্পা stays at the door with মা, nothing is seen except the empty dust shape; danger only hinted.
