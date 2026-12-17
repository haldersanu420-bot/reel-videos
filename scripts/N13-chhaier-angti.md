# নিশির ডাক পর্ব ১৩ — "দাদু ঘরে, তবু ছাইয়ে দাদুর আংটি?!" — FINAL SCRIPT (script doctor, 11 Dec 2026 17:2x IST) — Tue 15 Dec MORNING slot (PROVISIONAL: strategist N13 line; if the owner picks a new ghost for Season 2, this waits)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 14–14.5 s (≤ 20), 18 spoken words, 4 scenes, 2 characters (টুম্পা, দাদু) + নিশি (never shown — only what it left behind: the ring, the ash). No line over 8 words.
Spec flags (same as N1–N12): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). **Scene 1 (courtyard at dawn):** bg `"#1A2036"` + svg props: mud yard floor (y≥1300, #3A3530), a round patch of cold grey ash mid-frame (x≈540 y≈1220, burnt straw bits, one thin smoke thread rising), 3 slow fog bands (white, opacity 0.2–0.3, drifting ~20 px/s), **the silver ring with the red stone** lying in the ash (same svg ring prop as N12, glint anim) · **Scene 2–4 (room at dawn):** bg `room`, cold blue light from the window · **`dim` 0.35** everywhere · `"grade": {"dark": 0.5, "glow": [540, 1220], "glow_color": "#9DB4FF"}` in scene 1 (cold dawn on the ash), `"glow": [860, 520]` same colour in the room (window) · ambience `amb_night` 0.10 + soft dawn wind (no birds — keep it eerie) · music Night Vigil (`suspense__night-vigil.mp3`; N11 Ghost Story, N12 Darkest Child → no repeat) 0.08. Slow push-in always + fog drift / smoke thread; never still > 2.5 s.
Continuity: the morning after পর্ব ১২ (the two hands at the fire wore দাদুর আংটি; দাদু's finger was bare: "আংটিটা তো… আমার হাতেই ছিল…"). The fire is dead, the ash is cold. Scare type changes: N11 = calls heard in fog, N12 = something SEEN at night (hands) → N13 = proof found by daylight + the ghost may have used দাদু himself (he answered in his sleep and remembers nothing). Setting: dawn (first daylight episode since N3/N8), ash patch + দাদুর খাট. Fits owner's LONG L3 (দাদু answered the third call in 1982; L3 sits between N6 and N7) — no clash. Leads to N14 (strategist to plan): what did দাদু answer, and who goes next?
Data fix: strategist 11 Dec — impossible thing ON SCREEN in line 1 (ring in ash), ≤4 spoken lines, 14–15 s, new sound/cut every 2–3 s; watcher 11 Dec — one clear object mid-frame (the ring), end sound = first sound (loop: metal "ting"). Watcher 11 Dec also suggests a spoken viewer question in the last 3 s — NOT used here: bhoot-series §2/§8.3 = the last line is the cliffhanger and loops to frame 1; the comment question stays in caption/description (+ "পর্ব ১৪ চাইলে লেখো ১৪", watcher 9 Dec). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = cold grey ash in foggy dawn, দাদুর red-stone ring glinting in it, টুম্পার হাত picks it up: "ছাই ঠান্ডা… আংটিটা এখনো গরম!"** | **26** | 23 |
| 2 | known voice | দাদুর গলায় from the yard "টুম্পা, আংটিটা তোল" while দাদু sleeps inside | 22 | 25 |
| 3 | rule | দাদু: "সাড়া দিলে নিশি কিছু একটা নিয়ে যায়।" | 19 | 27 |
| 4 | proof | ash footprints from the cold fire to দাদুর খাট | 25 | 28 |
| 5 | sound | metal "ting" in the dark, then the fog yard | 16 | 22 |
**Keep #1** (Gemini liked #4): footprints were already the scare in N3 (ছাপ) and N8 (ভেজা পা) — a third time is the "same mould" the rulebook warns about; #3 is a rule with nothing on screen (N2 drop lesson); #2 repeats the voice-outside open of N1/N7. #1 shows the N12 cliff object in second 1 (series viewers recognise it at once) and adds a new impossible detail (cold ash, warm ring) that reads in the caption with sound off. The ash proof from #4 is kept smaller, in scene 3 (ash on দাদুর চাদর, not footprints).

## Scenes
1. (0–3.5 s) foggy dawn courtyard · the cold ash patch mid-frame, the ring glinting in it (brightest thing in the frame) · টুম্পার হাত (svg hand + shawl edge, from bottom-right) reaches in and lifts the ring; she flinches as if it is hot, the ring rocks in her palm · sfx at 0.0 s: metal "ting" (ffmpeg, 0.6 s: `sine=f=2600:d=0.6,afade=t=out:st=0.05:d=0.55,volume=-14dB` mixed with `sine=f=3900:d=0.4` −20 dB) + dawn wind (`amb_night` low) — voice at 0.3 s
   - টুম্পা: "ছাই ঠান্ডা… আংটিটা এখনো গরম!"
2. (3.5–7 s) cut inside, bg `room`, blue window light · দাদু x≈650 pose sit on the bed edge, mood tired/worry, shawl round him, his right hand on his knee — **finger bare, pale ring-mark** (svg, same as N12 end) · টুম্পা x≈300 pose stand, mood scared, holding the ring out on her open palm · sfx ~3.6 s: `door_open` short (−14 dB, she has just come in)
   - টুম্পা: "দাদু, রাতে উঠোনে গিয়েছিলে?"
3. (7–10.5 s) push-in on দাদু looking down: **grey ash streaks on the hem of his shawl and the edge of the লেপ** (svg ash smudges), a burnt straw bit stuck to the shawl · দাদু mood shock, slowly lifts the hem · sfx ~7.3 s: `swoosh` cloth (−14 dB); ~9 s low `whoosh_real` (lowpass 800, −12 dB)
   - দাদু: "আমার চাদরে… উঠোনের ছাই?"
4. (10.5–14.5 s) close on দাদু's face, blue window glow on one side · a ≤ 0.8 s hush (wind under it) · he whispers, eyes on the window · on the last word টুম্পার palm tilts and the ring falls → metal "ting" (same as 0.0 s) → HARD CUT → loops to frame 1 (ring in the ash)
   - দাদু: "কাল রাতে… আমিও সাড়া দিয়েছি…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N13.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | ছাই ঠান্ডা… আংটিটা এখনো গরম! |
| 2 | টুম্পা | Bhumi G | [scared] [whispers] | দাদু, রাতে উঠোনে গিয়েছিলে? |
| 3 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [whispers] [scared] slow | আমার চাদরে… উঠোনের ছাই? |
| 4 | দাদু | Dadu | [whispers] [sad] shaky, trailing off | কাল রাতে… আমিও সাড়া দিয়েছি… |
No Nishi voice (the proof is the scare). EL ≈ 90 credits (EL ~2,936 left — checker OPEN 10 Dec). Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind under it).

## YouTube SEO (template H4 "প্রমাণ" — N12 H2, N11 H3 → not twice in a row)
title: দাদু ঘরে, তবু ছাইয়ে দাদুর আংটি?! 😱 | নিশির ডাক পর্ব ১৩ | Bhuter Cartoon
(hook = 31 chars ✓; matches N12's teaser; the ring in the ash is frame 1)
category: 24
desc:
আগুন নিভে গেছে, ছাই ঠান্ডা — অথচ ছাইয়ের মধ্যে দাদুর আংটি এখনো গরম। দাদুর চাদরে উঠোনের ছাই, কিন্তু দাদুর কিছুই মনে নেই। তাহলে কাল রাতে উঠোনে কে গিয়েছিল?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি কখনো ঘুমের ঘোরে কারো ডাকে সাড়া দিয়েছ? কমেন্টে লেখো 👇
পরের পর্ব: দাদু কাকে সাড়া দিয়েছিলেন? — পর্ব ১৪ চাইলে কমেন্টে লেখো "১৪", সাবস্ক্রাইব করে রাখো
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 13
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
দাদু ঘরে, তবু ছাইয়ে দাদুর আংটি?! 😱
ছাই ঠান্ডা, আংটি গরম — আর দাদুর চাদরে উঠোনের ছাই। দাদুর কিছুই মনে নেই।
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি কখনো ঘুমের ঘোরে কারো ডাকে সাড়া দিয়েছ? 👇
পর্ব ১৪ আসছে — চাইলে কমেন্টে লেখো "১৪", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
foggy blue-grey dawn, a small heap of grey ash in the middle, the silver ring with the red stone glowing in it; দাদু's shocked face at the right edge, lit cold blue · words ["কার আংটি?"] red "আংটি" · `"layout":"bold"` + `"safe":"shorts"` (ash + ring + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice, is said not to call more than twice, and a person who answers is said to follow it as if in a trance — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), checked 10 Dec (checker 11 Dec ✓). The ring, the warm ring in cold ash and দাদু's lost night are our fiction (not folklore, never claimed real). No harm shown; দাদু is fine, only scared; everyone on screen is an adult or টুম্পা safe at home.
