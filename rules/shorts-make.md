# শর্টস বানানো (Make a Short)

> এটা নিয়মের খাতার অংশ — `CLAUDE.md`-এর মতোই সমান জোর। আগে `CLAUDE.md` পড়ো (বিশেষ করে §৫ "কখনো নয়")। কে পড়বে: স্ক্রিপ্ট ডাক্তার, সব প্রোডিউসার, স্ট্র্যাটেজিস্ট (§৪a), চেকার।
> Part of the rulebook, same weight as `CLAUDE.md`. Read `CLAUDE.md` first. Section numbers (§) are the same as before the split.

## ৪. কীভাবে রিল বানাতে হবে (How to make a reel) ✅

1. **হুক (প্রথম ১ সেকেন্ড):** চমকে দেওয়া সংখ্যা / সরাসরি প্রশ্ন / ভুল ধারণা ভাঙা / "বেশিরভাগ মানুষ জানে না…" / গল্পের মাঝখান থেকে শুরু। কখনো "নমস্কার বন্ধুরা" বা চ্যানেলের নাম দিয়ে শুরু নয়।
2. **দৈর্ঘ্য:** শর্টস **৩০–৪২ সেকেন্ড, ৫৫–৭০টা শব্দ, ৬–৭টা দৃশ্য, একটাই কথা, কোনো ভূমিকা নয়** (মালিক, ৩ + ৪ ডিসেম্বর — নিচে 4a) (লম্বা ভিডিও: ৩–৪ মিনিট, ৪০০–৫২০ শব্দ)। ছোট ছোট বাক্য, সহজ কথ্য বাংলা। স্ক্রিপ্ট লম্বা হলে শব্দ কাটো — ভয়েস দ্রুত করবে না।
3. **গঠন:** শুরুতে একটা প্রশ্ন খোলো যার উত্তর শেষে দেবে; প্রতি ৫–৮ সেকেন্ডে নতুন কৌতূহল; একটা মোড় (twist); শেষ লাইন প্রথম লাইনের সাথে মিলবে (রিপ্লে হয়); ফলো/শেয়ার/টিজার শুধু কার্ডে।
4. **স্টাইল (২ ডিসেম্বর থেকে ডিফল্ট):** মালিকের পছন্দের **কার্টুন স্টাইল** — `tools/cartoon_reel.py` + `references/cartoon-style.md` + `examples/cartoon_project.json`। নিজস্ব ফ্ল্যাট 2D চরিত্র (বাবা/মা/ছেলে/মেয়ে…), ডায়লগ বাবল, লাল শব্দ, ওপরে হেডলাইন, হলুদ শব্দ-ক্যাপশন, মুখ নড়া, পপ-ইন জিনিস। ভয়েস: **গল্প বলার মতো স্বাভাবিক গতি, মাঝে মাঝে থামা — তাড়াহুড়ো নয়** (মালিক, ৩ ডিসেম্বর; আগের "দ্রুত" নিয়ম বাতিল)। `premade_speed` ১.০–১.০৫, ফ্রি ভয়েস "+8%"। **ছন্দ নিয়ে বলা** (মালিক, ৩ ডিসেম্বর): কোথাও দ্রুত (ভয়/উত্তেজনা), কোথাও ধীরে (বোঝানো, মোড়, শিক্ষা), মোড়ের আগে থামা, প্রশ্নের পরে ঝুলিয়ে রাখা — রেন্ডারার লাইন দেখে নিজে করে; মোড়ের দৃশ্যে `"twist": true` দাও, দরকারে লাইনে `"pace"`। স্ক্রিপ্টে ছোট ঝাঁঝালো লাইন আর একটু লম্বা বোঝানোর লাইন মিশিয়ে লেখো। ফ্রি ক্রেডিট থাকলে **ElevenLabs** (নিয়ম `references/cartoon-style.md`-এ — ক্রেডিট কেনা নয়, ১,৫০০ অক্ষর বাকি রাখো), না থাকলে বা ডাউনলোড না হলে ফ্রি Microsoft ভয়েস (+8%)। AI ছবি আর লাগবে না।
   **সিরিজ:** প্রতিটা রিল "রায়বাড়ির গল্প"-এর একটা পর্ব — একই পরিবার (বাবা নিতাই, মা শিখা, বাবলু, টুম্পা, দাদু, পল্টু মামা), ব্যাজে "রায়বাড়ি • পর্ব N", শেষে **কমেন্ট প্রশ্ন + শেয়ার লাইন + পরের পর্বের টিজার**। পুরো নিয়ম: `references/series-bible.md`।
   **সাউন্ড ইফেক্ট, মিউজিক ডাকিং, প্রগ্রেস বার, স্ক্রিন শেক — সব রিলে থাকবে (মালিকের পছন্দ, ২ ডিসেম্বর)।** কিন্তু **একসাথে একটাই সাউন্ড** (মালিক, ৩ ডিসেম্বর — একের ওপর এক সাউন্ড গিঞ্জি লাগছিল): স্পেকে ২–৪টে বাছাই করা সাউন্ড, দুটোর মাঝে অন্তত ২ সেকেন্ড, কথার মূল শব্দের ওপর নয়; মিউজিক নরম (`music_volume` ০.০৮–০.১১)। রেন্ডারার নিজেই বাড়তি সাউন্ড ছেঁটে দেয়।
4a. **ভাইরাল হুক নিয়ম — শর্টস (মালিক, ৩ ডিসেম্বর ১৮:৩৭; কারণ: FB-তে লোকে ৫২ সেকেন্ডের রিল গড়ে মাত্র ১০ সেকেন্ড দেখেছে, কোনো রিলে ১টাও কমেন্ট নেই):**
   - **প্রথম ফ্রেম = হুক:** ০ সেকেন্ডেই হেডলাইন + চমকে যাওয়া চরিত্র + মূল জিনিস (প্রপ) স্ক্রিনে। প্রথম শব্দই ঝগড়া/ভয়/টাকার ক্ষতি। দৃশ্য ১ ≤ ২.৫ সেকেন্ড। কোনো ভূমিকা, নাম, "আজ জানব" নয়।
   - **কৌতূহলের ফাঁক:** হেডলাইন একটা প্রশ্ন খোলে যার উত্তর **শেষ ৮ সেকেন্ডের আগে দেবে না**। মাঝখানে শুধু আরও কৌতূহল।
   - **প্রতি ২–৩ সেকেন্ডে কিছু বদলাবে:** নতুন দৃশ্য, জুম, নতুন প্রপ বা কার্ড, চরিত্রের মুখভঙ্গি।
   - **মোড় ৬০–৭০%-এ** (~২৫ সেকেন্ডে), `"twist": true`।
   - **শেষ:** কমেন্ট প্রশ্ন ≤ ৮ শব্দ, দুটো বিকল্প ("এটা না ওটা?") — মুখে বলা + কার্ডে। শেয়ার/ফলো লাইন বলা নয়, শুধু কার্ডে। পরের পর্বের টিজার শুধু কার্ডে (বলা নয়)। **শেষ লাইন প্রথম লাইনে জুড়ে যাবে** যাতে লুপ হয়।
   - **স্ক্রিপ্ট ডাক্তার:** ৫টা হুক লিখে নম্বর দাও (কৌতূহল/শব্দ-ছাড়া বোঝা/আবেগ), সেরাটা নাও; শব্দ ৭০-এর বেশি হলে কাটো — ভয়েস দ্রুত কোরো না (ছন্দের নিয়ম আগের মতোই)।
   - **প্রোডিউসার:** রেন্ডারের পরে দৈর্ঘ্য দেখো — ৪২ সেকেন্ডের বেশি হলে লাইন কাটো, আবার রেন্ডার।
   - **স্ট্র্যাটেজিস্ট:** ৪৮ ঘণ্টা পরে "গড়ে কত সেকেন্ড দেখেছে" (FB avg watch, YT avg view %) মাপো — লক্ষ্য দৈর্ঘ্যের ৬০%+। যে হুক-ধরন বেশি ধরে রাখে, সেটা বেশি করো।
5. **ব্যাকআপ:** কার্টুন রেন্ডার কোনোভাবেই না চললে পুরনো পথ: `tools/tts.py` + SVG ছবি + `tools/render_reel.py` (AI ছবি নয়), আর মালিককে জানাও কেন।
6. **মিউজিক:** `music/` থেকে মুড মিলিয়ে। `music/CREDITS.md`-এর ক্রেডিট লাইন **হুবহু** ভিডিওর বিবরণে দিতে হবে।
7. **রেন্ডার:** আগে `--frames` দিয়ে প্রিভিউ শিট দেখো, তারপর `python3 tools/cartoon_reel.py cartoon.json videos/<YYYY-MM-DD>-<slug>.mp4` (শর্টস 1080×1920; লম্বা ভিডিও spec-এ `"aspect": "16:9"` → 1920×1080)।
8. **কোয়ালিটি চেক:** ১ সেকেন্ড, মাঝখান, শেষ — তিনটে ফ্রেম দেখো। বাংলা বানান ঠিক, কিছু কাটা যায়নি, পড়া যায়, ছবি সুন্দর। খারাপ হলে ঠিক করো, না পারলে **পোস্ট কোরো না**, মালিককে কারণ জানাও।
8b. **ওয়াটারমার্ক — বাধ্যতামূলক (মালিক, ২ ডিসেম্বর):** রেন্ডারের পরে, push/আপলোডের আগে **শেষ ধাপ**: `python3 tools/watermark.py apply raw.mp4 videos/<YYYY-MM-DD>-<slug>.mp4` (রেন্ডার আগে একটা raw ফাইলে করো), তারপর `python3 tools/watermark.py check videos/<file>.mp4 /tmp/wm.png` দিয়ে শিট দেখো — ওপরে-বাঁয়ে ঘোড়ার লোগো + "© শুভ্রনীল হালদার" ব্যাজ আর হালকা চলমান লেখা আছে কিনা, ব্যাজ হেডলাইন/বাবল ঢাকছে না তো। **ওয়াটারমার্ক ছাড়া কোনো রিল YouTube বা Facebook-এ যাবে না।** টুল কাজ না করলে পোস্ট কোরো না, খাতার Problems-এ লেখো আর মালিককে জানাও।
12. **স্টাইল রেফারেন্স:** মালিকের পছন্দের "গল্পে জীবনের শিক্ষা" ফরম্যাট (কার্টুন চরিত্র, ডায়লগ বাবল, লাল হাইলাইট) — `references/style-reference.md` পড়ো। স্ট্র্যাটেজিস্ট, স্ক্রিপ্ট ডাক্তার আর প্রোডিউসার এটা মানবে। শুধু ফরম্যাট শেখা, কপি নয়।

## ১২. টেকনিক্যাল নিয়ম — বানানোর অংশ (Hindi, renderer, music, watermark, series)

**Hindi version for Instagram (Shorts):** same scenes/props/music/sfx/watermark; simple spoken Hindi (not heavy Sanskrit); ALL on-screen text Devanagari; labels बाबा निताई (52), माँ शिखा (46), बबलू (24), टुम्पा (19), दादू (75), पल्टू मामा (48); badge "रायबाड़ी • एपिसोड N"; edge-tts hi-IN-MadhurNeural / hi-IN-SwaraNeural, rate +5%. Font: `cd /tmp && npm pack @fontsource/noto-sans-devanagari@5.0.0`, copy the 400/700 .woff to ~/.fonts, `fc-cache -f` (GitHub/apt fonts blocked). Check frames for broken matras.

**Renderer tips:** `--frames` needs 2+ frame numbers (one crashes); sheet = 2nd arg .png. Fresh clone = detached HEAD → `git push origin HEAD:main`. Bubbles auto-avoid faces (commit 078cc9f); avoid char scale ≥ 0.95 + zoom (heads slide under the headline). Last scene: cards only if cards would cover faces. Sound: one at a time, 2–4 sfx ≥ 2 s apart, music_volume 0.08–0.11, premade_speed ≤ 1.05, rate ≤ +10%. Mark the twist scene "twist": true.

**Music + SFX:** music/ = 37 Kevin MacLeod tracks (CC BY 4.0) — mood table + exact credit line in music/CREDITS.md; never the same track twice in a row; never chart/film/trending songs. music/sfx/ = 42 CC0 sounds + 6 ambience loops ("ambience": "amb_village", "amb_night" …).

**Watermark + logo:** tools/watermark.py (badge top strip x24 y6, 80% size + faint moving "© শুভ্রনীল হালদার" jumping every 6 s, never over bottom captions or right-edge buttons). Logo "বাঁকুড়ার ঘোড়া" = assets/logo_horse.svg (cream #F6DDB8 horse on terracotta #B5502A circle); full version assets/logo_horse_full.svg. Use the logo on thumbnails/end cards where it fits.

**Series "রায়বাড়ির গল্প":** every reel = next episode (number continues across Shorts and LONG); references/series-bible.md for cast + voices. End: A/B comment question + share card + next-episode teaser card. The memory log's SERIES line holds "Last episode posted".
