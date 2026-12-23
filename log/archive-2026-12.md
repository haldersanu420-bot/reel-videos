# Reel team log — ARCHIVE, December 2026

Old, finished entries moved out of the memory log `/areas/reel-log.md` so it never fills up (memory files are capped at ~48 KB).
Nothing here is a live instruction — the rules live in `CLAUDE.md`, live work lives in the memory log.
Newest moves go at the BOTTOM of this file. The boss report adds entries every night (3+ days old).

---

## Moved 5 Dec 2026 ~18:10 IST (boss, owner asked)

### Problems history (2–5 Dec, all fixed or handled)
- 2 Dec: Windsor timeouts / Gemini 503 → FIXES (now CLAUDE.md §12); ElevenLabs host allowed; watermark.py pushed (186507a); push denied → add_repo(access "push") once, retry (CLAUDE.md §9).
- 2 Dec 22:54 Facebook Manager: Messenger read FAILED — Windsor facebook_organic lacks pages_messaging permission (Meta not approved for Windsor / connecting user has no messaging role). Not fixable by agents; owner checks inbox. That run had no GitHub API access (raw links worked).
- 2 Dec 23:19 SEO: Windsor youtube get_data (6 fields, 1 account, last_30d) timed out 2× (180 s each) → vidIQ. 3rd SEO run in a row with Windsor timeouts.
- 3 Dec 08:37 comment mgr: Windsor YouTube daily API quota exhausted (resets ~13:30 IST) → vidIQ for reads.
- 3 Dec 12:19 SEO: quota still used up → vidIQ (5 cr, 105 left). No edit.
- 3 Dec 12:56 midday producer: upload_video "rate-limited" ×2 (12:56, 13:03) = daily YT quota; 3rd try 13:32 worked.
- 3 Dec 13:41 + 19:41 thumbnail maker: push DENIED (repo not in session set; no add_repo in scheduled runs); vidIQ upload-link workaround → proxy 403. P2 thumbnail sent to owner.
- 3 Dec 20:42 + 4 Dec 13:41 thumbnail maker: push DENIED → FIX 4 Dec 20:50: repo re-added with push in owner's chat + Thumbnail Maker task recreated (13:07/14:07/19:07/21:07). 21:08 run: dry-run OK.
- 4 Dec 08:37 comment mgr + 12:17 SEO: Windsor YT quota used up again → vidIQ. SEO 12:17 slot always hits this.
- 5 Dec 12:49 + 13:01 midday producer: upload_video "daily YouTube upload capacity used up" ×2 → 3rd try 13:31 OK.
- 5 Dec 13:00 midday producer: IG Hindi post DENIED (not in task prompt) → owner OK'd, posted 13:50. FIXED ~14:50: all 3 producer prompts include Hindi render + IG post. Release order then changed (owner 17:28/17:35): YT → FB +15 min → IG +15 min; midday reel goes out at midday (publish_at 19:00 rule cancelled).
- 2 Dec 20:24: owner finished vidIQ YouTube verification → vidiq_update_video_thumbnail works.

### Thumbnails history
- 4 Dec · নিশির ডাক (পর্ব ৪) · kuBnPPUNNg4 · 2026-12-04-nishir-daak-yt.jpg (centre "রাত ২টোয় / মায়ের গলায় / ডাক!", red মায়ের, টুম্পা shock, night blue, prop moon_window) · YouTube set by OWNER (checked 21:08) · FB cover = owner.
- 3 Dec night · হরমুজ গলি (পর্ব ৩) · gWssJiDbUPk · 2026-12-03-hormuz-yt.jpg ("এই সরু গলি / আটকালেই / দাম বাড়ে!", red দাম, বাবা shock, teal, rupee_fly) · YouTube set by OWNER 4 Dec.
- 3 Dec · নলেন গুড় (পর্ব ২) · Yh_mUkqtHvM · 2026-12-03-nolen-gur-yt.jpg ("নলেন গুড় / শুধু শীতেই / কেন?", দাদু shock, amber, prop sap_pot) · YouTube set by OWNER 4 Dec.
- 2 Dec P1 MfKrbblhxJs + 1 Dec gold 7r5MviMwPbA: YT thumbnails set by vidIQ 2 Dec 20:27 (centre layout).

### Posted reels — full notes
- 2026-12-05 midday · Bengal heritage · পর্ব ৫ "মাটির ঘোড়া ডাকটিকিটে কেন? Bankura Horse | রায়বাড়ি ৫" · YT BWkngKJenl8 (uploaded 13:31 private + publish_at 19:00; owner 17:25 made it public at once — boss via vidIQ, 5 cr, cat 27) · FB 107216060824227_1797017612432679 (video 1464684788510766) ~12:50 · IG (Hindi) 18133195793481556 ~13:50 (Noto Sans Devanagari via npm @fontsource, edge-tts Madhur/Swara, 42.7 s). 6 scenes, ~52 words, 41.7 s; EL (Israt/village-uncle/Palak), speed 1.0, pause_scale 0.5; EL ~491 cr → ~5,150 left. Thatched Villagers 0.09 + amb_village; sfx sparkle, riser, victory. Props: horse = logo path svg, stamp "১৯৫৭ • ৯০ ন.প.", dustbin, shrine. Q "আছে, না নেই?"; teaser "রাতে ঘুম আসে না কেন?". MP4s removed. SEO edited: no.
- 2026-12-04 evening · lokkotha · পর্ব ৪ "রাত ২টোয় মায়ের গলায় ডাক! Nishir Daak | রায়বাড়ি ৪" · YT kuBnPPUNNg4 (public, cat 24, ~18:50) · FB 107216060824227_1796082939192813 (video 2241602360092506). 7 scenes, ~60 words, 41.5 s; EL (Israt/village-uncle/Palak/Mahtab), premade_speed 1.03, pause_scale 0.6; EL ~387 → ~5,640 left. Ghost Story 0.09 + amb_night; sfx heartbeat×2, riser, door_knob, laugh. Q "শুনেছ, না শোনোনি?"; teaser "দাদুর মাটির ঘোড়া". SEO edited: no.
- 2026-12-03 night · geopolitics · পর্ব ৩ "সমুদ্রের এই গলি আটকালেই দাম বাড়ে! Hormuz | রায়বাড়ি ৩" · YT gWssJiDbUPk (public, cat 27, ~20:15) · FB 107216060824227_1794947399306367 (video 1566980103160350). ~66 words, 41.9 s, EL, speed 1.0, pause_scale 0.72, Investigations. Fact fixes: India buys ~70% crude outside Hormuz; LPG line past tense (US now top LPG source). Q "পেট্রোল না গ্যাস?". SEO edited: no.
- 2026-12-03 midday · food facts · পর্ব ২ "নলেন গুড় শুধু শীতেই কেন? দাদুর রহস্য | Nolen Gur" · YT Yh_mUkqtHvM (public, cat 27, 13:32 after 2 rate-limit fails) · FB 107216060824227_1794559752678465 (video 1459504142966760). ~105 words, EL, speed 1.3 → 49.8 s, Spy Glass. Q "সন্দেশ না পাটালি?". SEO edited: no.
- 2026-12-02 evening · story-lesson × scam · পর্ব ১ "বিয়ের কার্ড খুলতেই ব্যাংক ফাঁকা! WhatsApp Scam" · YT MfKrbblhxJs (public, cat 27, ~18:58) · FB 107216060824227_1793607676107006 (video 2155461625856412). Spec examples/cartoon_project.json, 123 words, EL, premade_speed 1.3, 52.5 s, Darkest Child. 1930 + cybercrime.gov.in in description. Q "খুলতে, না ফোন করতে?". Best hook so far = cold-open panic ("বাবা, ওটা খুলো না!") 26/27.
- 2026-12-01 · finance · "১ লাখের গয়না কিনলেই ১৩ হাজার উধাও? Gold vs FD" · YT 7r5MviMwPbA (public, cat 27, ~20:05, from owner chat). 51.8 s, 115 words, edge-tts +18%, Wallpaper, Pollinations+SVG (pre-cartoon). Facts: GST 3% gold + 5% making; making 5–35%; FD ~6–6.6% taxable. Never on FB (pre-FB, MP4 deleted, no watermark).

### Scoring + numbers history
- 3 Dec 23:47 strategist: 7r5MviMwPbA (~52 h) 170 views/1 like/0 cmt (vidIQ) → finance AVERAGE (prov.). Scam P1 1,247 at ~28 h = leader. FB avg watch 8–10 s (<25%) → hook weak.
- 4 Dec 23:47 strategist: MfKrbblhxJs (~53 h) 1,684 views/10 likes/0 cmt (reused boss vidIQ) → scam ABOVE AVG (prov.).
- vidIQ reads: 7r5MviMwPbA 23 (2 Dec) → 170 (3 Dec 06:48). MfKrbblhxJs 1,247/8 likes (3 Dec 08:28, VPH 85). 4 Dec 20:55 boss (vidiq_get_videos_by_ids, 5 cr): 7r5MviMwPbA 177 · MfKrbblhxJs 1,684/10 · Yh_mUkqtHvM 1,297/7 · gWssJiDbUPk 1,292/10 (~25 h) · kuBnPPUNNg4 1,001/5 in ~2 h (VPH 500, best start). 5 Dec 08:14: Yh_mUkqtHvM 1,247/7 (YT spam filter trim), 75 cr left.
- 5 Dec 17:23 Windsor (first retention data): MfKrbblhxJs 46.2% avg view, 817/1,297 engaged (63%); 7r5MviMwPbA 42.5%, 89/171 (52%). YT holds ~2× FB (19%) → cold-open panic works.
- FB 5 Dec 11:53: P1 176 plays/10.2 s · P2 341/8.2 s · P3 185/5.9 s · P4 248/4.9 s · 0 shares, 0 comments. Page followers 208.

### Posting time history
- Research baseline (boss 3 Dec): India peak ~8 pm; long-form best Sun late morning/midday or 1–3 h before 8 pm; Shorts 12–2 pm or 6–9 pm.
- 3 Dec 23:47 strategist: topic > time so far → keep slots.
- 3 Dec P3 live ~20:15 · 4 Dec P4 ~18:50 · 5 Dec P5 uploaded 13:31 private → public (owner 17:25). Windsor publish_at only works on PRIVATE uploads.
- Owner 5 Dec 17:26: night producer 21:07 for 5 Dec only, back to 20:07 from 6 Dec (reminder 23:00 reverts it).

### Trend notes 1–5 Dec
- No URGENT any run; "today" searches return stale pages. Formats: story+twist, did-you-know, myth vs fact, "X mistakes", episodic পর্ব + ghost/fear.
- Scam pool for later: New-Year greeting-link/APK (~20–28 Dec), USSD call-forwarding, fake-RBI-agent, fake FIR, "boss scam"/WhatsApp takeover, deepfake PM/CM fake-scheme ad → fee + UPI PIN.
- Dates: Flag Day 7 Dec, Energy Conservation 14 Dec, Gita Jayanti 20 Dec, IND v SL ODIs ~19 Dec, Christmas, Poush Sankranti ~mid-Jan. Skip Bengal Assembly/LPG politics.
- Seen 5 Dec: commercial LPG +₹20 from 1 Dec; gold off record, small dips.

### Boss reports 2–4 Dec
- 2 Dec 21:15 · posted পর্ব ১ (YT+FB) · 5 problems, all fixed.
- 3 Dec 21:15 · posted পর্ব ২ + ৩ · 6 problems (quota, rate-limit, thumbnail push).
- 4 Dec 21:15 · posted পর্ব ৪ · 3 problems (quota ×2, thumbnail push fixed 20:50).

### Old rules replaced (for history only — do NOT follow)
- 3 Dec 14:26: "target 50–65 s, 85–100 words" → replaced by 1K-STUCK (30–42 s, 55–70 words).
- 4 Dec 22:51: "midday Short → YT private + publish_at 19:00" → cancelled by owner 5 Dec 17:35.
- Weeks 1–4 "rotate niches" → replaced by one leader niche for 30 days (from 6 Dec).
- Release gaps 30 min → 15 min (owner 5 Dec 17:28).

### P6 script (moved by script doctor, 6 Dec 11:23) — POSTED 5 Dec night -LW6jL4X7hs
- Titles: (1) রাতে ঘুম আসে না? দোষ অর্ধেক কাজের! Zeigarnik Effect (2) ঘুমের আগে এটা লেখো! দাদুর ট্রিক | Sleep Psychology (3) রাত ২টোয় মাথায় কাজ ঘোরে? Zeigarnik | রায়বাড়ি ৬
- 1 (≤2.5 s) বাবলু awake 2:00, দাদু shout "অর্ধেক কাজই তোর ঘুম খাচ্ছে!" · 2 card "জেইগারনিক এফেক্ট", বাবলু "রাত দুটো… কাল প্রেজেন্টেশন, বিল…", দাদু "মনোবিজ্ঞানে বলে, শেষ না-হওয়া কাজ মন বারবার মনে করায়… অ্যালার্মের মতো।" · 3 বাবলু "তাহলে এখন উঠে সব কাজ শেষ করি?" · 4 twist দাদু "না… শুধু কালকের কাজগুলো খাতায় লিখে ফেল।" · 5 card "গবেষণা: বেলর বিশ্ববিদ্যালয়, ২০১৮", narrator on to-do-list study · 6 মামা "আমিও লিস্ট লিখি… লিস্টটাই শেষ হয় না!" · 7 cards + Q "লিস্ট না ফোন?" + loop "রাত দুটো… তবু ঘুম আসে না…"
- Lesson: twist landed ~40% (too early) → later scripts put twist at 60–70%.

## Moved 9 Dec 2026 (owner chat) — Shorts ideas P10–P16 CANCELLED by owner (Shorts = "নিশির ডাক" ghost series, rules/bhoot-series.md)
Short summary of each cancelled plan (full scripts P10/P12 stay in scripts/P10-pecha.md, scripts/P12-jokher-dhon.md):
- P10 "রাতে পেঁচা ডাকল! অমঙ্গল?" — myth-vs-fact, owl eats ~1,000 rats/yr (Wildlife SOS 2025); script READY 8 Dec (7a2be5c).
- P11 "বটগাছে রাতে কারা ঝগড়া করে? গেছো ভূত?" — twist = flying-fox bats (Wikipedia Indian flying fox).
- P12 "উঠোন খুঁড়তেই ঘটি! যখের ধন?" — comic reveal, naya paisa 1957–64; script READY 8 Dec (9712520).
- P13 "খেজুর রসের হাঁড়ি ফাঁকা! গেছো ভূত?" — twist = palm civet "toddy cat" (TNC blog 2025, Wikipedia).
- P14 "টিকটিকি ডাকল! কথা সত্যি?" — gecko calls peak sunset/sunrise (Wildlife Research 48(2) 2021).
- P15 "রাতে দাদুর গলায় ডাক! নিশি?" — twist = দাদু sleep-talking (Wikipedia Somniloquy); outside proof 6.2 L L_6XsnaMAuc.
- P16 "বোবায় ধরল! বুকে কে বসে?" — sleep paralysis 7.6% lifetime (Sharpless & Barber 2011).
Proof lines used: yt_search 7–8 Dec (খেজুর রস cartoon 1.3 L; টিকটিকি 34.5K/1.4 L; বোবায় ধরা 8.2 L XOVn9j4Iofk; গেছো ভূত Shorts 60K–37 L).

## Posted reels — full morning lines N1, N3, N5, N7 (moved from the live log by the morning producer, 16 Dec; word for word)
- 2026-12-09 morning · নিশির ডাক পর্ব ১ "মা পাশে শুয়ে, তবু বাইরে মায়ের গলা?!" (N1) · posted FB+IG (morning) · FB 107216060824227_1802125285255245 (video 1177875028265944) 10:00 · IG: 17996875659026676 10:15 (Bangla, same MP4+caption) · YT xnWWJ41xyTM 13:33 10 Dec (MP4 deleted 8bef53f) · 11.3 s, 3 scenes, 9 words · voice: EL eleven_v4 Kahani G (Nishi lines + echo filter), 89 credits · music Darkest Child 0.09 (credit in caption) · sfx clock_creepy+knock_wood · watermark ✓ · qc PASS (-14.3 LUFS) · retention_check PASS (first sound 0.00 s, longest still 0.8 s, loop 0.96, frame-1 Y 29)
- 2026-12-10 morning · নিশির ডাক পর্ব ৩ "দরজা পর্যন্ত পায়ের ছাপ, ফেরার ছাপ নেই?!" (N3) · posted FB+IG (morning) · FB 107216060824227_1803392085128565 (video 4381056322195284) 10:00 · IG: 18104243624556795 10:15 (Bangla) · YT FXG9pqMoFS0 13:31 12 Dec (MP4 deleted a077c74) · 14.4 s, 4 scenes, 16 words · voice: EL eleven_v4 Bhumi G/Kahani G/Bunty, 148 credits (EL ~6,770 left) · music Lost Frontier 0.08 · sfx door_open ×2 · watermark ✓ · qc PASS (-17.2 LUFS warn) · retention_check PASS (sound 0.00 s, still 0.6 s, loop 0.96, Y 55) · spec scripts/specs/N3-spec-maker.py
- 2026-12-11 morning · নিশির ডাক পর্ব ৫ "৬ জনের বাড়ি, থালা সাজানো ৭টা?!" (N5) · posted FB+IG (morning) · FB 107216060824227_1804624468338660 (video 1432520548655121) 10:00 · IG: 18035115605858643 10:15 · YT: queue · 14.4 s, 4 scenes, 17 words · voice: EL v4 Kahani G/Bhumi G/Jeet + Nishi (Kahani, asetrate 0.92 + echo), 157 cr (EL ~2,936 left) · music Night Vigil 0.08 · dim 0.35–0.4 · qc PASS (-14.8 LUFS) · retention_check PASS (sound 0.00 s, still 0.6 s, loop 0.76, Y 51) · spec scripts/specs/N5-spec-maker.py
- 2026-12-12 morning · নিশির ডাক পর্ব ৭ (N7) · posted FB+IG (morning) · FB 107216060824227_1805888768212230 (video 1385711943524431) 10:00 · IG: 18614119420069105 10:15 · YT: queue · 13.5 s, 4 scenes, 12 words · voice: EL v4 Kahani G+Bhumi G mixed (Nishi echo) + Bunty + Bhumi G, 186 cr (EL ~2,546 left) · music Darkest Child 0.08 · qc PASS (-14.2 LUFS) · retention_check PASS (sound 0.00 s, still 0.5 s, loop 0.87, Y 33) · spec scripts/specs/N7-spec-maker.py (1aba6fb)

## Posted reels — full evening lines N2, L2, N4, N6 (moved from the live log by the morning producer, 17 Dec; word for word)
- 2026-12-09 evening · নিশির ডাক পর্ব ২ "তিনবার ডাকলে নিশি নয়… তবু ওটা কে?!" (N2) · posted FB+IG (evening) · FB 107216060824227_1802617655206008 (video 1143971731852364) 18:53 · IG: 17961173151286190 19:08 (Bangla) · YT zlcto6Dyblc 18:44 11 Dec (15 tags sent; MP4 deleted 8fedac3; thumb maker fired 18:54) · 14.9 s, 4 scenes, 15 words · voice: EL eleven_v4 Dadu ×3 (Nishi + echo) + Bhumi G, 183 credits · music Echoes of Time 0.09 · sfx clock_creepy/knock_wood/door_knob · watermark ✓ · qc PASS (-15.3 LUFS) · retention_check PASS (sound 0.00 s, still 0.5 s, loop 0.92, Y 32) · spec scripts/specs/N2-spec-maker.py
- 2026-12-09 evening · LONG · রায়বাড়ি পর্ব ১১ "পেট্রোলের দাম আসলে কে ঠিক করে? এক লিটারের হিসেব | Petrol Price India" (L2) · posted (long, YouTube only) · YT 0TddhmJ_LXQ 19:20 public, cat 27, 6 chapters, 14 tags · 3:27 (recording 3:19) 16:9, 36 scenes · voice: owner (voice/L2.mp3), words by EL scribe (1,824 EL credits!) · music Investigations 0.08 (credit in desc) · motion ✓ (13 events) · watermark ✓ · qc --long PASS (-15.2 LUFS) · spec scripts/specs/L2-spec-maker.py + L2-motion.json (021f52f) · thumb maker fired ~19:30
- 2026-12-10 evening · নিশির ডাক পর্ব ৪ "নেটওয়ার্ক নেই, তবু মায়ের ফোন?!" (N4) · posted FB+IG (evening) · FB 107216060824227_1803844045083369 (video 1437199078174142) 18:57 · IG: 17867899749692615 19:12 · YT wpYshH9otgQ 12:44 16 Dec (MP4 deleted 9a9f9c2; thumb maker fired 12:54) · 14.5 s, 4 scenes, 17 words · voice: EL v4 Jeet + Kahani G (Nishi echo), 176 cr (EL ~3,090 left) · music Echoes of Time 0.08 · dim 0.35–0.4 · qc PASS (-16.2 LUFS) · retention_check PASS (sound 0.00 s, still 0.8 s, loop 0.90, Y 31) · spec scripts/specs/N4-spec-maker.py
- 2026-12-11 evening · নিশির ডাক পর্ব ৬ (N6) · posted FB+IG (evening) · FB 107216060824227_1805075998293507 (video 1197023076232762) 18:50 · IG: 17988073937904559 19:05 · YT: queue · 16.8 s, 4 scenes, 22 words · voice: EL v4 Bhumi G + Dadu (+Nishi echo), 204 cr · music Ghost Story 0.08 · qc PASS (-16.4 LUFS) · retention_check PASS (sound 0.00 s, still 0.5 s, loop 0.80, Y 52) · spec scripts/specs/N6-spec-maker.py

### Moved from live log by script doctor, 17 Dec 2026 11:4x (text unchanged)
- 2026-12-12 evening · নিশির ডাক পর্ব ৮ (N8) · posted FB+IG (evening) · FB 107216060824227_1806335071500933 (video 1713047327017644) 18:50 · IG: 18345595810260629 19:05 · YT: queue · 15.4 s, 4 scenes, 22 words · voice: EL v4 Dadu/Kahani G/Bunty, 79 cr (producers' EL acct = starter, 32,467 left, reset ~12 Jan) · music Lost Frontier 0.08 · qc PASS (-15.5 LUFS) · retention_check PASS (sound 0.00 s, still 0.5 s, loop 0.93, Y 36) · spec scripts/specs/N8-spec-maker.py (fda268c)
- N22 Tue 22 PM · H2 "আমরা ২ জন, গরম চায়ের ভাঁড় ৩টে?!" · বাসে ওঠে না, হেঁটে বন্ধ চায়ের দোকান; তালা ঝুলছে, বেঞ্চে ৩টে ভাঁড়ে ধোঁয়া (frame 1) · cliff টুম্পা: "তিন নম্বরটা… খালি হচ্ছে!" · টুম্পা+দাদু · glow #FFB347 · প্রমাণ: N9 7.3 s + N5 6.0 s FB (count); leave the bus fast: 2 rival bus-ghosts this week (C9rmEa23aZA 20.7K/d)
- N23 Wed 23 AM · H4 "আমরা বাইরে, ঘরে তবু আমরাই বসে?!" · উঠোন, আলো-জ্বলা জানলায় দাদু-টুম্পার কালো ছায়া (N21-এর সেই দুজন) · মা দরজায়: "তোরা তো কখন ফিরেছিস!" · cliff মা, হাত খিলে: "আমার টুম্পা… কোনটা?" · ৩ জন; shadows only, no faces · glow #FFB347 · প্রমাণ: "নকল আপনজন" pShZ0WFfqh4 1.3L/d, xHREC0nm8r8 ~50K/d (both long; short = অনুমান)

## Moved 2026-12-17 (owner chat, boss reports 10–12 Dec)
- 10 Dec 21:15 boss · posted: yes (N3 FB 10:00/IG 10:15; N4 FB 18:57/IG 19:12; YT N1 xnWWJ41xyTM 13:33) · problems seen: 10 OPEN checker + 8 Problems lines · log 48.0 → ~41.8 KB (rest = protected queue/scripts/open items/scoreboard) · old text → overflow /areas/reel-archive-2026-12.md (now 37.8 KB — near 40 KB cap; clone OK, push 403, add_repo not offered) · nothing deleted · voice/L3.mp3 not in repo · YT queue 4 (P9 HOLD) · dash/snap v33, 46 old events deleted.
- 11 Dec 21:15 boss · posted: yes (N5 FB 10:00/IG 10:15; N6 FB 18:50/IG 19:05; YT N2 zlcto6Dyblc 18:44) · problems seen: 9 OPEN checker + 10 Problems lines · log 48.5 → 47.2 KB (overflow file at ~40 KB cap → only 4 SEO/trend lines moved) · old text → overflow /areas/reel-archive-2026-12.md (39.6 KB; push 403) · nothing deleted · voice/L3.mp3 not in repo · YT queue 5 (P9 HOLD) · dash/snap v37, 53 old events deleted. OWNER: add repo (push) in a claude.ai chat + recreate boss task, else log can't shrink.
- 12 Dec 21:15 boss · posted: yes (N7 FB 10:00/IG 10:15; N8 FB 18:50/IG 19:05; YT N3 FXG9pqMoFS0 13:31) · problems seen: 7 OPEN + 1 NEW checker + 10 Problems lines · log 47.9 → ~47.0 KB (overflow at ~40 KB cap → only 3 posting/2 FB/1 boss lines moved + duplicate POSTED pointers merged) · old text → overflow /areas/reel-archive-2026-12.md (40.9 KB, read back OK; push 403) · nothing deleted · voice/L3.mp3 + L4.mp3 not in repo · YT queue 6 (P9 HOLD) · dash/snap v41, 54 old events deleted. OWNER: add repo (push) + recreate boss task, else log stays full.

## Queue lines condensed by script doctor, 17 Dec 2026 17:5x (full text from the live log)
- N12 · "সবাই লেপে, তবু উঠোনে আগুন পোহায় কে?!" · আগুনের পাশে শুধু দুটো হাত · cliff: হাতে দাদুর আংটি · scripts/N12-aagun-pohay.md (7f7ec05)
- N13 · "দাদু ঘরে, তবু ছাইয়ে দাদুর আংটি?!" · cliff দাদু: "কাল রাতে আমিও সাড়া দিয়েছি…" · scripts/N13-chhaier-angti.md (7685f71)
- N14 · ঘষা কাচে আঙুলে "বাবলু" · cliff: নিচে "টু…" · v2 title "কাচের ওপারে কে লিখছে বাবলুর নাম?!" · scripts/N14-kache-naam.md
- N15 · secret name "ঝুমু" called in মা's voice, cliff whisper under the খাট · 21 words · scripts/N15-gopon-naam.md (7bce6bd)
- N16 + N17 · dust shape under খাট → mirror shows 3 · 17 / 18 words · scripts/N16-dhulor-daag.md + N17-aynay-tinjon.md (00715e9)
- N18 v1 · "দাদু হাত ধরে, আয়নায় টুম্পা নেই?!" (H4, veranda mirror) · 19 words · 28/30 (Gemini 27) · b242418 → replaced by v2 (footprints) 17 Dec: checker, two mirror scares in a row
- N19 · 19 words · scripts/N19-melar-mike.md · 27/30 (Gemini 26) · N20 · 19 words · scripts/N20-ghorite-sokal.md (b28e04f) · bus shelter · 26/30 (Gemini 20) · N21 · 21 words · scripts/N21-chalok-nei.md (b28e04f) · H1 "বাসে চালক নেই, তবু ভেতরে বাবার গলা?!" · 27/30 (Gemini 24) · phone-proof of its block
- N22 · H2 "আমরা ২ জন, গরম চায়ের ভাঁড় ৩টে?!" · cliff "তিন নম্বরটা… খালি হচ্ছে!" · 22 words, scripts/N22-teen-bhanr.md (d83abdb) · 27/30 (Gemini 24)
- N23 · H4 "আমরা বাইরে, ঘরে তবু আমরাই বসে?!" · cliff মা: "আমার টুম্পা… কোনটা?" · 18 words, scripts/N23-ghore-amrai.md (d83abdb) · 28/30 (Gemini 27)
- N24 plan (strategist 16 Dec) · H2 "ছবিতে ছিলাম ৬ জন, আজ গুনে ৭?!" · cliff দাদু: "তাহলে ও… এখন কোথায়?" · count n=2 own; photo = অনুমান
- N25 plan (strategist 16 Dec) · H5 "ভিডিও কলে মামা, পেছনে আমাদেরই দরজা?!" · cliff মামা: "দরজা… খুলিস না…" · প্রমাণ: CBXBlZN8YwU 2.9K/d + N4 FB 6.4K

## Moved 17 Dec 2026 19:10 IST (evening producer — full lines of N9 + N10; the log keeps short lines)
- 2026-12-16 morning · নিশির ডাক পর্ব ৯ (N9) · posted FB+IG (morning) · FB 107216060824227_1810851214382652 (video 2194529751185346) 10:00 · IG: 18144063037626535 10:15 · YT: queue · 14.2 s, 4 scenes · voice: EL v4 Bhumi G/Dadu/Bunty (+Nishi echo), ~80 cr · music Night Vigil 0.08 · qc PASS (-16.1 LUFS) · retention_check PASS (sound 0.00 s, still 0.5 s, loop 0.88, Y 56) · spec scripts/specs/N9-spec-maker.py (a22aa2d; new "behind"/"sway"/"slide" wall-shadow props)
- 2026-12-16 evening · নিশির ডাক পর্ব ১০ (N10) · posted FB+IG (evening) · FB 107216060824227_1811266244341149 (video 2327324867826589) 18:50 · IG: 17998839291062164 19:05 · YT: queue · 15.6 s, 4 scenes · voice: EL v4 Bunty + Bhumi G (Nishi echo + phone filter), 88 cr · music Echoes of Time 0.08 · qc PASS (-13.9 LUFS) · retention_check PASS (sound 0.00 s, still 0.3 s, loop 0.96, Y 54) · spec scripts/specs/N10-spec-maker.py (f55cb0e; new "wave" prop)

## Moved 18 Dec 2026 17:5x IST (evening producer — memory log was 46.6/49.2 KB; checker OPEN 11 Dec)
### Posted reels (short lines, 11–12 Dec)
- 2026-12-11 morning · নিশির ডাক পর্ব ৫ "৬ জনের বাড়ি, থালা সাজানো ৭টা?!" (N5) · posted FB+IG (morning) · FB 107216060824227_1804624468338660 (video 1432520548655121) 10:00 · IG: 18035115605858643 10:15 · YT ONEhPCRhAL8 12:44 17 Dec · 14.4 s
- 2026-12-11 evening · নিশির ডাক পর্ব ৬ (N6) · posted FB+IG (evening) · FB 107216060824227_1805075998293507 (video 1197023076232762) 18:50 · IG: 17988073937904559 19:05 · YT: queue · 16.8 s
- 2026-12-12 morning · নিশির ডাক পর্ব ৭ (N7) · posted FB+IG (morning) · FB 107216060824227_1805888768212230 (video 1385711943524431) 10:00 · IG: 18614119420069105 10:15 · YT: queue · 13.5 s
- 2026-12-12 evening · নিশির ডাক পর্ব ৮ (N8) · posted FB+IG (evening) · FB 107216060824227_1806335071500933 (video 1713047327017644) 18:50 · IG: 18345595810260629 19:05 · YT: queue · 15.4 s · EL acct starter, reset ~12 Jan
### SEO learnings
- P5 edit (Windsor update_video_details OK): title "ফেলে দিও না! এই মাটির ঘোড়া ডাকটিকিটে ছিল | Bankura Horse" (was "মাটির ঘোড়া ডাকটিকিটে কেন? …| রায়বাড়ি ৫") · desc rewritten, music credit kept exact · 5 hashtags · 15 tags (+terracotta horse, matir ghora). Result 7 Dec 23:18: 569→572 in 24 h = no lift (feed, not search).
- 11 Dec runs: 0 edits. 12 Dec 12:21: Windsor OK but N1/N2/L2 missing → Gemini · N1 @47 h 7.7K v (~6× median) → no edit · vidIQ 0 · L2 judge 23:17 (1 v). 12 Dec 23:21: Windsor OK (N1–N3 still missing) · L2 @76 h 1 v/2 sh → NO edit (title in rules; reach problem like L1) · N2 YT @28 h → judge Sun 12:17 · 0 edits.
- 16–17 Dec runs: 0 edits · N2 67 v/90.9%, N3 94 v/81.5% = under, but titles = bhoot §6's own H3/H4 examples → no edit (reach, not title) · P7 2.1K/66% · all 15 tags live (Windsor video_tags; Gemini shows only 12).
### Trend notes
- 9–12 Dec radar (7 runs): no URGENT; cold/fog to year-end; Poush Mela ~23 Dec; YT AI-slop + YPP Feb 2027 + re-upload demotion, Meta unlabeled-realistic-AI cut (cartoons exempt) → Problems; "বলা নিষেধ" rule-hook; keep "Bhuter Cartoon"; used: আগুন-পোহানো হাত (N12), ঘষা কাচে নাম (N14); unused: পৌষ-মেলা ফেরা, একটা হারিকেন বেশি, মেলার বন্ধ মাইকে মায়ের গলা.
- 13–16 Dec radar (3 runs): taboo hook 5iuS2AsiUAI hit; YT 16 Jul: template-like/"distressing" videos lose ads → vary episodes (techcrunch 20 Jul); "নিশির ডাক" Shorts small (best 8.7K/6 d vByPoobL0Z4; rival 06fGPs5rLpA uses our rule + খাটের নিচে → N15/N16 wording differ); Poush Mela 23–28 Dec (outlooktraveller.com); YT "Shorts series" = YPP only; bus idea → N21; unused: পিঠের রাতে মায়ের গলায় "পিঠে নিবি?" · 17 Dec 07:45: 0:11 one-scene horror repeats (-9kZWFxDtgk, VAXxd-FDtbE); door + বাবার গলা = crowded (zezup7baZEI); Shorts thumbnails open to verified channels, no feed lift; বাঁশঝাড় idea → N26
### Facebook
- 11–12 Dec runs (4): N5–N8 on FB+IG ✓, 0 re-posts, 0 comments, no new problems. No run line 13–15 Dec.
- 16 Dec runs (2): 19 reels · N9+N10 on FB+IG ✓ · 0 re-posts · 0 comments · followers 239 (+0) · N8 no reach, still open.
### Posting time
- 16 Dec · midday YT: N4 wpYshH9otgQ 12:44 (1st try OK; before 13:30 works if no upload since last reset)
- 11–16 Dec: N5–N10 FB/IG + N2/N3 YT times = same as in Posted reels · N2 YT 1st try OK · N3 YT waited for 13:30 PT reset, 1st try OK
### Boss reports
- 16 Dec 21:20 boss · posted: yes (N9, N10 FB+IG; YT N4) · problems: 11 OPEN checker + 12 Problems lines · log 48,329 → ~48,100 bytes: push 403 + overflow at ~40 KB cap → nothing moved, only duplicates cut · L3/L4 mp3 404 · YT queue 7 (P9 HOLD) · dash v45, 178 old events deleted · OWNER: re-add repo + recreate boss task

## Moved from /areas/reel-log.md by morning producer 21 Dec 2026 (log was 48.1/49.2 KB)
### Posted reels
- 2026-12-18 morning · মামা বনাম দাদু T1 "চুক্তি শেষ! গঙ্গার জল কার?" · posted FB+IG (morning) · FB 107216060824227_1813222154145558 (video 1137678202581453) 10:00 · IG: 17921684682511588 10:15 · NOT YouTube · 39.8 s, 10 lines (মামা 4/দাদু 4/টুম্পা 2) · voice EL v4 Jeet/Dadu/Bhumi G, 235 cr · music Investigations 0.09 · qc --torko PASS (-14.4 LUFS) · retention --torko PASS (sound 0.00 s, still 1.5 s, loop 0.75) · caption has BD "৩১ ডিসেম্বর পর্যন্ত চালু" · news re-checked 09:4x: no new deal · spec scripts/specs/T1-spec-maker.py (70b001f) · MP4 deleted 21 Dec (d11b50d)
- 2026-12-17 morning · নিশির ডাক পর্ব ১১ (N11) · posted FB+IG (morning) · FB 107216060824227_1812047637596343 (video 1181233477613926) 10:00 · IG: 18383309587210725 10:15 · YT: queue · 13.9 s, 4 scenes, 15 words · voice: EL v4 Dadu/Baba + Bhumi G/Bunty (Nishi echo), 95 cr · music Ghost Story 0.08 · qc PASS (-15.1 LUFS) · retention_check PASS (sound 0.00 s, still 0.5 s, loop 0.94, Y 54) · spec scripts/specs/N11-spec-maker.py (60565c8)
- 2026-12-17 evening · নিশির ডাক পর্ব ১২ (N12) · posted FB+IG (evening) · FB 107216060824227_1812487444219029 (video 2430828027452134) 18:51 · IG: 18105139214426948 19:06 · YT: queue · 14.7 s · voice: EL v4 Bhumi G/Dadu/Bunty, 90 cr · music Darkest Child 0.08 · qc PASS (-15.4 LUFS) · retention_check PASS (sound 0.00 s, still 0.2 s, loop 0.94, Y 52) · spec scripts/specs/N12-spec-maker.py (9736624)
- 2026-12-18 evening · নিশির ডাক পর্ব ১৩ (N13) · posted FB+IG (evening) · FB 107216060824227_1813655034102270 (video 1561758253682974) 18:51 · IG: 18647850115045253 19:06 · YT: queue · 15.9 s, 18 words · voice: EL v4 Bhumi G/Dadu, ~88 cr · music Night Vigil 0.08 · qc PASS (-15.0 LUFS) · retention_check PASS (sound 0.00 s, still 0.5 s, loop 0.94, Y 52) · spec scripts/specs/N13-spec-maker.py (5ee6bec)
### Boss reports
- 17 Dec 21:18 boss · posted: yes (N11, N12 FB+IG; YT N5) · problems: 16 OPEN checker + 12 Problems lines · push 403, overflow FULL · L3/L4 mp3 404 · YT queue 8 (P9 HOLD) · OWNER: re-add repo + recreate boss task
- 18 Dec 21:2x boss · posted: yes (T1 AM, N13 PM FB+IG; YT N6 k-Lbz9vWCv0) · problems: 13 Checker lines (9 OPEN) + 15 Problems lines · push 403 · voice/L3 + L4 not in repo · YT queue 8 (P9 HOLD)
### Facebook runs
- 17 Dec runs (11:53, 22:53): 21 reels · N11+N12 on FB+IG ✓ · 0 re-posts · 0 comments · followers 239 (+0) · Messenger refused again · N8 still 2 plays.
- 18 Dec runs (11:55, 22:5x): 23 reels · T1 + N13 on FB+IG ✓ · 0 re-posts · 1 FB comment (T1, reply ready) · followers 245 · N8 5 plays.
### Posting time
- 18 Dec · নিশির ডাক ১৩ (evening) · FB 18:51 · IG 19:06 · 18 Dec · evening YT: N6 k-Lbz9vWCv0 18:44 · 18 Dec · T1 (morning) FB 10:00 · IG 10:15
- 17 Dec · N12 FB 18:51 · IG 19:06 · N11 FB 10:00 · IG 10:15 · midday YT: N5 ONEhPCRhAL8 12:44 (MP4 deleted d176b2a)

### moved by morning producer 23 Dec 2026 (from /areas/reel-log.md)
- 2026-12-19 morning · মামা বনাম দাদু T2 "পেঁয়াজের দাম দ্বিগুণ!" · posted FB+IG (morning) · FB 107216060824227_1814427334025040 (video 1547654354131622) 10:00 · IG: 18039777200911403 10:15 · NOT YouTube · 46.3 s, 10 lines (মামা 4/দাদু 4/টুম্পা 2) · full CTA line 10 + caption (owner 18 Dec) · voice EL v4 Jeet/Dadu/Bhumi G, ~284 cr · music Wallpaper 0.08 · qc --torko PASS (-14.1 LUFS) · retention --torko PASS (sound 0.00 s, still 1.5 s, loop 0.76) · news re-checked 09:4x (onion easing, no new figure) · spec scripts/specs/T2-spec-maker.py (81f53c0) · MP4 deleted 23 Dec
- 19 Dec · মামা বনাম দাদু T2 (morning) · FB 10:00 · IG 10:15 · YT: never (torko)

## Log cleanup 23 Dec 2026 (owner chat: "লগ ফাইলটা ফাঁকা করো, ফালতু জিনিস ডিলিট করো")
Dropped from /areas/reel-log.md, short summary of what was not yet here (full scripts are in scripts/):
- Boss 19–23 Dec: posted T2, T3, T4, T5 (22 Dec nothing), YT N7 19 Dec, N8 23 Dec; repo push 403 every night since 6 Dec.
- T3: FB 107216060824227_1815573610577079, IG 18186600505430348, 54.0 s · T4: FB 107216060824227_1816702757130831, IG 18122131436469636, 53.8 s · T5: FB 107216060824227_1819400570194383, IG 17922490104514428, 54.4 s.
- Old topics final (1–8 Dec, views/avg %): lokkotha P4 2.4K/57%, P7 1.8K · scam 1.7K/48% · food 1.3K/42% · geopolitics 1.2K/33% · psychology 1.2K/36% · heritage 561/44% · finance 179/42%.
- Thumbnails N2–N8: jpgs in thumbnails/ (N8 set by vidIQ; the rest left to owner).
- YT rule (Cartoon Brew 17 Aug 2026; from Feb 2027): YPP entry 8K watch h/yr or 20M Shorts views/90 d. Meta 2–3 Dec 2026: unlabeled photo-real AI loses reach, cartoons exempt.
- Parked: L3, L4 (scripts ready), L5 picnic idea; N14–N29 scripts ready; ghost ideas: পৌষ-মেলা ফেরা, একটা হারিকেন বেশি, পিঠের রাতে "পিঠে নিবি?", কুয়াশায় বাবার সাইকেলের ঘণ্টি, মেলার পুতুল জানলায় ফেরে, সবচেয়ে লম্বা রাত.
