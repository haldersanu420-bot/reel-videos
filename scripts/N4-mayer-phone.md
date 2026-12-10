# নিশির ডাক পর্ব ৪ — "নেটওয়ার্ক নেই, তবু মায়ের ফোন?!" — FINAL SCRIPT (script doctor, 9 Dec 2026 11:2x IST) — Thu 10 Dec EVENING slot
Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 17 spoken words, 4 scenes, 2 characters on screen (মামা + নিশি only as a voice).
Made 10 Dec evening with dim 0.35–0.4 + dark 0.5–0.6 (bhoot §2; spec scripts/specs/N4-spec-maker.py), music Echoes of Time.
Spec flags (same as N1–N3): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on. bg `veranda` night, `dim` 0.6, `"grade": {"dark": 0.55, "glow": [600, 900], "glow_color": "#9DB4FF"}` (the phone screen is the only light, from below on মামা's face), ambience `amb_night` 0.12 + crickets, music Echoes of Time (dark, unnerving) 0.08. Slow push-in always; phone glow flickers; never still > 2.5 s.
Continuity: same night as পর্ব ৩'s question "ও এখনো বাড়িতেই?" — everyone sleeps inside; পল্টু মামা says "সব গল্প" and sleeps alone on the বারান্দা (said in the caption, not on screen, to keep the reel short). Scare type changes: N3 = silent proof at dawn → N4 = modern device (phone) + a voice that is suddenly BEHIND him. Setting: outdoor বারান্দা (N1/N2 bedroom, N3 উঠোন).
Who is "মা" here: মামার নিজের মা, who lives in another village (alive, never shown) — the phone shows "মা কলিং". Nothing implies anyone died.
Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | known voice | বৃদ্ধ মায়ের গলায় "খোকা…" অন্ধকারে | 22 | 22 |
| 2 | knock | বারান্দার খুঁটিতে টোকা | 17 | 18 |
| 3 | whisper | কানের কাছে ফিসফিস | 20 | 20 |
| 4 | **impossible detail seen** | **ফোন বাজছে, স্ক্রিনে "মা কলিং" অথচ নেটওয়ার্ক শূন্য দাগ; মামা: "নেটওয়ার্ক নেই… মা ফোন করছে?"** | **26** | **26** |
| 5 | rule broken | মামা হেসে "সব গল্প!" বলে বাইরে শুতে যায় | 19 | 20 |
**Keep #4:** the phone screen ("মা কলিং" + empty bars) explains the impossible thing with sound off in one frame, and it is a new scare type for the series (device, not door/window).

## Scenes
1. (0–3 s) bg `veranda` night, mattress on the floor · মামা x≈520 pose sleep → sits up, mood worry, arm phone · prop: phone close-up inset/large on screen: "মা কলিং" + network bars 0 (all empty) + "No Service" · sfx at 0.0 s: phone vibrate/ring (message_tone looped, buzzy) — voice at 0.4 s
   - মামা: "নেটওয়ার্ক নেই… মা ফোন করছে?"
2. (3–6 s) মামা puts phone to ear, push-in · phone glow on face
   - নিশি (as মামার মা — old woman, from the phone, echo): "খোকা… পুকুরপাড়ে আয়।"
3. (6–9 s) মামা half smile, standing up, looking out to the dark yard (pond far right, mist) · mood neutral → smile
   - মামা: "সব গল্প! মা, তুমি কোথায়?"
4. (9–14 s) 0.8 s near-silence (crickets stop — only a low hum) → the same voice comes NOT from the phone but right behind him (pan audio from phone to centre/behind) · fast push-in on মামা's frozen face, mood shock, eyes wide; a thin shadow grows on the wall behind him (no face, no body) · cut right after the last word; the phone buzz of scene 1 restarts = loop
   - নিশি (same old-woman voice, NO phone filter, closer, whisper): "আমি তো… তোর পেছনেই।"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N4.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | মামা | পুরুষ — Jeet (WL0VSf3NOKCWZFuRJNoV) | [sleepy] [confused] → [scared] | নেটওয়ার্ক নেই… মা ফোন করছে? |
| 2 | নিশি (মামার মায়ের গলা) | মহিলা বুড়ো — Kahani G (ZthnDvLLxYzM9qeFVSJe) made older: asetrate 0.92 + echo filter (bhoot §4) + phone band-pass (highpass 300, lowpass 3000) | [whispers] slow, sweet, drawn | খোকা… পুকুরপাড়ে আয়। |
| 3 | মামা | Jeet | [laughs] nervous, brave | সব গল্প! মা, তুমি কোথায়? |
| 4 | নিশি (মামার মায়ের গলা) | same as #2 but NO phone band-pass, closer, louder by +3 dB | [whispers] very slow, close to the ear | আমি তো… তোর পেছনেই। |
No grandmother voice exists in the VOICE CAST, so Nishi uses মা's EL voice pitched older — the filters make it unnatural anyway (Nishi = an imitation). EL ≈ 100 credits. Gaps ≤ 0.5 s except the planned 0.8 s before line 4 (hum under it).

## YouTube SEO (template H5 — N3 used H4)
title: নেটওয়ার্ক নেই, তবু মায়ের ফোন?! 😱 | নিশির ডাক পর্ব ৪ | Bhuter Cartoon
category: 24
desc:
সবাই ভয়ে ঘরে, মামা "সব গল্প" বলে বারান্দায় শুল… রাতে ফোন বাজল — "মা কলিং", অথচ নেটওয়ার্ক শূন্য! আর গলাটা হঠাৎ এল পেছন থেকে…
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
মামা কি পেছনে তাকাবে? কমেন্টে লেখো 👇
পরের পর্ব: ৬ জনের বাড়ি, থালা ৭টা… — সাবস্ক্রাইব করে রাখো
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 4

## Facebook + Instagram caption (Bangla, same on both)
নেটওয়ার্ক নেই, তবু মায়ের ফোন?! 😱
মামা "সব গল্প" বলে একা বারান্দায় শুল… রাত ২টোয় ফোনে "মা কলিং" — নেটওয়ার্ক শূন্য।
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
মামা কি পেছনে তাকাবে? 👇
পর্ব ৫ আসছে কাল সকালে — ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
মামা's face lit only by the phone, eyes wide; phone screen "মা কলিং" with empty bars; dark shadow behind his shoulder · words ["কে ফোন করল?"] red "ফোন" · layout center.

## Source
Nishi imitates a familiar voice and calls a person out at night (folk belief) — Wikipedia "Ghosts in Bengali culture", Culture Trip "Ghostly Bengali Legends". Phone version = our fiction; never claimed real. Danger only hinted (পুকুরপাড়), nothing shown.
