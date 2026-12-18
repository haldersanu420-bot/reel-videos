# নিশির ডাক পর্ব ২৮ — "ফোনে মামা বাড়িতে, বেঞ্চে তবু কে বসে?!" — FINAL SCRIPT (script doctor, 18 Dec 2026 IST) — Sat 2 Jan EVENING slot (a missed slot shifts all by one, order stays)
Plan: strategist 17 Dec 23:50 (H5 phone-proof, bhoot §9.2 — once per 4, last one N25 → OK). Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 23 spoken words, 4 scenes, 2 characters on screen (দাদু, টুম্পা) + মামা only as a voice on the phone + the bench figure (never its face). No line over 8 words.
Spec flags (same as every episode): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). No full white flash at cuts (checker OPEN 16 Dec). bg `night` (station) **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [800, 430], "glow_color": "#9DB4FF"}` (one cold platform bulb, top right) · ambience `amb_night` 0.12 + soft wind · music Night Vigil (`suspense__night-vigil.mp3`; N27 Darkest Child, N26 Lost Frontier → no repeat) 0.08. Slow push-in always; fog drifts along the platform; the bulb flickers lightly; never still > 2.5 s.
**Place (svg, new — a small village halt station):** low platform edge across the lower third, a plain wooden bench at right (x≈640–960, y≈900–1080), one pole with a bare bulb above it, an empty railway line and fog behind. A station-name board ONLY as a blank dark plank (no real station name, no letters). No train, no faceless passengers (strategist: station titles weak, rival look-alikes).
**The bench figure (svg, core image):** someone sitting on the bench, seen from the SIDE (not the back — N26 used a back), wrapped head-to-shoulder in মামার green-and-red checked মাফলার (same muffler as মামা's sprite in N25), the muffler covers the whole face; hands hidden in the lap. It never stands, never speaks. Its face is never shown, in any frame.
**Phone (svg):** দাদু holds an old button-style phone up at chest height, screen lit, big text "মামা কলিং" (caption-sized, the only text on screen besides captions) + a green speaker icon. Ring sfx: `message_tone` once at 0.0 s (fallback `notification`).
Continuity: N27 ended at the খেজুরতলা before dawn ("দাদু… ওটা ধরে আছে কে?"). They walk on and reach the station where মামা said he was waiting (N25: "আমি তো স্টেশনে!"). Now মামা says he is at the Roy house — where N25's door was. Scare type changes: N26 = a hand you hold, N27 = a wrong count far away → N28 = two places at once, proved by a phone, plus a silent double. Leads to N29: মা sends বাবলু and টুম্পা away to মামাবাড়ি for the night.
Data used: phone-proof = our N4 (FB 6.4K, 11 followers) + outside CBXBlZN8YwU (bhoot §9.2); frame 1 = awake characters + visible impossible thing + one short line (§9.1); last line = a character's open doubt with the scary thing still on screen (§9.3). Watcher 18 Dec: YT likes ≈ 0 → caption question asks for an own-experience answer, not yes/no. Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen + phone** | **frame 1 = "মামা কলিং" on দাদুর phone, behind them on the bench someone in মামার মাফলার; মামা (speaker): "আমি তো তোদের বাড়িতে, চা খাচ্ছি!"** | **27** | 24 |
| 2 | known sound | the bench figure coughs exactly like মামা; টুম্পা: "মামা?" | 22 | 24 |
| 3 | count | bulb flickers, the bench has one more person | 21 | 25 |
| 4 | elder's order | দাদু: "পেছনে তাকাস না" | 19 | 26 (top) |
| 5 | whisper | টুম্পা: "দাদু, মামার মাফলার বেঞ্চে বসে আছে!" | 24 | 25 |
**Keep #1.** The phone screen + the muffler figure tell the whole impossible thing in frame 1 even with sound off, and the first spoken line (0.4 s) is the impossible fact itself (§8.1). Gemini's #4 is a generic order with nothing visible to explain it. #5 becomes line 2's idea. #3 would be a count right after N27's count → kept for N29.

## Scenes
1. (0–3.6 s) HARD start on the full picture: platform + fog + bench; দাদু x≈330 and টুম্পা x≈500, pose stand scale ≈0.6, lower left, both facing the camera, দাদু arm "phone" with the lit screen "মামা কলিং" (tap on "বাড়িতে"), টুম্পা mood worry · the muffler figure on the bench at right, behind them, side view, still · sfx at 0.0 s: `message_tone` (one ring, cut short as the call connects) · voice at 0.4 s
   - মামা (ফোনে, স্পিকারে): "আমি তো তোদের বাড়িতে, চা খাচ্ছি!"
2. (3.6–6.8 s) টুম্পা slowly turns her head to the bench (look right, mood shock); push-in toward the bench; the muffler end lifts in the wind, the figure does not move
   - টুম্পা (ফিসফিস): "দাদু… মামার মাফলার গায়ে… বেঞ্চে কে?"
3. (6.8–10.2 s) close on দাদু's face + phone; the bulb flickers once · মামা's voice drops low, the tea-cup clink stops · 7.0 s sfx `clock_creepy` very low (-12 dB) as a heartbeat-like tick
   - মামা (ফোনে, হঠাৎ গম্ভীর): "মাফলারটা তো কাল থেকে পাচ্ছি না…"
4. (10.2–14.6 s) wide again, slow push-in on the bench past their shoulders · ~0.6 s hush (wind + phone line hiss) · on the last word the muffled head turns a little toward them — only a few degrees, the face stays covered, cut BEFORE any face could show → `message_tone` from 0.0 s → loops to frame 1
   - টুম্পা (ফিসফিস, কাঁপা): "তাইলে… আমরা কাকে নিতে এলাম?"
Nothing is ever seen under the muffler. Nobody touches anybody; no train comes; no one is hurt.

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N28.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | মামা (ফোনে) | পুরুষ — Jeet (WL0VSf3NOKCWZFuRJNoV) + phone filter (`highpass=f=350,lowpass=f=3200`), NO echo; a soft cup clink under it | [casual] [cheerful] | আমি তো তোদের বাড়িতে, চা খাচ্ছি! |
| 2 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | দাদু… মামার মাফলার গায়ে… বেঞ্চে কে? |
| 3 | মামা (ফোনে) | Jeet + phone filter | [serious] [nervous] slow | মাফলারটা তো কাল থেকে পাচ্ছি না… |
| 4 | টুম্পা | Bhumi G | [whispers] [terrified] very slow | তাইলে… আমরা কাকে নিতে এলাম? |
দাদু has no line (keeps the cast to 2 voices + phone; ≤ 3 characters, §8.4). EL ≈ 90 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind + hiss under it).

## YouTube SEO (template H5 "যন্ত্র/আধুনিক" — N27 H2, N26 H4 → not twice in a row; phone + bench figure on screen at 0.0 s)
title: ফোনে মামা বাড়িতে, বেঞ্চে তবু কে বসে?! 😱 | নিশির ডাক পর্ব ২৮ | Bhuter Cartoon
category: 24
desc:
ফাঁকা স্টেশনে মামাকে নিতে এসেছে দাদু আর টুম্পা। ফোনে মামা বলছে সে বাড়িতে চা খাচ্ছে। তাহলে বেঞ্চে মামার মাফলার জড়িয়ে বসে কে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তোমার কখনো মনে হয়েছে, যাকে দেখছ সে আসলে অন্য কোথাও? কমেন্টে লেখো 👇
পরের পর্ব: মামাবাড়ির লেপে ওরা দুজন, অথচ পা বেরিয়ে আছে ছ'টা — পর্ব ২৯ চাইলে কমেন্টে লেখো "২৯", সাবস্ক্রাইব করে রাখো
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 28

## Facebook + Instagram caption (Bangla, same on both)
ফোনে মামা বাড়িতে, বেঞ্চে তবু কে বসে?! 😱
ফাঁকা স্টেশনে মামার ফোন — "আমি তো বাড়িতে!" অথচ পেছনের বেঞ্চে মামারই মাফলার জড়িয়ে কেউ বসে…
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তোমার কখনো মনে হয়েছে, যাকে দেখছ সে আসলে অন্য কোথাও? 👇
পর্ব ২৯ আসছে — চাইলে কমেন্টে লেখো "২৯", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Night Vigil" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
টুম্পার scared face turned to the bench + the lit phone "মামা কলিং" in দাদুর hand, the muffler figure small behind in fog · words ["বেঞ্চে কে?"] red "কে?" · `"layout":"bold"` + `"safe":"shorts"` (face + phone + figure inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice to lure people out — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The phone call, the muffler figure and মামা being in two places are our fiction (never claimed as folklore or real). No real station name. No harm shown.
**Next:** পর্ব ২৯ = মামাবাড়ির দোতলা, লেপে দুজন, পা ছ'টা (strategist's plan).
