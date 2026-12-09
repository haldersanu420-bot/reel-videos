# নিশির ডাক পর্ব ২ — "তিনবার ডাকলে নিশি নয়… তবু ওটা কে?!" — FINAL SCRIPT v2 (owner chat, 9 Dec 2026 01:0x — cut from 40 s to ~17 s for the 70–80% retention rule) — Wed 9 Dec EVENING slot (was P12 যখের ধন, cancelled)
Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 15–18 s, 25 spoken words, 4 scenes. Same spec flags as N1 (no badge/headline/tags/bubbles/cards, no black end). dim 0.55–0.65, amb_night + clock tick under everything, dark music 0.08. Slow push-in all the time, lamp flicker; never still > 2.5 s.
Continues straight from পর্ব ১ (same night, same room). Gate: tools/retention_check.py must PASS.

## Scenes
1. (0–4 s) room night, hurricane lamp low · দাদু x≈640 sitting on bed edge, বাবলু + টুম্পা huddled left · sound at 0.0 s: clock tick + দাদু starts speaking at once
   - দাদু: "নিশি দু'বারের বেশি ডাকে না।"
2. (4–8 s) cut to the wooden door (chain) · sfx: three slow knocks (ঠক… ঠক… ঠক) at 4.0 s, voice right after
   - নিশি (as দাদু, echo, outside door): "বাবলু… তিনবার হলো। দরজা খোল।"
3. (8–12 s) বাবলু half up, smiling → টুম্পা grabs his arm, points at দাদু still sitting beside them
   - টুম্পা: "দাদু তো… পাশেই বসে!"
4. (12–16 s) fast push-in on দাদু's face, lamp flickers, mood scared · door chain rattles once right after the line → loop to the clock tick of scene 1
   - দাদু: "আমি তো… কিছু বলিনি।"

## Voice table — ElevenLabs (owner topped up 9 Dec) · owner mp3 voice/N2.mp3 wins if he adds one
| # | character | voice type | emotion | line |
|---|---|---|---|---|
| 1 | দাদু | বুড়ো (Bankura টান) | [whispers] serious | নিশি দু'বারের বেশি ডাকে না। |
| 2 | নিশি (দাদুর গলা) | বুড়ো + echo filter | [whispers] slow, sweet | বাবলু… তিনবার হলো। দরজা খোল। |
| 3 | টুম্পা | মহিলা কমবয়সী | [scared] [whispers] | দাদু তো… পাশেই বসে! |
| 4 | দাদু | বুড়ো | [scared] [whispers] | আমি তো… কিছু বলিনি। |
Producer: EL eleven_v4, one voice per character (VOICE CAST in log), echo filter on line 2 only; gaps between lines ≤ 0.5 s (knocks fill the 4 s mark).

## YouTube SEO
title: তিনবার ডাকলে নিশি নয়… তবু ওটা কে?! 😱 | নিশির ডাক পর্ব ২ | Bhuter Cartoon
category: 24
desc:
দাদু বলেছিলেন নিশি দু'বারের বেশি ডাকে না… তৃতীয় ডাক এল দাদুর গলায় — অথচ দাদু পাশেই বসে! তাহলে দরজার ওপাশে কে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে তৃতীয় ডাকে সাড়া দিতে? কমেন্টে লেখো 👇
পরের পর্ব: পায়ের ছাপ… — সাবস্ক্রাইব করে রাখো
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: same 15 as N1, last one "nishir daak part 2"

## Facebook + Instagram caption
তিনবার ডাকলে নিশি নয়… তবু ওটা কে?! 😱
দরজার ওপাশে দাদুর গলা — অথচ দাদু তো পাশেই বসে!
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে তৃতীয় ডাকে সাড়া দিতে? 👇
পর্ব ৩ আসছে কাল সকালে — ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Echoes of Time" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Source
Culture Trip "Ghostly Bengali Legends" + Wikipedia "Ghosts in Bengali culture": Nishi calls only twice, third call = safe to answer (folk belief). Our twist breaks the rule in fiction; never claimed real.


## Posted (evening producer 9 Dec)
FB 107216060824227_1802617655206008 18:53 · 14.9 s · EL eleven_v4 (Dadu ×3 incl. Nishi+echo, Bhumi G) · music Echoes of Time 0.09 · retention_check PASS (first sound 0.00, still 0.5 s, loop 0.92, frame-1 Y 32) · spec scripts/specs/N2-spec-maker.py
