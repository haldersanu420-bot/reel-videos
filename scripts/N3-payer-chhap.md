# নিশির ডাক পর্ব ৩ — "দরজা পর্যন্ত পায়ের ছাপ, ফেরার ছাপ নেই?!" — FINAL SCRIPT (script doctor, 9 Dec 2026 11:2x IST) — Thu 10 Dec MORNING slot
Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 11–13 s, 16 spoken words, 4 scenes, 3 characters (মা, টুম্পা, বাবলু).
Spec flags (same as N1/N2): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). `dim` 0.55, `"grade": {"dark": 0.5, "glow": [540, 300], "glow_color": "#C9D6FF"}` (cold dawn light through fog), ambience `amb_night` 0.12 (dawn wind) + `amb_birds` very low 0.04 from 2 s (one far bird only), music Lost Frontier (mystery, eerie) 0.08. Slow push-in always, fog drift; never still > 2.5 s.
Continuity: the morning after পর্ব ২ (দাদু: "আমি তো কিছু বলিনি…", door chain rattled). Scare type changes: N1–N2 = voices indoors at night → N3 = silent visual proof outdoors at dawn + one sound from above.
Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | known voice | মায়ের গলায় বাইরে "টুম্পা…", উঠোনে শিশির | 21 | 21 |
| 2 | knock | ভোরে দরজায় ঠক ঠক, খুলতেই ফাঁকা উঠোন | 19 | 20 |
| 3 | whisper | ফিসফিস "আমি ভেতরে…", কুয়াশা | 18 | 19 |
| 4 | **impossible detail seen** | **টুম্পা: "মা! উঠোনে খালি পায়ের ছাপ!" — ছাপ পর্দায় দেখা যায়** | **25** | **25** |
| 5 | rule broken | দাদু "রাতে কেউ দরজা খোলেনি তো?" — শিকল খোলা | 22 | 21 |
**Keep #4:** the only one that works with sound off (the footprints ARE the hook on screen), and it changes the scare type after two voice episodes.

## Scenes
1. (0–3 s) bg `village` dawn, heavy fog, dim 0.55 · wooden door of রায়বাড়ি open, chain hanging loose (from পর্ব ২) · টুম্পা x≈780 stand, mood shock, arm point down · prop: line of bare footprints on wet dew from the gate (far, top-left) to the door (bottom-centre) · sfx at 0.0 s: door_open (creak) — voice starts at 0.3 s
   - টুম্পা: "মা! উঠোনে খালি পায়ের ছাপ!"
2. (3–6 s) slow pan along the prints, gate → door · মা x≈380 stand, mood worry → shock, look down, counting with finger
   - মা: "গেট থেকে… দরজা অবধি।"
3. (6–9 s) cut low angle at the doorstep: prints stop at the threshold, nothing going back · বাবলু x≈560 kneels, mood shock
   - বাবলু: "ফেরার ছাপ… একটাও নেই।"
   - then 0.8 s near-silence (only wind) → sfx at ~8.6 s: slow roof creak overhead (door_open slowed, asetrate 0.8, low-pass) — all three look UP (set look up)
4. (9–12 s) push-in on মা's face, fog, then tilt down to the prints again (= frame 1 composition) · whisper, cut right after the last word → loop to the creak/টুম্পা line
   - মা: "এসেছে… কিন্তু ফেরেনি।"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N3.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মহিলা কমবয়সী — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [scared] urgent, breathy | মা! উঠোনে খালি পায়ের ছাপ! |
| 2 | মা | মহিলা — Kahani G (ZthnDvLLxYzM9qeFVSJe) | [whispers] slow, counting | গেট থেকে… দরজা অবধি। |
| 3 | বাবলু | পুরুষ তরুণ — Bunty (V5edweUl22SRhFZeRyuH) | [scared] [whispers] | ফেরার ছাপ… একটাও নেই। |
| 4 | মা | Kahani G | [whispers] [scared] very slow | এসেছে… কিন্তু ফেরেনি। |
No Nishi voice this episode (no echo filter). EL ≈ 90 credits. Gaps ≤ 0.5 s except the planned 0.8 s before the creak (wind under it).

## YouTube SEO (template H4 — previous episode used H3, so no repeat)
title: দরজা পর্যন্ত পায়ের ছাপ, ফেরার ছাপ নেই?! 😱 | নিশির ডাক পর্ব ৩ | Bhuter Cartoon
category: 24
desc:
রাতে তিনবার ডাকের পরে ভোরে উঠোনে খালি পায়ের ছাপ — গেট থেকে দরজা অবধি… কিন্তু ফেরার ছাপ একটাও নেই! তাহলে ও গেল কোথায়?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
ছাপটা কার মনে হয়? কমেন্টে লেখো 👇
পরের পর্ব: নেটওয়ার্ক নেই, তবু ফোন বাজল… — সাবস্ক্রাইব করে রাখো
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 3

## Facebook + Instagram caption (Bangla, same on both)
দরজা পর্যন্ত পায়ের ছাপ, ফেরার ছাপ নেই?! 😱
ভোরের শিশিরে খালি পায়ের ছাপ — গেট থেকে সোজা আমাদের দরজা অবধি… তারপর আর নেই।
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
ছাপটা কার মনে হয়? 👇
পর্ব ৪ আসছে আজ সন্ধ্যায় — ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
foggy dawn, টুম্পা's scared face at the door, bare footprints leading in · words ["ফেরেনি?"] red "ফেরেনি" · layout center.

## Source
Nishi folklore (familiar voice, calls at night; third call safe) — Wikipedia "Ghosts in Bengali culture", Culture Trip "Ghostly Bengali Legends". Footprints = our fiction, not part of the legend; never claimed real. Not copied from any video.

## Produced (morning producer, 10 Dec)
EL eleven_v4 148 credits (Bhumi G, Kahani G ×2, Bunty) · bg village dawn dim 0.35–0.4, grade dark 0.5 glow [560,1380] #C9D6FF, pale sun disc, fog, dew prints · spec scripts/specs/N3-spec-maker.py · 14.4 s · qc PASS (-17.2 LUFS warn) · retention_check PASS (sound 0.00 s, still 0.6 s, loop 0.96, Y 55).
