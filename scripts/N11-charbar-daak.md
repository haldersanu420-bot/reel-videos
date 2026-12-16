# নিশির ডাক পর্ব ১১ — "দু'বারে থামে… এবার ডাকল চারবার?!" — FINAL SCRIPT (script doctor, 11 Dec 2026 11:2x IST) — Mon 14 Dec MORNING slot (PROVISIONAL: strategist N11 line; if the owner picks a new ghost for Season 2, this waits)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 13.5–14 s (≤ 20), 15 spoken words, 4 scenes, 2 characters on screen (দাদু, বাবা নিতাই) + নিশি (only voices from the fog). No line over 8 words.
Spec flags (same as N1–N10): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). **bg = night veranda:** bg `"#10142E"` (plain dark) + svg props: veranda floor strip (y≥1350, #3B2A20), two veranda pillars (x≈120 and x≈960), a low rail, and 3 slow-drifting fog bands (white, opacity 0.18–0.3, moving left→right ~20 px/s) over the yard beyond the rail · **`dim` 0.35**, `"grade": {"dark": 0.55, "glow": [820, 420], "glow_color": "#9DB4FF"}` (moon behind fog, top-right) · ambience `amb_night` 0.12 · music Ghost Story (`horror__ghost-story.mp3`; N8 Lost Frontier, N9 Night Vigil, N10 Echoes of Time → no repeat) 0.08. Slow push-in always + fog drift; never still > 2.5 s.
Continuity: the night after পর্ব ১০ (টুম্পার recording caught a third call in her OWN voice). দাদু no longer trusts the "third call = a person" rule, so he and বাবা sit up on the foggy veranda wrapped in one চাদর and count the calls themselves. Scare type changes: N9 = shadow/counting (lamp room), N10 = device/recording (quilt + phone) → N11 = calls counted live, outdoors in fog (new setting). Rule-play: the rule is stated in line 1 and broken twice — a third call that cannot be a person (টুম্পা is asleep), then a FOURTH. দাদু's torn diary page (from পর্ব ৬) returns as the cliffhanger.
Data fix: strategist 11 Dec — N2's shape won (rule/impossible thing ON SCREEN in line 1, দাদু voice, ≤4 spoken lines, 14–15 s; N1's off-screen whisper open lost at ~3 s; N2 drop at ~6.5 s → a new sound/cut every 2–3 s); watcher 11 Dec — "নিয়ম" in titles is now crowded (NomanAnimation, Alvi's, Tale & Tail) → our title shows the broken count, not the word "নিয়ম". Gate: tools/qc.py then tools/retention_check.py must PASS.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **rule spoken + count seen, then broken** | **frame 1 = দাদু's hand up, 2 fingers, in fog; দাদু: "দু'বার ডেকেছে… আর ডাকবে না।" → 2.5 s later a 3rd call in টুম্পার গলা** | **26** | **27** |
| 2 | knock | four knocks on a veranda pillar in fog | 17 | 21 |
| 3 | known voice | fog only, টুম্পার গলায় "বাবা…" (off-screen first) | 21 | 25 |
| 4 | impossible count seen | দাদু's hand already 4 trembling fingers: "চারবার?! নিশি তো দু'বারে থামে!" | 24 | 25 |
| 5 | rule broken by a person | বাবা answers "কে?" into the fog, দাদু clamps his mouth shut | 20 | 22 |
**Keep #1** (both scored it top): the fingers make the count readable with sound off, the rule comes first like N2 and breaks inside 3 s; #4 spends the "four" in second 1, #3 = the off-screen open that lost in N1.

## Scenes
1. (0–3.5 s) veranda at night, fog drifting beyond the rail · দাদু x≈380 pose sit, chaadar (svg grey shawl over head + shoulders), mood worry, look right at the fog, arm up — hand prop with **2 fingers raised** (svg, big, cx≈420 cy≈900) · বাবা x≈700 pose sit under the same shawl edge, mood worry, look right · sfx at 0.0 s: `whoosh_real` (lowpass 900, −10 dB, a cold gust through the fog) — voice at 0.3 s
   - দাদু: "দু'বার ডেকেছে… আর ডাকবে না।"
2. (3.5–7 s) fog swirls toward the rail (fog band speeds up) · from the fog, the third call · cut closer on বাবা: mood shock, he half-rises, look back over his shoulder at the house door (closed, behind them, svg door left)
   - নিশি (fog, **টুম্পার গলা**): "বাবা…"
   - বাবা: "টুম্পা?! উ তো ঘরে ঘুমাইছে!"
3. (7–10.5 s) push-in on দাদু's hand: a **third finger** rises slowly, shaking · a long hush (≤ 0.8 s, wind under it) · then the FOURTH call, closer now (louder, less echo) · দাদু's **fourth finger** jerks up by itself (svg, quick) · sfx at ~9.2 s: `knock_wood` once on the pillar (−8 dB)
   - নিশি (fog, **বাবলুর গলা**): "বাবা…"
4. (10.5–14 s) দাদু pulls a torn yellowed page out of his shawl (svg page prop, torn edge, scrawl lines — the missing last page of the 1982 diary from পর্ব ৬), the moon glow on it, his hand shaking · mood shock, look down at the page · he reads, and the line is CUT mid-sentence → `whoosh_real` gust (same as 0.0 s) → HARD CUT → loops to frame 1 (two fingers, fog)
   - দাদু: "চতুর্থ ডাক মানে…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N11.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [whispers] [serious] slow, sure of himself | দু'বার ডেকেছে… আর ডাকবে না। |
| 2 | নিশি | Bhumi G (টুম্পার গলা, R2uhvdwof9yeSKHWh3sX) + Nishi filter | [whispers] slow, drawn out | বাবা… |
| 3 | বাবা | পুরুষ — Baba Nitai - Bankura (QOYr3nypdizA1FfLykaD) | [scared] [whispers] fast | টুম্পা?! উ তো ঘরে ঘুমাইছে! |
| 4 | নিশি | Bunty (বাবলুর গলা, V5edweUl22SRhFZeRyuH) + Nishi filter, **less echo** (closer) | [whispers] slow, drawn out | বাবা… |
| 5 | দাদু | Dadu | [whispers] [scared] breaking off | চতুর্থ ডাক মানে… |
Nishi filter = bhoot-series §4: `aecho=0.8:0.7:60|120:0.35|0.2,lowpass=f=3200,asetrate=44100*0.96,aresample=44100,atempo=1.04` (line 4: `aecho=0.8:0.6:40:0.2` only, the voice is nearer). Line 5: trim the take right after "মানে" (no breath, the cut is the cliffhanger). EL ≈ 90 credits (EL ~2,900 left → fine). Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (wind under it).

## YouTube SEO (template H3 "নিয়ম" — N10 H5, N9 H2 → not twice in a row)
title: দু'বারে থামে… এবার ডাকল চারবার?! 😱 | নিশির ডাক পর্ব ১১ | Bhuter Cartoon
(hook = 30 chars ✓; both "two" and the 4th call are in the video — fingers + calls)
category: 24
desc:
কুয়াশার রাতে বারান্দায় বসে দাদু ডাক গুনছিলেন — নিশি তো দু'বারের বেশি ডাকে না। তবু এল তৃতীয় ডাক, টুম্পার গলায়… তারপর চতুর্থ! চতুর্থ ডাক মানে কী?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে চতুর্থ ডাকের পর কুয়াশার দিকে তাকাতে? কমেন্টে লেখো 👇
পরের পর্ব: সবাই লেপে, তবু উঠোনে আগুন পোহায় কে? — পর্ব ১২ চাইলে কমেন্টে লেখো "১২", সাবস্ক্রাইব করে রাখো
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 11
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
দু'বারে থামে… এবার ডাকল চারবার?! 😱
দাদু আঙুলে গুনছিলেন — তৃতীয় ডাক টুম্পার গলায়, অথচ টুম্পা ঘুমিয়ে। তারপর চতুর্থ… বাবলুর গলায়।
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে চতুর্থ ডাকের পর কুয়াশার দিকে তাকাতে? 👇
পর্ব ১২ আসছে — চাইলে কমেন্টে লেখো "১২", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/

## Cover/thumbnail
dark blue fog, দাদু's shocked face under the shawl, his raised hand with 4 fingers big in the middle · words ["৪ বার?!"] red "৪" · `"layout":"bold"` + `"safe":"shorts"` (hand + face inside x 438–842).

## Source
Folk belief only: Nishi calls in a familiar voice and is said not to call more than twice — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore), checked 10 Dec. The third/fourth calls, the fog vigil and the diary page are our fiction; never claimed real. No harm shown; everyone on screen is an adult.
