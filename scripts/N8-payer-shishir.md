# নিশির ডাক পর্ব ৮ — "ভেতরে খিল, তবু বাবলুর পায়ে শিশির?!" — FINAL SCRIPT (script doctor, 10 Dec 2026 11:2x IST) — Sat 12 Dec EVENING slot
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+" = নিশি continues, same rules). Format A, target 13–15 s (≤ 20), 22 spoken words, 4 scenes, 3 characters (দাদু, মা, বাবলু) + no নিশি voice this time. No line over 8 words.
Spec flags (same as N1–N7): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `room` at grey dawn, **`dim` 0.35**, `"grade": {"dark": 0.45, "glow": [820, 520], "glow_color": "#9DB4FF"}` (cold blue dawn light through the window on the right; no lamp — first non-night episode look, still dark), ambience `amb_night` 0.08 fading to `amb_birds` 0.05 (one or two far birds only, nothing cheerful), music Lost Frontier (`mystery__lost-frontier.mp3`; N7 Darkest Child, N6 Ghost Story → no repeat) 0.08. Slow push-in always, light shimmer; never still > 2.5 s.
Continuity: the morning after পর্ব ৭ (বাবলু answered in his sleep, eyes opened, two knocks). He is back in bed — but his bare feet are wet with dew and bits of grass, and the door is still barred from inside. Scare type changes: N6 = written record, N7 = voices → N8 = locked-room proof + the person himself changed (calm, half-smiling). Setting: dawn, by the door and bed (N7 = floor bed at night). Differs from N3 (footprints in the yard): here the proof is ON বাবলু, inside a locked room.
Data fix: strategist 10 Dec — N2's shape (impossible thing in line 1, দাদু voice, 4 scenes, 14–15 s); watcher 10 Dec — one clear object mid-frame, sound at 0.0 s, the end sound = the first sound (loop). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | known voice | at dawn বাবলু's own voice calls from the yard while he lies in bed | 24 | 27 |
| 2 | knock | a knock from inside the wooden almirah | 19 | 23 |
| 3 | whisper | বাবলু whispers "ও বলেছে আজ রাতে আবার আসবে।" first | 20 | 23 |
| 4 | **impossible detail seen** | **frame 1 = the door bar (খিল) shut from inside + বাবলু's bare feet wet with dew and grass; দাদু: "খিল তো ভেতর থেকে বটে… পায়ে শিশির কেনে?"** | **27** | **30** |
| 5 | rule broken | মা: "সাড়া দিয়েছিলি… তাই না?" | 22 | 26 |
**Keep #4:** both halves of the impossibility (locked from inside + he was outside) are on screen in frame 1 and in the first caption, so it works with sound off. #3 becomes the cliffhanger, #1 is saved as an idea for N10 (provisional "নিজের গলায় নিজের নাম").

## Scenes
1. (0–3.5 s) bg `room`, grey-blue dawn · LEFT: wooden door with the bar (খিল) firmly across it (svg prop, clear, x≈260) · RIGHT: বাবলু x≈760 pose sleep on the bed, quilt pulled off his feet — bare feet with dew drops + a few grass blades (svg prop, glistening, the brightest thing mid-right) · দাদু x≈480 pose stand, mood worry, arm point at the feet, look right · sfx at 0.0 s: single water drop (`pop_real`, lowpass 1200, −8 dB, like a drip off his foot) — voice at 0.3 s
   - দাদু: "খিল তো ভেতর থেকে বটে… পায়ে শিশির কেনে?"
2. (3.5–7 s) cut closer: মা x≈560 kneels by the bed (enter left, pose sit), mood scared, shakes বাবলু's shoulder (arm point); বাবলু still asleep
   - মা: "বাবলু! রাতে বাইরে গেছিলি?!"
3. (7–10 s) বাবলু sits up slowly (set pose sit, mood neutral — no fear, blank, look right at the window) · light shimmer
   - বাবলু: "আমি তো… ঘুমিয়ে ছিলাম।"
   - then ~0.7 s hush (music drops, only the far bird / wind) — মা and দাদু exchange a look (set look left/right)
4. (10–14 s) slow push-in on বাবলু's face turned to the window: a faint, calm smile (mood smile, eyes not quite his) — the only "happy" face in the series, used as the scare · after the last word: one water drop (`pop_real`, same as 0.0 s) → HARD CUT → loops to frame 1's drop
   - বাবলু: "ও বলেছে… আজ রাতে আবার আসবে।"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N8.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [scared] [whispers] slow, puzzled | খিল তো ভেতর থেকে বটে… পায়ে শিশির কেনে? |
| 2 | মা শিখা | মহিলা — Kahani G (ZthnDvLLxYzM9qeFVSJe) | [scared] urgent whisper | বাবলু! রাতে বাইরে গেছিলি?! |
| 3 | বাবলু | ছেলে — Bunty (V5edweUl22SRhFZeRyuH) | [confused] flat, dreamy, slow | আমি তো… ঘুমিয়ে ছিলাম। |
| 4 | বাবলু | Bunty — very light `aecho=0.8:0.6:40:0.15` only (a hint, NOT the full Nishi filter) | [whispers] calm, almost happy, slow | ও বলেছে… আজ রাতে আবার আসবে। |
EL ≈ 115 credits. Gaps ≤ 0.5 s except the planned 0.7 s hush before scene 4 (bird/wind under it).

## YouTube SEO (template H4 "প্রমাণ" — N7 H3, N6 H4 → not twice in a row)
title: ভেতরে খিল, তবু বাবলুর পায়ে শিশির?! 😱 | নিশির ডাক পর্ব ৮ | Bhuter Cartoon
(hook = 35 chars ✓; the bar and the wet feet are both on screen in scene 1)
category: 24
desc:
দরজায় খিল ভেতর থেকে দেওয়া — তবু ভোরে বাবলুর খালি পায়ে ভেজা শিশির আর ঘাস! রাতে সাড়া দেওয়ার পর বাবলু কোথায় গিয়েছিল?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
বাবলু রাতে কোথায় গিয়েছিল মনে হয়? কমেন্টে লেখো 👇
পরের পর্ব: ৩ জন ঘরে… দেয়ালে ছায়া ৪টে — পর্ব ৯ চাইলে কমেন্টে লেখো "৯", সাবস্ক্রাইব করে রাখো
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 8

## Facebook + Instagram caption (Bangla, same on both)
ভেতরে খিল, তবু বাবলুর পায়ে শিশির?! 😱
সাড়া দেওয়ার পরের ভোর — দরজা ভেতর থেকে বন্ধ, অথচ বাবলুর পায়ে ভেজা ঘাস। আর ও হাসছে…
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
বাবলু রাতে কোথায় গিয়েছিল মনে হয়? 👇
পর্ব ৯ আসছে কাল সকালে — ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
grey-blue dawn, close on wet bare feet with grass on a bed edge, the barred door dark behind, দাদু's scared face at the side · words ["খিল ভেতরে!"] red "খিল" · `"layout":"bold"` + `"safe":"shorts"`.

## Source
Folk belief only: Nishi lures the one who answers out of the house in a trance — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends", rechecked 10 Dec. The barred door, the wet feet and the promise to return are our fiction; never claimed real. Danger only hinted; বাবলু is an adult (24); no harm shown.
