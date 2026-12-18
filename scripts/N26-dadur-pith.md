# নিশির ডাক পর্ব ২৬ — "দাদুর হাত ধরে, সামনে তবু দাদুরই পিঠ?!" — FINAL SCRIPT (script doctor, 18 Dec 2026 IST) — Thu 31 Dec EVENING slot (a missed slot shifts all by one, order stays)
Plan: strategist 17 Dec 09:50 (H4, radar idea). Rules: `rules/bhoot-series.md` (§8 retention gate). Format A, target 13–15 s (≤ 20), 22 spoken words, 4 scenes, 2 characters on screen (টুম্পা, দাদু seen only from behind) + Nishi in দাদুর গলা. No line over 8 words.
Spec flags (same as every episode): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). No full white flash at cuts (checker OPEN 16 Dec). bg `night` (village path) **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [760, 820], "glow_color": "#FFB347"}` (হারিকেন ahead) · ambience `amb_night` 0.12 + soft wind · music Lost Frontier (`mystery__lost-frontier.mp3`; N25 Ghost Story, N24 Echoes of Time → no repeat) 0.08. Slow push-in always; fog drifts across; the lantern sways; never still > 2.5 s.
**Place (svg, new — not the house):** a narrow earth path between two dark walls of বাঁশঝাড় (tall bamboo silhouettes, bending in), thick white fog low on the ground, the path runs away from camera to the upper middle. New sfx (producer makes once, like fire_crackle): `bamboo_creak` (slow wooden creak, 1 s) and `steps_earth` (soft footsteps on dry earth); fallback `swoosh` −14 dB.
**The hand (svg, the core image):** টুম্পা's right hand holds an old, thin, wrinkled hand that comes in from the LEFT frame edge, with the end of a grey-brown shawl (দাদুর শাল colour) at the wrist. The cut is always at the wrist/frame edge — **the owner of the hand is NEVER shown**, not in any frame.
Continuity: N25 ended with মামা on the video call: "দরজা… খুলিস… না…". Now: দাদু and টুম্পা walk to the station to fetch মামা (he is stuck there), through the bamboo path. Scare type changes: N24 = a picture that changes, N25 = two places at once via a phone → N26 = a double you are TOUCHING (no phone, no house, outside). Leads to N27: still walking, before dawn, the খেজুরতলা.
Data used: frame 1 = awake characters + visible impossible thing + one short line (bhoot §9.1, N9/N5 best FB watch); dialogue stays a character's open doubt with the scary thing still on screen (§9.3). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = টুম্পা holds a hand from the left edge, AND দাদুর পিঠ with the lantern is ahead; টুম্পা: "দাদু, তোমার হাত এত ঠান্ডা কেন?"** | **26** | 23 |
| 2 | known voice | bamboo creak, দাদুর গলা from the left: "হাত ছাড়িস না" | 23 | 24 |
| 3 | whisper | টুম্পা: "দাদু, তুমি সামনে… না পাশে?" | 22 | 27 (top) |
| 4 | broken light | the lantern ahead goes out, steps go on | 19 | 25 |
| 5 | rule | front দাদু: "এই পথে বাঁয়ে তাকাবি না" | 20 | 26 |
**Keep #1.** Both দাদু are visible at 0.0 s, so the impossible thing is clear with sound off, and the cold-hand line only *hints*; Gemini's #3 says the answer in the first second and kills the cliffhanger. #2 = the middle beat. #5 would be an invented "rule" presented like folklore → out (strategist 18 Dec).

## Scenes
1. (0–3.4 s) HARD start on the full picture: path + fog; টুম্পা x≈380 lower left, pose stand scale ≈0.6, walking, mood worry, her right arm out to the left edge holding THE HAND · দাদু from behind x≈760, smaller (further ahead, scale ≈0.45), shawl, হারিকেন in his right hand (glow here) · sfx at 0.0 s: `steps_earth` (two pairs of feet) + wind · voice at 0.4 s
   - টুম্পা: "দাদু, তোমার হাত এত ঠান্ডা কেন?"
2. (3.4–6.6 s) close on the two hands (push-in): the old hand squeezes tighter, the shawl end lifts in the wind · 3.5 s sfx `bamboo_creak` · the voice comes from the LEFT (pan the audio left)
   - নিশি (দাদুর গলায়, বাঁ দিক থেকে): "শীত বটে… হাতটো ছাড়িস না।"
3. (6.6–10.0 s) wide again: ahead, the lantern STOPS swinging; the front দাদু stands still, back to us · footsteps stop — only wind · টুম্পা looks from the hand to the lantern and back (mood shock)
   - টুম্পা: "দাদু… তুমি তো সামনে হাঁটছ!"
4. (10.0–14.5 s) slow push-in on the front দাদু's back and the lantern · ~0.6 s hush (wind only) · he does NOT turn round; the lantern flame shrinks · on his last word the hand at the left edge pulls টুম্পা's arm a little to the left, then cut → `steps_earth` from 0.0 s → loops to frame 1
   - দাদু (সামনে, না ফিরে): "টুম্পা… কার হাত ধরে আছিস বটে?"
No face of the hand's owner, ever. টুম্পা is not hurt or dragged away — the pull is a few centimetres only.

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N26.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [nervous] | দাদু, তোমার হাত এত ঠান্ডা কেন? |
| 2 | নিশি (দাদুর গলায়) | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9) + Nishi echo filter (bhoot §4), panned left | [whispers] slow, dragging | শীত বটে… হাতটো ছাড়িস না। |
| 3 | টুম্পা | Bhumi G | [scared] fast whisper | দাদু… তুমি তো সামনে হাঁটছ! |
| 4 | দাদু (সামনে) | Dadu, clean, NO echo, a little distant (low volume −3 dB, light reverb) | [serious] [whispers] very slow | টুম্পা… কার হাত ধরে আছিস বটে? |
Bankura টান for দাদু lines (বটে, হাতটো). EL ≈ 90 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind under it).

## YouTube SEO (template H4 "প্রমাণ" — N25 H5, N24 H2 → not twice in a row; the hand + the back are on screen at 0.0 s)
title: দাদুর হাত ধরে, সামনে তবু দাদুরই পিঠ?! 😱 | নিশির ডাক পর্ব ২৬ | Bhuter Cartoon
category: 24
desc:
কুয়াশার বাঁশঝাড়ের পথে টুম্পা দাদুর হাত ধরে হাঁটছে। অথচ হারিকেন হাতে দাদু তো সামনে! তাহলে হাতটা কার?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে হাতটা ছেড়ে দিতে, না পাশে তাকাতে? কমেন্টে লেখো 👇
পরের পর্ব: ভোরের খেজুরতলায় গাছ চারটে, অথচ রসের হাঁড়ি ঝুলছে পাঁচটা — পর্ব ২৭ চাইলে কমেন্টে লেখো "২৭", সাবস্ক্রাইব করে রাখো
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 26

## Facebook + Instagram caption (Bangla, same on both)
দাদুর হাত ধরে, সামনে তবু দাদুরই পিঠ?! 😱
কুয়াশার পথে টুম্পার হাতে একটা ঠান্ডা হাত। সামনে হারিকেন হাতে দাদু থমকে দাঁড়াল…
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে হাতটা ছেড়ে দিতে, না পাশে তাকাতে? 👇
পর্ব ২৭ আসছে — চাইলে কমেন্টে লেখো "২৭", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
টুম্পার scared face + the old hand in hers from the left edge, দাদুর পিঠ + lantern small behind in fog · words ["হাতটা কার?"] red "কার?" · `"layout":"bold"` + `"safe":"shorts"` (face + hands inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice to lure people out — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The cold hand and the double দাদু are our fiction (never claimed as folklore or real). No harm shown.
Note: title shape is close to N18 ("দাদু হাত ধরে, রাস্তায় টুম্পার ছাপ নেই?!") — 8 episodes apart, different scare (hand vs footprints); strategist may swap the hook once if data says so.
**Next:** পর্ব ২৭ = খেজুরতলায় পাঁচ নম্বর হাঁড়ি (strategist's plan).
