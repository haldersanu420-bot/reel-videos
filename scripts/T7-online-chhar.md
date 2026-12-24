# T7 — "অনলাইনে ভুয়ো ছাড়! এবার বন্ধ?" — FINAL SCRIPT — READY (20 Dec 2026, script doctor) — **Fri 25 Dec** MORNING (FB ~10:00) · **v2 cut 24 Dec 11:2x (script doctor) — use the v2 block below**

> ## ✅ v2 — এটাই বানাবে (script doctor, ২৪ ডিসে ১১:২৩) — torko §২ (২৮–৪০ সে.) + §৪ক এডিটিং v2 + §৪খ মিউজিক
> **৮ লাইন · ≈৮১ শব্দ · ~৩৪–৩৮ সে.** · মামা ৩ · দাদু ৩ · টুম্পা ২ (দুই পক্ষ সমান) · কোনো লাইন > ১৩ শব্দ নয়। গল্প (§৪ক.৬): বড় সংখ্যা + রাগ → উত্তর → আরও সন্দেহ → উত্তর → নতুন প্রশ্ন → উত্তর → মামার মোড় (নিজেই হেল্পলাইন বলে) → ভোট-প্রশ্ন।
> শুরু: `scripts/specs/T6-spec-maker.py` → `T7-spec-maker.py`; মিক্স `T6-mix.json` → `T7-mix.json` (নতুন মিউজিক, `"music_db": -8` বা কম)। ডার্ক-প্যাটার্ন অডিটের লাইন বাদ (জায়গা নেই) — বাকি তথ্য নিচের "তথ্য" অংশেরই।
>
> | # | চরিত্র | আবেগ | লাইন (শব্দ) | শট / মোশন গ্রাফিক্স (`"type":"mg"`, at/until = শব্দ) | sfx |
> |---|---|---|---|---|---|
> | 1 | মামা | [angry] | সত্তর শতাংশ ছাড়! অথচ আসল দাম কত, কেউ জানে না! (৯) | ফ্রেম ১ = মামার বড় রাগী মুখ, হাতে ফোন + পার্সেল (`zoom [1.85,2.05]`) → "ছাড়!"-এ কাট: **`count`** ০ → ৭০, suffix "% ছাড়?!", sub "আসল দাম?", bg ORG | impact ০.০ সে. · counter |
> | 2 | দাদু | [calm] | পয়লা জানুয়ারি থেকে নিয়ম বদলাচ্ছে বটে। ছাড়ের পাশে আগের দামও লিখতে হবেক। (১২) | দাদু মাঝারি শট, ছোট বোর্ড "১ জানুয়ারি ২০২৭" | swipe |
> | 3 | মামা | [angry] | আগের দাম? ওরা তো ইচ্ছেমতো বানিয়ে লিখবে! (৭) | মামার বড় মুখ (ভ্রু কোঁচকানো) | — (মিউজিক প্রায় ফাঁকা) |
> | 4 | দাদু | [calm] | উঁহু। গত তিরিশ দিনের সবচেয়ে কম দামটাই লিখতে হবেক। (১০) | "উঁহু"-র আগে ০.৩ সে. stop → **`list`** title "আগের দাম মানে?", items [["ইচ্ছেমতো দাম", false], ["গত ৩০ দিনের সবচেয়ে কম দাম", true]], bg GRN | ding (দ্বিতীয়টা চড়া) |
> | 5 | টুম্পা | [curious] | আর ফোনে সবার আগে যা ভাসে, সেগুলো কি বিজ্ঞাপন? (৯) | টুম্পা মাঝারি শট, হাতে ফোন | swipe |
> | 6 | দাদু | [calm] | বিজ্ঞাপন হলে লেখা থাকবেক। মেয়াদ, কোন দেশের মাল — কেনার আগেই জানাবেক। (১২) | "লেখা"-য় **`zero`** icons [ফোন, ট্যাগ], stamp "বিজ্ঞাপন = Sponsored", bg BLUE → "মেয়াদ,"-এ **`flow`** left "দোকান" right "ক্রেতা", icons [ক্যালেন্ডার, গ্লোব, বাক্স], big "কেনার আগেই", sub "মেয়াদ · কোন দেশের · ফেরত নীতি", bg ORG | stamp · whoosh |
> | 7 | মামা | [surprised→calm] | বেশ! তবু ঠকলে কিন্তু উনিশশো পনেরোয় ফোন করব! (৯) | মামার মুখ, রাগ গলে হাসি (মোড়); ছোট বোর্ড "☎ ১৯১৫ — জাতীয় ক্রেতা হেল্পলাইন" | riser + impact (মিউজিক আনন্দে ফেরে) |
> | 8 | টুম্পা | [excited] | তুমি কার দলে — মামা না দাদু? কমেন্টে লেখো, লাইক আর ফলো করো! (১৩) | মামা–দাদু মুখোমুখি → "কমেন্টে"-এ **`cta`** ["কমেন্ট করো", "লাইক", "ফলো"], bg GRN | pop · শেষ হিট |
>
> মোশন গ্রাফিক্স ৫টা (≥৪ ✓): count → list → zero → flow → cta — T6-এর ক্রম (count, flow, list, zero, list, cta) আর রং (count BLUE) থেকে আলাদা (§৪ক.৩)। শট ~১২–১৪টা, কোনোটা > ৬ সে. নয়। বাবল/নাম-ট্যাগ নয়, `"caption_y": 1400`, `"flash": false`।
> EL টেক্সটে: "১৯১৫" → "উনিশশো পনেরো" (লাইনে লেখাই আছে)। দাদুর বাঁকুড়া টান: বটে, হবেক, থাকবেক, জানাবেক। EL ≈ ২০০ ক্রেডিট + মিউজিক ~২৭০ + এফেক্ট ~১৫।
> **মিউজিক মুড (প্রম্পটের জন্য, T6-এর থেকে আলাদা):** 120 BPM, dotara + light tabla + soft synth bass, playful-suspicious "bazaar haggling" feel; ০–৬ সে. পুরো তাল, ৬–১১ প্রায় ফাঁকা (সন্দেহ), ১১ সে.-এ ফেরে, ২৪ সে.-এ মোড়ে উজ্জ্বল, শেষে পরিষ্কার হিট; "room in the midrange for a speaking voice"।
> **ক্যাপশন:** নিচের "ক্যাপশন" হুবহু, শুধু Kevin MacLeod-এর Music লাইন বাদ দিয়ে "চরিত্রগুলো কাল্পনিক, ভয়েস ও মিউজিক AI দিয়ে তৈরি।" (§৪খ.৫) — ক্যাপশনে "প্রতি বছর ডার্ক-প্যাটার্ন অডিট" থাকুক (সত্যি তথ্য, ভিডিওতে না থাকলেও ক্ষতি নেই)। তথ্যসূত্রে যোগ: Business Today (২১ সেপ্টেম্বর ২০২৬), Deccan Herald।
> **খবর ২৪ ডিসে আবার দেখা:** চালু এখনও ১ জানুয়ারি ২০২৭ — পিছোনোর কোনো খবর নেই (ibtimes.co.in / freepressjournal "tighten from January 1", digit.in "rules to change in 2027", techobserver "NCH integration mandatory from 2027", businesstoday ২১ সেপ্টে)। প্রোডিউসার ২ সকালে আরেকবার দেখবে (§৫)।

Rules: `rules/torko-series.md` + owner log lines 18 Dec 20:20 / 23:00 / 23:03 (home topic → normal debate OK, never mock or run down India; full CTA in video + caption). **Target ~40 s, ~83 spoken words, 9 lines** (torko min 8 lines / 80 words), none over 14 words. Headline: ["অনলাইনে ভুয়ো ছাড়!", "এবার বন্ধ?"]. Badge "#মামা_বনাম_দাদু".
**Topic = script doctor 20 Dec** (strategist + radar off). Peg = new e-commerce rules **in force from 1 Jan 2027** — 8 days after the slot, so the news is "coming next week" (like T4's 1 Jan car prices; T4 = cars, this = online shopping, no overlap). Rules notified Sep 2026; still in Dec news (telanganatoday 7 Dec). Not T3–T6 again (bill, cars, interest, EU deal).
**Why shorter (data):** FB T1 39.8 s → 47% watched, 10K plays; T2 46.3 s → 18%; T3 54.0 s → 11% @2 h. So T7 stays ~40 s.
Set: বারান্দা, মামার হাতে ফোন + ক্যুরিয়ারের পার্সেল, পাশে খোলা জামার বাক্স (bg `veranda`, morning). Music: calm info track 0.08, not T3's "Investigations" / T2's "Wallpaper".
Sides (vote question = "অনলাইনে ঠকবই" মামা vs "নতুন নিয়মে ঠকা কমবে" দাদু): মামা = burnt shopper, angry, doubts; দাদু = explains the new rule with facts. Line 7 মামা softens with a real question → nobody looks foolish. India rule: the government rule protects buyers; no jab at India, no party/leader names, no shop/app brand names or logos (no Amazon/Flipkart — "অনলাইন দোকান" only).

| # | চরিত্র | আবেগ | লাইন | বোর্ড (ওপরে) |
|---|---|---|---|---|
| 1 | মামা | [angry] | সত্তর শতাংশ ছাড় লেখে, অথচ আসল দাম কত কেউ জানে না! | বড় "৭০% ছাড়?!" লাল কাটা দামের ট্যাগ + "আসল দাম?" |
| 2 | দাদু | [calm] | পয়লা জানুয়ারি থেকে নিয়ম বদলাচ্ছে বটে। ছাড়ের পাশে আগের দামও দেখাতে হবেক। | "১ জানুয়ারি ২০২৭ থেকে নতুন নিয়ম" · ক্যালেন্ডার |
| 3 | মামা | [angry] | আগের দাম? ওরা তো ইচ্ছেমতো বানিয়ে লিখবে! | "আগের দাম = ?" প্রশ্নচিহ্ন |
| 4 | দাদু | [calm] | উঁহু। গত তিরিশ দিনের সবচেয়ে কম দামটাই আগের দাম ধরতে হবেক। | "আগের দাম = গত ৩০ দিনের সবচেয়ে কম দাম" ✅ |
| 5 | টুম্পা | [curious] | আর ফোনে সবার আগে যেগুলো ভেসে ওঠে, ওগুলো? | ফোনের স্ক্রিন, ওপরের জিনিসে "?" |
| 6 | দাদু | [calm] | বিজ্ঞাপন হলে স্পষ্ট লেখা থাকবেক। চালাকি ধরতে প্রতি বছর নিজেদের অডিট বটে। | "Sponsored = বিজ্ঞাপন" ট্যাগ · "চালাকি (ডার্ক প্যাটার্ন) অডিট: প্রতি বছর" |
| 7 | মামা | [surprised] | তাহলে মেয়াদের তারিখ, আর বিদেশি মাল কোন দেশের — সেটাও জানাবে? | "মেয়াদ · কোন দেশের · ফেরত নীতি" |
| 8 | দাদু | [calm] | কেনার আগেই জানাতে হবেক। ঠকলে ফোন করো উনিশশো পনেরো নম্বরে। | বড় "☎ ১৯১৫ — জাতীয় ক্রেতা হেল্পলাইন" |
| 9 | টুম্পা | [excited] | তুমি কার দলে — মামা না দাদু? কমেন্টে লেখো, লাইক আর ফলো করো! | "মামা: ঠকবই 😤 · দাদু: ঠকা কমবে 🙂 · কমেন্ট · লাইক · ফলো" |

Spoken words ≈ 83 (lines 7–13 words). Lines: মামা 3 · দাদু 4 · টুম্পা 2. Voices: মামা Jeet · দাদু Dadu (Bankura টান: বটে, হবেক, থাকবেক) · টুম্পা Bhumi G. EL ≈ 230 credits. First word ≤ 0.5 s; frame 1 = মামার angry face + phone + the red "৭০% ছাড়?!" tag. New board every 3–6 s (9 boards / ~40 s).
Opinion lines (no fact claimed): 1 ("৭০%" = মামা's example, not a statistic), 3, 7 (question). Every fact is in lines 2, 4, 6, 8 (checked below).
Pronunciation: producer may write "উনিশ শো পনেরো" and "স্পনসর্ড" is not spoken (board only).

## Hook pick (/30: fear/anger · curiosity · clear with sound off)
| opening | mine | Gemini 3.5 flash-lite |
|---|---|---|
| **মামা angry, phone, "৭০% ছাড়?! আসল দাম?": "সত্তর শতাংশ ছাড় লেখে, অথচ আসল দাম কত কেউ জানে না!"** | **25** | 23 |
| দাদু calm, "১ জানুয়ারি থেকে নতুন নিয়ম": "পয়লা জানুয়ারি থেকে অনলাইন কেনাকাটার নিয়ম বদলাচ্ছে।" | 15 | 15 |
| টুম্পা, "স্পনসর্ড = বিজ্ঞাপন": "ফোনে সবার আগে যে জিনিস ভাসে, ওটা কি আসলে বিজ্ঞাপন?" | 21 | 24 |
| মামা slams a parcel, "ঠকেছি!": "অনলাইনে কিনে আবার ঠকলাম! এর কোনো বিচার নেই?" | 22 | 22 |
| মামা, "৩০ দিনের সবচেয়ে কম দাম": "এবার থেকে ছাড়ের পাশে আগের দামও লিখতে হবে!" | 18 | 18 |
Kept #1: torko §2 wants an angry face + the biggest number in frame 1 — only #1 has both, and every viewer has seen a fake "৭০% ছাড়". Gemini's top (#3) is calm and has no number → kept as line 5. #4's slammed parcel goes into the frame-1 picture.

## ক্যাপশন (FB = IG)
অনলাইনে ভুয়ো ছাড়! এবার বন্ধ? 🛒😤
১ জানুয়ারি ২০২৭ থেকে নতুন ই-কমার্স নিয়ম: ছাড়ের পাশে আগের দাম (গত ৩০ দিনের সবচেয়ে কম দাম) দেখাতে হবে, বিজ্ঞাপন হলে "Sponsored" লিখতে হবে, প্রতি বছর ডার্ক-প্যাটার্ন অডিট, মেয়াদের তারিখ আর বিদেশি মালের দেশের নাম কেনার আগেই। ঠকলে জাতীয় ক্রেতা হেল্পলাইন ১৯১৫।
তুমি কার দলে — মামা (অনলাইনে ঠকবই) না দাদু (নতুন নিয়মে ঠকা কমবে)? কমেন্টে লেখো 👇 ভালো লাগলে লাইক আর ফলো করো!
তথ্যসূত্র: Moneylife (১২ সেপ্টেম্বর ২০২৬), Free Press Journal (১১ সেপ্টেম্বর ২০২৬), Deccan Herald, Telangana Today (৭ ডিসেম্বর ২০২৬), AIR News (১৯১৫)। চরিত্রগুলো কাল্পনিক, ভয়েস AI দিয়ে তৈরি।
(v2: এই Music লাইন বাদ — "ভয়েস ও মিউজিক AI দিয়ে তৈরি।" ওপরের লাইনে যোগ হবে, §৪খ.৫)
#মামা_বনাম_দাদু #অনলাইন_কেনাকাটা #বাংলাখবর #India #BanglaCartoon

## তথ্য (২০ ডিসেম্বর দেখা) — পোস্টের আগে আবার একবার দেখো
- **চালু ১ জানুয়ারি ২০২৭ (Consumer Protection (E-Commerce) Amendment Rules 2026):** moneylife.in ১২ সেপ্টে · freepressjournal.in ১১ সেপ্টে · dailypioneer "from January 2027" · telanganatoday ৭ ডিসে।
- **ছাড়ের পাশে আগের দাম = ছাড় ঘোষণার আগের ৩০ দিনের সবচেয়ে কম দাম:** moneylife · freepressjournal (দুটোই "30 days", "lowest price")।
- **বিজ্ঞাপন/Sponsored স্পষ্ট লেখা:** moneylife · freepressjournal।
- **ডার্ক প্যাটার্ন: ২০২৩ গাইডলাইন মানা + প্রতি বছর নিজেরা অডিট + সার্টিফিকেট দেখানো:** moneylife ("self-audit every year") · freepressjournal ("annual self-audits") → লাইনে "প্রতি বছর নিজেদের অডিট"।
- **মেয়াদ (best-before), ফেরত/রিফান্ড নীতি, ওয়ারেন্টি কেনার আগে; বিদেশি মালে দেশ + আমদানিকারকের নাম:** moneylife · freepressjournal।
- **জাতীয় ক্রেতা হেল্পলাইন ১৯১৫:** navbharatlive (NCH 1915) · newsonair.gov.in (toll-free consumer helpline)। নতুন নিয়মে প্রতিটা ই-কমার্স সংস্থাকে NCH-এর সঙ্গে যুক্ত হতে হবে (moneylife · freepressjournal)।
- বাদ (দরকার নেই / সংখ্যা মেলেনি): জরিমানার অঙ্ক (কোনো সূত্রে নেই), অভিযোগের সময়সীমা, NCH-এর মোট অভিযোগ সংখ্যা (একটাই সূত্র), সার্চ-রেজাল্ট নিয়ম (সময় নেই)।
- Producer 2 (২৪ ডিসে ০৯:৪৩): "e-commerce rules January 1 2027" একবার দেখো — চালুর তারিখ পিছোলে লাইন ২ আর ক্যাপশন ঠিক করো (না হলে বিষয় বদলাও, §৫)।
