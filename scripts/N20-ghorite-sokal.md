# নিশির ডাক পর্ব ২০ — "ঘড়িতে সকাল ৭টা, বাইরে তবু রাত?!" — FINAL SCRIPT (script doctor, 16 Dec 2026 17:3x IST) — Mon 21 Dec EVENING slot (strategist dates of 16 Dec; a missed slot shifts all by one, order stays)
Rules: `rules/bhoot-series.md` (§8 retention gate; §5 "পর্ব ৮+"). Format A, target 13.5–14.5 s (≤ 20), 19 spoken words, 4 scenes, 2 characters (টুম্পা, দাদু) + নিশি (never shown — only দাদুর গলা from far away in the dark). No line over 8 words.
Spec flags (same as N1–N19): NO `badge`, NO `headline`, `"tags": false`, no bubbles, no cards, no black end/teaser card. Captions on (big, bottom). bg `village` at night + fog, **`dim` 0.35** · `"grade": {"dark": 0.5, "glow": [540, 620], "glow_color": "#9DB4FF"}` (cold light falls on the clock face) · ambience `amb_night` 0.12 · music Ghost Story (`horror__ghost-story.mp3`; N19 Echoes of Time, N18 Night Vigil → no repeat) 0.08. Slow push-in always; fog drifts; never still > 2.5 s.
**Place (svg, `"behind": true`):** an empty village bus shelter — tin roof, two posts, a long bench, black sky and fog all round. No place name, no signboard text.
**Clock = the one clear object, frame 1:** a big round wall clock hanging under the tin roof, centre x≈540, y≈560, radius ≈190 px, pale face, black rim, 12 thick ticks, only the numerals ১২ · ৩ · ৬ · ৯. It must read **7:00** at a glance on a phone: hour hand at 210° (clockwise from 12), minute hand at 0°, both thick and black.
**Second hand (thin, red) runs BACKWARDS from frame 1** — nobody mentions it until scene 3. Make it as separate svg props, one per 0.5 s (`at` / `until` in seconds), each 6° less than the one before; jerky steps, not smooth (a smooth spin looks like a toy).
Continuity: the same night as পর্ব ১৯. They ran from the dead loudspeaker (wire cut) to the bus shelter beyond the fairground and sat down to wait for daylight and the first bus. Place changed from the strategist's "veranda" → bus shelter, because N18 was the veranda and every episode gets a new place. Scare type changes: N18 = wrong reflection, N19 = a dead machine speaking → N20 = time itself is wrong. Leads to N21: a bus does come.
Data fix (16 Dec): frame 1 = AWAKE character + one visible impossible thing + টুম্পা speaks first (those openings held 5.3–7.3 s on FB, off-screen-voice openings 3.1–3.9 s); viewers leave at ~4–6 s → a second proof (দাদুর হাতঘড়ি) at 3.2 s and a new shock (hands going backwards) at 6 s.

## Hook pick (5 first-second openings, /30 = fear + curiosity + clear-with-sound-off)
| # | type | opening | mine | Gemini 3.5 flash-lite |
|---|---|---|---|---|
| 1 | **impossible detail seen** | **frame 1 = big clock at 7:00 under a black sky, টুম্পা pointing up at it: "সাতটা বাজে… সূর্য উঠল না কেন?"** | **26** | 20 |
| 2 | known voice / whisper | far দাদুর গলা first: "ভোর… আজ হবে না…" | 21 | 17 |
| 3 | **impossible detail (other)** | **the clock's hand turns backwards by itself** | 25 | **23** (top) |
| 4 | knock | three knocks on the tin roof | 18 | 23 |
| 5 | rule broken | "ভোরের আগে ঘর ছাড়তে নেই" — and they have left | 18 | 14 |
**Keep #1 + #3 together:** the picture and line are #1 (same promise as the title), and the red hand already runs backwards in frame 1, so Gemini's top scare is visible at 0.0 s and gets named at 6 s. #4 = knock used in N1/N7; #5 = an unsourced "folk rule".

## Scenes
1. (0–3.2 s) wide, HARD start on the full picture: clock mid-frame at 7:00, black sky, red hand stepping back · টুম্পা x≈790 pose stand, arm point up (mood shock), দাদু x≈290 pose sit on the bench (mood worry) · sfx at 0.0 s `clock_creepy` (first hard tick) · voice at 0.4 s
   - টুম্পা: "সাতটা বাজে… সূর্য উঠল না কেন?"
2. (3.2–6 s) cut close: দাদু looks down at his own wristwatch (svg: wrist + small round watch, same 7:00), breath in fog, mood worry → shock
   - দাদু: "আমার ঘড়িতেও সাতটা… ভোর কই?"
3. (6–8.8 s) push-in on the big clock: the red hand jerks back, then **the minute hand also drops back** from 12 to 11 (0° → 330° in 3 jerks) · টুম্পা's shocked face at the lower edge · sfx ~6.1 s `door_knob` low (lowpass 900, −10 dB) as the metal jerk
   - টুম্পা: "দাদু… কাঁটা উল্টো ঘুরছে!"
4. (8.8–14 s) two-shot from the front: দাদু and টুম্পা close together under the roof, **দাদুর mouth visibly shut, his palm on টুম্পার shoulder**, both turn their heads to the dark field (`look` right) · ~0.7 s hush (one slow tick, wind) · then the voice from far off; দাদু's mood goes to shock as he hears himself · on the last word the minute hand is back at 12 (reads 7:00 again) + the same hard tick as 0.0 s → HARD CUT → loops to frame 1
   - নিশি (দাদুর গলা, দূরে): "ভোর… আজ হবে না…"

## Voice table — ElevenLabs eleven_v4 (VOICE CAST in log) · owner mp3 voice/N20.mp3 wins if he adds one
| # | character | voice | emotion | line |
|---|---|---|---|---|
| 1 | টুম্পা | মেয়ে — Bhumi G (R2uhvdwof9yeSKHWh3sX) | [whispers] [scared] | সাতটা বাজে… সূর্য উঠল না কেন? |
| 2 | দাদু | বুড়ো — Dadu (QBmeaeLIrxROjKayhGN9), Bankura টান | [whispers] [serious] slow | আমার ঘড়িতেও সাতটা… ভোর কই? |
| 3 | টুম্পা | Bhumi G | [whispers] [scared] faster | দাদু… কাঁটা উল্টো ঘুরছে! |
| 4 | নিশি (দাদুর গলা, দূরে) | Dadu + echo filter (bhoot §4), −3 dB, far | [whispers] [sad] very slow, drawn out | ভোর… আজ হবে না… |
EL ≈ 100 credits. Gaps ≤ 0.5 s; one planned ≤ 0.8 s hush before line 4 (tick + wind under it). Line 4 must not move দাদু's mouth: use a separate cast id (`nishi`, no body) for it.

## YouTube SEO (template H2 "সংখ্যা/গোনা" — N19 H5, N18 H4 → not twice in a row)
title: ঘড়িতে সকাল ৭টা, বাইরে তবু রাত?! 😱 | নিশির ডাক পর্ব ২০ | Bhuter Cartoon
(hook = 32 characters ✓; clock at 7:00 and the black sky are both on screen at 0.0 s.)
category: 24
desc:
ঘড়িতে সকাল সাতটা, দাদুর হাতঘড়িতেও তাই। অথচ আকাশ কুচকুচে কালো, আর ঘড়ির কাঁটা ঘুরছে উল্টো দিকে। দূর অন্ধকার থেকে দাদুরই গলায় কে যেন বলল, "ভোর… আজ হবে না…"। দাদু তো পাশেই চুপ করে বসে। তাহলে ওটা কে?
(নিশির ডাক — বাংলার লোককথা অনুযায়ী; গল্পটা কাল্পনিক।)
তুমি হলে এখন কী করতে? কমেন্টে লেখো 👇
পরের পর্ব: কুয়াশার ভেতর একটা বাস আসছে… চালক কই? — পর্ব ২১ চাইলে কমেন্টে লেখো "২১", সাবস্ক্রাইব করে রাখো
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
#Shorts #BhuterCartoon #BanglaHorrorCartoon #BhuterGolpo #নিশিরডাক
tags: নিশির ডাক, nishir daak, nishi daak, bhuter cartoon, bangla bhuter cartoon, bhuter golpo, bangla bhuter golpo, bangla horror cartoon, bangla horror story, bengali ghost story, ভূতের গল্প, ভূতের কার্টুন, horror cartoon, bhoot wala cartoon, nishir daak part 20
(producer: check the 3 Bengali-script tags are live after upload — checker OPEN 10 Dec.)

## Facebook + Instagram caption (Bangla, same on both)
ঘড়িতে সকাল ৭টা, বাইরে তবু রাত?! 😱
বছরের সবচেয়ে লম্বা রাত… ঘড়ির কাঁটা ঘুরছে উল্টো, আর অন্ধকার থেকে কে যেন বলছে "ভোর… আজ হবে না…"
(বাংলার লোককথা অনুযায়ী, গল্পটা কাল্পনিক)
তুমি হলে এখন কী করতে? 👇
পর্ব ২১ আসছে — চাইলে কমেন্টে লেখো "২১", ফলো করে রাখো 🔔
#নিশিরডাক #ভূতেরগল্প #BhuterCartoon #BanglaHorror #BengaliReels
Music: "Ghost Story" by Kevin MacLeod (incompetech.com) — Licensed under Creative Commons: By Attribution 4.0 — http://creativecommons.org/licenses/by/4.0/
**If it is NOT posted on 21 Dec:** replace "বছরের সবচেয়ে লম্বা রাত…" with "শীতের লম্বা রাত…" (the date claim is true only for that night).

## Cover/thumbnail
the big clock at 7:00 against a black sky, টুম্পার shocked face under it · words ["ভোর কই?"] red "কই" · `"layout":"bold"` + `"safe":"shorts"` (clock + face inside x 438–842).

## Source
Folk belief only: Nishi calls at night in a familiar voice — Wikipedia "Ghosts in Bengali culture" (https://en.wikipedia.org/wiki/Ghosts_in_Bengali_culture), Culture Trip "Ghostly Bengali Legends" (https://theculturetrip.com/asia/india/articles/ghostly-bengali-legends-the-most-famous-bhoots-in-local-folklore). The stopped dawn, the clock and the voice's line are our fiction (never claimed as folklore or real).
Longest night = 21 Dec 2026: Business Today 30 Nov 2026 (https://www.businesstoday.in/latest/trends/photo/shortest-day-of-2026-sun-sets-at-420-pm-in-dibrugarh-and-605-pm-in-mumbai-on-dec-21-570315-2026-11-30). Sunrise in Bankura that day ≈ 6:19 (our own calculation for 23.23° N, 87.07° E), so at 7:00 it should already be daylight — the hook is fair. No harm shown; danger only hinted.
