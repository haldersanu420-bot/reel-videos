# নিশির ডাক পর্ব ৭ — "সাড়া দিতে নেই… ঘুমের ঘোরে দিল বাবলু?!" — FINAL SCRIPT (script doctor, 10 Dec 2026 11:2x IST) — Sat 12 Dec MORNING slot (Season 1 finale)
Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–14 s (≤ 20), 12 spoken words, 4 scenes, 3 characters on screen (মা, টুম্পা, বাবলু) + নিশি only as voices. No line over 8 words.
Spec flags (same as N1–N6): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card (the §7 "কালো পর্দা" idea is dropped — §2 wins; the "Season 1 শেষ / পর্ব ৮" teaser goes only in caption/description). Captions on (big, bottom). bg `room` night, **`dim` 0.35**, `"grade": {"dark": 0.5, "glow": [540, 900], "glow_color": "#FFB347"}` (one hurricane lamp turned low on the floor, centre — watcher 10 Dec: one warm object mid-frame), ambience `amb_night` 0.12 + `clock_creepy` very low under all, music Darkest Child (`suspense__darkest-child.mp3`; N5 Night Vigil, N6 Ghost Story → no repeat) 0.08. Slow push-in always, lamp flicker; never still > 2.5 s.
Continuity: same 3rd night, after পর্ব ৬ (দাদুর গলায় "নিতাই… বাইরে আয়"). Nobody went out; দাদু made everyone sleep together on the floor of one room. Now, late night, the call comes again — this time in the voices of the people sleeping right beside বাবলু. Scare type changes: N5 = object count, N6 = written record → N7 = layered known voices + the rule broken by a sleeping person. Setting: floor bed in the dark (N6 = trunk corner).
Data fix: strategist 10 Dec — copy N2's shape (rule/impossible thing in line 1, ≤ 4 scenes, 14–15 s); watcher 10 Dec — sound at 0.0 s, the "real ones are somewhere else" twist (here: the real মা/টুম্পা are asleep next to him), ~1 s hush right after the scary beat, hard cut at the end. Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **known voice** | **0.0 s: from outside the window মা + টুম্পা together call "বাবলু… ও বাবলু…" — while both are visibly asleep beside him** | **27** | **29** |
| 2 | knock | two knocks on the window glass, everyone asleep | 18 | 20 |
| 3 | whisper | মা whispers the rule "যে-ই ডাকুক, সাড়া দিবি না।" | 16 | 18 |
| 4 | impossible detail seen | মা + টুম্পা asleep; on the window two hand shadows, one with মা's bangles | 25 | 27 |
| 5 | rule broken | বাবলু, asleep, mumbles "হুঁ…" as the first sound | 24 | 25 |
**Keep #1:** the impossibility (their voices outside, their bodies inside) is visible AND audible in the first second, and the yellow caption makes it clear with sound off. #5 is used as the turn (scene 2), so both beats are in.

## Scenes
1. (0–3.5 s) bg `room` night, floor bed: মা x≈300 pose sleep, টুম্পা x≈540 pose sleep, বাবলু x≈790 pose sleep (all mood neutral, eyes closed) · hurricane lamp turned low between them (svg prop, centre, warm) · dark window top-right with frost-blue light · sound at 0.0 s: `clock_creepy` low + voice starts at 0.2 s
   - নিশি (মা + টুম্পা together, echo, outside window): "বাবলু… ও বাবলু…"
2. (3.5–7 s) slow push-in on বাবলু's sleeping face (still pose sleep, mood neutral); lamp flickers
   - নিশি (মা + টুম্পা together, echo, a little closer): "উঠে আয়… আমরা বাইরে।"
   - বাবলু (in his sleep, eyes closed): "হুঁ…"
   - then ~0.8 s hush (music drops out, only clock tick) — the rule is broken
3. (7–10.5 s) cut wider: টুম্পা jerks up (pose sit, mood shock = small jump, look right at বাবলু); মা still asleep · music back in, lower
   - টুম্পা: "দাদা! দু'বারেই সাড়া দিলি?!"
4. (10.5–13.5 s) fast push-in on বাবলু: his eyes snap OPEN (set বাবলু mood shock, look right → at the window); lamp flame shrinks · sfx `knock_wood` two slow knocks on the glass at ~11.8 s (ঠক… ঠক) · HARD CUT right after the second knock (no line, no black, no card) → loops to the voices of scene 1 (same room, same window)

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N7.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | নিশি (মা + টুম্পার গলা একসাথে) | Kahani G (ZthnDvLLxYzM9qeFVSJe) AND Bhumi G (R2uhvdwof9yeSKHWh3sX) — generate the line once in each voice, mix both together (Bhumi G −2 dB, offset +40 ms), then the echo filter (bhoot §4), from outside (−3 dB, slight reverb) | [whispers] slow, sweet, drawn | বাবলু… ও বাবলু… |
| 2 | নিশি (মা + টুম্পা) | same two voices mixed + echo, slightly louder (closer) | [whispers] sweet, coaxing | উঠে আয়… আমরা বাইরে। |
| 3 | বাবলু | ছেলে — Bunty (V5edweUl22SRhFZeRyuH) | [sleepy] [mumbles] very soft, eyes closed | হুঁ… |
| 4 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [scared] [whispers] sharp | দাদা! দু'বারেই সাড়া দিলি?! |
EL ≈ 120 credits (lines 1–2 twice each). Gaps ≤ 0.5 s except the planned 0.8 s hush after line 3 (clock tick under it). Producer: if the two-voice mix sounds muddy, keep Kahani G at full and Bhumi G only as a faint second layer.

## YouTube SEO (template H3 "নিয়ম" — N6 H4, N5 H2 → no repeat in a row)
title: সাড়া দিতে নেই… ঘুমের ঘোরে দিল বাবলু?! 😱 | নিশির ডাক পর্ব ৭ | Bhuter Cartoon
(hook = 38 chars ✓; everything in it is in the video: the rule (টুম্পা's line), the sleeping answer "হুঁ…")
category: 24
desc:
সবাই পাশে ঘুমিয়ে, অথচ জানলার বাইরে মা আর টুম্পার গলায় কে ডাকছে বাবলুকে? ঘুমের ঘোরে বাবলু সাড়া দিয়ে ফেলল… এবার কী হবে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি কখনো ঘুমের মধ্যে কারো ডাকে সাড়া দিয়েছ? কমেন্টে লেখো — আর পর্ব ৮ চাইলে লেখো "৮" 👇
পরের পর্ব: সকালে বাবলুর পায়ে শিশির… — পর্ব ৮ চাইলে কমেন্টে লেখো "৮", সাবস্ক্রাইব করে রাখো
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 7

## Facebook + Instagram caption (Bangla, same on both)
সাড়া দিতে নেই… ঘুমের ঘোরে দিল বাবলু?! 😱
মা আর টুম্পা পাশেই ঘুমিয়ে — তবু বাইরে ওদের গলায় কে ডাকল? আর বাবলু সাড়া দিয়ে ফেলল…
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি কখনো ঘুমের মধ্যে কারো ডাকে সাড়া দিয়েছ? পর্ব ৮ চাইলে লেখো "৮" 👇
সিজন ১ এখানেই শেষ… কিন্তু গল্প নয় — পর্ব ৮ আসছে আজ সন্ধ্যায়, ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
dark room, বাবলু's face with eyes wide open lit by a low lamp, the frosted window behind him with two faint hand shadows · words ["সাড়া দিল!"] red "সাড়া" · `"layout":"bold"` + `"safe":"shorts"` (all key things inside x 438–842).

## Source
Folk belief (no numbers/facts claimed): Nishi calls a sleeper at night in a familiar voice; one who answers is said to follow it in a trance; it calls only twice, so a third call is "safe" — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), rechecked 10 Dec. Voices of two people at once, the floor bed and the knocks are our fiction; never claimed real. Danger only hinted (eyes open + knocks), nothing shown; বাবলু is an adult (24).
