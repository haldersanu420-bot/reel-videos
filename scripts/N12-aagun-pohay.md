# নিশির ডাক পর্ব ১২ — "সবাই লেপে, তবু উঠোনে আগুন পোহায় কে?!" — FINAL SCRIPT (script doctor, 11 Dec 2026 11:2x IST) — Mon 14 Dec EVENING slot (PROVISIONAL: strategist N12 line; if the owner picks a new ghost for Season 2, this waits)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 14–14.5 s (≤ 20), 21 spoken words, 4 scenes, 3 characters (টুম্পা, দাদু, বাবলু) + নিশি (only two hands at the fire — never a body). No line over 8 words.
Spec flags (same as N1–N11): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). **Scene 1 + 3 (courtyard):** bg `"#0F1228"` + svg props: dark courtyard floor (y≥1300, #2E2219), plain mud yard, a small straw fire (svg flames, x≈540 y≈1250, flicker), thin fog above it, **two pale hands only** reaching over the flames from the dark (svg, no arms beyond the wrist, fingers slowly opening/closing); in scene 1 the left edge shows the window frame (svg bars) with টুম্পা behind it · **Scene 2 + 4 (room):** bg `night` · **`dim` 0.35** everywhere · `"grade": {"dark": 0.55, "glow": [540, 1250], "glow_color": "#FFB347"}` (the fire; in the room the glow sits on the window, `[860, 560]`, same colour) · ambience `amb_night` 0.12 · music Darkest Child (`suspense__darkest-child.mp3`; N9 Night Vigil, N10 Echoes of Time, N11 Ghost Story → no repeat) 0.08. Slow push-in always + fire flicker; never still > 2.5 s.
Continuity: right after পর্ব ১১ (দাদু began reading the torn diary page: "চতুর্থ ডাক মানে…"). Same night, a শৈত্যপ্রবাহ cold (IMD 5 Dec: South Bengal temps falling, morning fog — trend radar 11 Dec), the whole family has gone inside under লেপ after the fourth call. Scare type changes: N10 = device/recording, N11 = counted calls in fog (heard) → N12 = something SEEN doing an ordinary thing (warming its hands), and a proof object (দাদুর আংটি) that moves from his hand to the ghost's. Setting: courtyard fire through the window + room under quilts (N11 = foggy veranda). Leads straight into N13 (ভোরে ছাইয়ে আংটি, provisional).
Data fix: strategist 11 Dec — impossible thing ON SCREEN in line 1, ≤4 spoken lines, 14–15 s, a new sound/cut every 2–3 s (N2 drop at ~6.5 s); watcher 11 Dec — one clear object mid-frame, end sound = first sound (loop); the ring is set up on দাদু's finger in scene 2 so the cliff reads with sound off. Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = straw fire in the courtyard, only two hands over it, no body; টুম্পা at the window: "সবাই তো লেপে… আগুন পোহায় কে?"** | **27** | **26** |
| 2 | known voice | দাদুর গলায় from the yard "আয়, আগুন পোহাবি?" while দাদু is in bed | 20 | 25 |
| 3 | continuity read | দাদু reads the torn page "চতুর্থ ডাকের পর…" | 20 | 20 |
| 4 | proof object | close-up: the fire-hand wears দাদুর আংটি | 24 | 26 |
| 5 | sound | fire crackle + a knock on the window | 16 | 24 |
**Keep #1** (tied top with #4 in Gemini): it is the strongest image that is readable with sound off and keeps the ring for the cliffhanger; #4 would spend the cliff in second 1, #2 repeats the voice-outside open of N1/N7.

## Scenes
1. (0–3.5 s) courtyard at night · the straw fire mid-frame (brightest thing), **two pale hands** over the flames, slowly turning palms to the heat · window bars on the left third, টুম্পা x≈190 behind them (pose stand, mood shock, look right at the fire, quilt round her shoulders) · sfx at 0.0 s: fire crackle (ffmpeg, 3.5 s: `anoisesrc=color=brown:amplitude=0.2,highpass=f=700,tremolo=f=11:d=0.9,volume=-12dB`) + `whoosh_real` low (lowpass 900, −12 dB) — voice at 0.3 s
   - টুম্পা: "সবাই তো লেপে… আগুন পোহায় কে?"
2. (3.5–7 s) cut inside, bg `night`, orange fire-glow on the window · দাদু x≈640 pose sit up in bed under the লেপ (svg quilt), mood worry, holding the torn yellow page (same prop as N11) near his face — **a big silver ring with a red stone on his right hand, clearly visible on the page** (svg ring prop, small glint animation) · sfx ~4 s: page rustle (`swoosh` −14 dB)
   - দাদু: "চতুর্থ ডাকের পর… ও উঠোনে আসে।"
3. (7–10.5 s) back to the courtyard, now from the window over বাবলু's shoulder (বাবলু x≈300 pose stand, back half-turned, mood shock, arm point at the fire) · slow push-in on the hands: one hand turns — **the same silver ring with the red stone** glints in the firelight (glint synced to the word "আংটি") · flame jumps (`whoosh_real`, −10 dB at ~8.5 s)
   - বাবলু: "দাদু… ওই হাতে তোমার আংটি!"
4. (10.5–14.5 s) inside: push-in on দাদু looking down at his own hand on the লেপ — **the finger is bare**, only a pale ring-mark (svg) · mood shock, the page slips from his fingers · a ≤ 0.8 s hush (fire crackle under it, faint) · line · then fire crackle swells (same as 0.0 s) → HARD CUT → loops to frame 1 (the hands at the fire)
   - দাদু: "আংটিটা তো… আমার হাতেই ছিল…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N12.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | সবাই তো লেপে… আগুন পোহায় কে? |
| 2 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [whispers] [serious] reading slowly | চতুর্থ ডাকের পর… ও উঠোনে আসে। |
| 3 | বাবলু | ছেলে — Bunty (V5edweUl22SRhFZeRyuH) | [scared] [whispers] fast | দাদু… ওই হাতে তোমার আংটি! |
| 4 | দাদু | Dadu | [whispers] [scared] shaky, trailing off | আংটিটা তো… আমার হাতেই ছিল… |
No Nishi voice this episode (the hands are the scare — a change from N7–N11). EL ≈ 100 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (crackle under it).

## YouTube SEO (template H2 "সংখ্যা/গোনা" — "সবাই লেপে" = everyone counted inside; N11 H3, N10 H5 → not twice in a row)
title: সবাই লেপে, তবু উঠোনে আগুন পোহায় কে?! 😱 | নিশির ডাক পর্ব ১২ | Bhuter Cartoon
(hook = 35 chars ✓; the family under quilts and the hands at the fire are both on screen)
category: 24
desc:
শীতের রাতে চতুর্থ ডাকের পর সবাই লেপের তলায় — অথচ উঠোনে খড়ের আগুনে দুটো হাত সেঁকছে কেউ। আর সেই হাতে দাদুর আংটি! দাদু তো ঘরে… তাহলে ওটা কে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
শীতের রাতে উঠোনে আগুন জ্বলতে দেখলে তুমি জানলা খুলতে? কমেন্টে লেখো 👇
পরের পর্ব: দাদু ঘরে, তবু ছাইয়ে দাদুর আংটি? — পর্ব ১৩ চাইলে কমেন্টে লেখো "১৩", সাবস্ক্রাইব করে রাখো
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 12
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
সবাই লেপে, তবু উঠোনে আগুন পোহায় কে?! 😱
খড়ের আগুনে শুধু দুটো হাত — আর একটা হাতে দাদুর আংটি। অথচ দাদু লেপের তলায়।
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে জানলা খুলে দেখতে? 👇
পর্ব ১৩ আসছে — চাইলে কমেন্টে লেখো "১৩", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Darkest Child" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
black courtyard, small orange straw fire in the middle, two pale hands over it, the red-stone ring glinting; বাবলু's shocked face lit orange at the window edge · words ["কার হাত?"] red "হাত" · `"layout":"bold"` + `"safe":"shorts"` (fire + hands + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and is said not to call more than twice — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), checked 10 Dec. "After the fourth call it comes to the yard", the hands at the fire and the ring are our fiction (not folklore, never claimed real). Cold-wave setting = trend radar 11 Dec (IMD 5 Dec via newkerala.com). No harm shown; everyone on screen is an adult.
