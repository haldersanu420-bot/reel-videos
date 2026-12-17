# নিশির ডাক পর্ব ১৫ — "গোপন নামটা কেউ জানে না… তবু ডাকল কে?!" — FINAL SCRIPT (script doctor, 12 Dec 2026 11:2x IST) — Wed 16 Dec MORNING slot (NOT yet in the strategist plan — script doctor's own plan from the N14 cliff, same bhoot rules; strategist may swap it; if the owner picks a new ghost for Season 2, this waits)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 14–15 s (≤ 20), 21 spoken words, 4 scenes, 3 characters (টুম্পা, দাদু, মা — মা has no line, she is the proof) + নিশি (never shown — a voice outside in মা's voice, then a whisper from under the খাট). No line over 8 words.
Spec flags (same as N1–N14): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `room` at night, one হারিকেন on the floor (glow), the three sit close on the মেঝে with a লেপ round them, the closed wooden door left, the খাট right (dark gap under it — svg black band y≈1180–1260, x≈620–1000) · **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [520, 1150], "glow_color": "#FFB347"}` (হারিকেন; flame flicker) · ambience `amb_night` 0.12 · music Lost Frontier (`mystery__lost-frontier.mp3`; N14 Echoes of Time, N13 Night Vigil → no repeat) 0.08. Slow push-in always + flame flicker; never still > 2.5 s.
Continuity: the next night after পর্ব ১৪ (the glass said "বাবলু", then "টু…"). দাদু's plan (told in the caption, not on screen): for tonight টুম্পা gets a secret name, "ঝুমু", chosen in this room in the afternoon — only দাদু, মা, বাবলু and টুম্পা know it; nobody says "টুম্পা" after dark. Scare type changes: N13 = proof by daylight, N14 = impossible cough + writing on glass → N15 = a SECRET broken (only someone listening inside could know the name) + a sound from INSIDE the room (under the খাট). Setting: lantern on the floor, the family huddled away from the window (new layout). The story-world rule "secret name" is our fiction (দাদুর বুদ্ধি), never called folklore. Leads to N16: what is under the খাট? (strategist to plan; nothing is ever shown — only sounds/shadow).
Data fix: strategist 12 Dec — impossible thing in line 1 (the secret name, in মা's voice, while মা sits inside — both in frame 1), line 2 by 2.5 s, ≤4 lines, 14–15 s; strategist 11 Dec — warning/rule titles lead (one "নিষেধ/সাড়া দিও না" style title in N10–N14 → this H3 rule-shape title carries it); watcher 12 Dec — no comment-bait ("নিজের নাম লেখো") → our comment question is about the viewer's own experience; end sound = first sound ("ঝুমু…" → loop). Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **known voice + secret broken** | **frame 1 = মা, টুম্পা, দাদু huddled by the হারিকেন, door shut; 0.0 s from outside the door in মা's voice "ঝুমু… দরজা খোল…" — মা inside clamps her own mouth; টুম্পা: "আমার নতুন নামটা তো কেউ জানে না!"** | **27** | 28 |
| 2 | rule broken | দাদু: "রাতে আসল নাম বলা নিষেধ…", then someone says "টুম্পা" | 20 | 27 |
| 3 | impossible detail seen | "ঝুমু" already written on the fogged window | 19 | 26 |
| 4 | knock | three knocks, then "ঝুমু" | 18 | 24 |
| 5 | whisper | a whisper from under the bed: "ঝুমু…" | 25 | 29 |
**Keep #1 to open, #5 as the cliffhanger** (Gemini's top = #5): opening on a whisper with nothing visible is the off-screen open that lost viewers at ~3 s in N1; as the LAST beat it is the strongest new turn (the listener is inside the room) and it loops straight back to the first word "ঝুমু…". #3 repeats N14's glass writing; #2 needs the rule explained first (slow).

## Scenes
1. (0–3.5 s) wide, lantern room · মা x≈420 pose sit (mood scared), টুম্পা x≈560 pose sit wrapped in the লেপ (mood scared), দাদু x≈720 pose sit (mood serious) · the shut door on the left, its edge lit by the lantern · sfx at 0.0 s: `knock_wood` once (soft) + immediately the voice through the door · মা presses a hand over her own mouth (svg hand) — clear with sound off: the caller is NOT her
   - নিশি (মায়ের গলা, দরজার ওপার থেকে): "ঝুমু… দরজা খোল…"
2. (3.5–7 s) push-in on টুম্পা, eyes on the door, whisper caption · flame flickers
   - টুম্পা: "আমার নতুন নামটা তো কেউ জানে না!"
3. (7–10.5 s) close on দাদু, lantern from below · he looks round the room slowly (head turn left→right, svg rotate) · sfx ~7.4 s: `clock_creepy` tick low (−16 dB); ~9 s wind under the door (`whoosh_real`, lowpass 800, −12 dB), lantern dips
   - দাদু: "শুধু এই ঘরের চারজন জানে…"
4. (10.5–14.8 s) দাদু whispers the cliff line, eyes sliding to the খাট · ~0.8 s hush (flame hiss only) · push-in on the black gap under the খাট (nothing visible, only darker) · from under the খাট, very close, a whisper in মা's voice: "ঝুমু…" → HARD CUT → loops to frame 1 (the same "ঝুমু…" through the door)
   - দাদু: "তাহলে ঘরের ভেতর… কে শুনছিল?"
   - নিশি (মায়ের গলা, খাটের তলা থেকে, খুব কাছে): "ঝুমু…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N15.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | নিশি (মায়ের গলা, দরজার বাইরে) | Kahani G (ZthnDvLLxYzM9qeFVSJe) + echo filter (bhoot §4) | [whispers] slow, drawn out | ঝুমু… দরজা খোল… |
| 2 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | আমার নতুন নামটা তো কেউ জানে না! |
| 3 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [whispers] [serious] slow | শুধু এই ঘরের চারজন জানে… |
| 4 | দাদু | Dadu | [whispers] [scared] | তাহলে ঘরের ভেতর… কে শুনছিল? |
| 5 | নিশি (মায়ের গলা, খাটের তলা) | Kahani G + echo filter, NO reverb tail (dry, close-mic feel), −3 dB | [whispers] very slow | ঝুমু… |
EL ≈ 105 credits (EL ~2,546 left — checker OPEN 10 Dec). Line 5 can be cut from line 1's take ("ঝুমু…") with a drier filter — no extra credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 5.

## YouTube SEO (template H3 "নিয়ম" — N14 H1, N13 H4 → not twice in a row)
title: গোপন নামটা কেউ জানে না… তবু ডাকল কে?! 😱 | নিশির ডাক পর্ব ১৫ | Bhuter Cartoon
(hook = 37 chars ✓; the secret name being called is line 1.)
category: 24
desc:
নিশির হাত থেকে বাঁচাতে দাদু টুম্পার একটা গোপন নাম রাখলেন — শুধু ঘরের চারজন জানে। তবু রাতে দরজার বাইরে মায়ের গলায় সেই নামেই ডাক এল… অথচ মা ঘরের ভেতরেই। তাহলে ঘরের ভেতর কে শুনছিল?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তোমার বাড়িতে রাতে নাম ধরে ডাকা নিয়ে কোনো নিষেধ আছে? কমেন্টে লেখো 👇
পরের পর্ব: খাটের তলায় কে? — পর্ব ১৬ চাইলে কমেন্টে লেখো "১৬", সাবস্ক্রাইব করে রাখো
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 15
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
গোপন নামটা কেউ জানে না… তবু ডাকল কে?! 😱
দাদু টুম্পার রাতের নাম রাখলেন "ঝুমু" — জানে শুধু ঘরের চারজন। তবু দরজার বাইরে মায়ের গলায় সেই নামেই ডাক… মা তো ঘরেই!
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তোমার বাড়িতে রাতে নাম ধরে ডাকা নিয়ে কোনো নিষেধ আছে? 👇
পর্ব ১৬ আসছে — চাইলে কমেন্টে লেখো "১৬", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Lost Frontier" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
lantern-lit room, মা with a hand clamped over her own mouth, টুম্পা's frightened face beside her, the dark gap under the খাট at the bottom edge · words ["কে শুনছিল?"] red "শুনছিল" · `"layout":"bold"` + `"safe":"shorts"` (faces + gap inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), ScoopWhoop (https://www.scoopwhoop.com/amp/culture/nishi-daak-evil-spirit-that-lures-you-by-imitating-familiar-voice/), rechecked 12 Dec. The secret-name trick, "ঝুমু" and the whisper under the খাট are our fiction (never claimed folklore or real). No harm shown: nobody opens the door, nothing is seen under the খাট, টুম্পা stays wrapped beside মা and দাদু; danger only hinted.
