# 3D লুক — এখন থেকে সব রিল এভাবে (মালিক, ২৭ ডিসেম্বর ২০২৬ ২০:৩৯)
OWNER 27 Dec 20:39 (after seeing the 3D picnic sample): "দারুণ হয়েছে… এরকমই তুমি করো… প্রডিউসারকে ইনস্ট্রাকশন দাও যে এরকমভাবে এরপর থেকে করতে হবে" and "আরেকটু বেটার করতে হবে". **🔴 OWNER 28 Dec 00:07: "কাল থেকে সব 3D হবে, আর 2D হবে না, পুরনো সব মুছে ফেলো." Every reel from the morning of 28 Dec (H3b) on is 3D. There is NO 2D any more, not even as a fallback.** This file wins over every older rule about drawing. Story, voice, captions, CTA, INDIA RULE, music and posting rules stay as they are. **FINAL (owner 27 Dec 22:19): this look, with the realistic faces of 27 Dec night (skin pores, real hair strands, sculpted nose and cheeks). NO anime: he saw a trial and disliked it. Never draw anime eyes, ink outlines or speed-line characters.**

## ১. কী দিয়ে
- `tools/three/people.py` = পুরো পরিবার (mama, dadu, tumpa, ma, baba, bablu), মুখের ভাব, হাত, চোখ, ঠোঁট নড়া। অতিথি/ভিড়ের জন্য raju, pintu, mithu, kaka (`instance` + `as_collection` = ২৫ জনের ভিড়, সস্তায়)। `sets.py` = picnic, room, uthon + জিনিস (trunk, gur_pot, plate, phone, card, handi, cat, suitcase, bone, thermometer)। `studio.py` = ক্যামেরা, আলো, burst (রঙিন গ্যাগ-পর্দা)। `reel3d.py` = পুরো রিল।
- নমুনা: `scripts/specs/H3b-shots.py` (প্রথম পুরো 3D রিল, ন'টা দৃশ্য, `H3b-mix.json` সহ) আর `H5-shots.py`। প্রতি রিলে কপি → `scripts/specs/H<n>-shots.py`।
- একবার: `pip install --break-system-packages bpy opencv-python-headless scipy` (Blender, ৪২৮ MB, ফ্রি)। ইনস্টল না হলে মালিককে বলো, চুপচাপ 2D নয়।

## ২. ধাপ (আগের সন্ধ্যায়)
1. গলা + `tools/tighten.py` (hashi-series §3)। মোচড়ের আগের থামা: SHOTS-এ `after=.4`।
2. `python3 tools/three/reel3d.py audio SHOTS W` → সময়। তারপর `sheet` → `sheet.png` **চোখে দেখো**; সন্দেহ হলে `still SHOTS W N সেকেন্ড` (১৫ সে.)।
3. `render SHOTS W 560` বারবার, "ALL DONE" পর্যন্ত (১০ মিনিটের কমান্ডে ধরে; থামলে যেখানে ছিল সেখান থেকে চলে)। ~২২ সে. প্রতি ফ্রেম, ২৮ সে. রিল = ৪২০ ফ্রেম ≈ ১৫০–১৬০ মিনিট। একসঙ্গে দুটো রেন্ডার নয়।
4. `join` → `W/raw.mp4` → `tools/watermark.py apply raw.mp4 wm.mp4` → `tools/soundtrack.py W/mix.json W/cartoon.json wm.mp4 videos/<date>-hashi-<n>.mp4` → `qc.py --hashi`, `retention_check.py --hashi`। দুটোই PASS + `look.png` দেখা।
5. একটা দৃশ্য বদলালে শুধু তার ফ্রেম মোছো (`timing.json`-এর সেকেন্ড × ১৫), তারপর আবার `render`।

## ২ক. 🔴 লুক v2 — "৮টা keyword" (মালিক, ২৮ ডিসেম্বর ২২:০৯: "২, ৪, ৮ এরপর থেকে হবে… বাকিগুলো দৃশ্য বুঝে তুমি নিজের মতো করে করবে")
কোড: `tools/three/look.py`। H6 (৩০ ডিসে) থেকে প্রতি রিলে। H5 v2 (২৯ ডিসে, রাতে নতুন করে বানানো) পেয়েছে শুধু ৮ (bloom + রং); ওটা তৈরি, আবার রেন্ডার নয়।
**প্রতি রিলে, সবসময় (নিজে থেকেই চলে, `reel3d.py` ডাকে; বন্ধ করবে না):**
- **২ PBR টেক্সচার** `pbr()`: দেয়ালে চুন-ফাটল আর দাগ, স্টিলে হাতের ছাপ, কাঠ/টিনে ঘষা, কাপড়ে বুনট। মুখের চামড়া-চোখ ছোঁয় না। নতুন জিনিসের material-এর নাম ঠিক দাও (wall, floor, steel, wood, cloth, rust…), নাম দেখে কাজ করে।
- **৪ ছায়া** `shadows()`: একটা জোরালো আলো + কম ভরাট আলো; ঘরে জানলার শিকের রোদ দেয়ালে। মুখ অন্ধকার লাগলে `shadows=dict(fill=.8)`।
- **৮ Bloom + রং** `grade()`: লেখা বসার আগে ছবিতে। প্রতি দৃশ্যে `grade="day"` (বাইরে, দিন) / `"warm"` (ঘর, না লিখলে এটাই) / `"night"` / `"gag"` (burst, নিজে থেকেই)। দরকারে `bloom=.2`।
**দৃশ্য বুঝে (জোর করে নয়, গল্পে মানালে; এক রিলে ১–৩টে):**
- **৩ ভিড়** = `SE.instance` + `SE.as_collection` (মেলা, লাইন, পিকনিক)। **৬ আলো** = `SE.string_lights(a, b)`, `SE.diya(x, y)`, রাত হলে `shadows=dict(night=True), grade="night"` (H6-এর ৩১-এর রাতে মানায়)। **৭ কণা** = `fx=["dust"]` ঘরের রোদে, `["mist"]` শীতের ভোরে, `["embers"]` আগুন/প্রদীপে, `["sparkle"]` চমকে; রেন্ডারের সময় বাড়ে না। **৫ জল** = `SE.water(x0, x1, y0, y1)` (পুকুর, ঘাট)। **১ আকার** = নতুন সেট/জিনিস সাদামাটা বাক্স নয়, আসল গড়ন (খড়ের চাল, ইটের গাঁথনি)।
- `string_lights`, `diya`, `water` একটা `up(t)` ফেরায়: দৃশ্যের update-এ ডাকো, আর ওই জায়গাটা `moving`-এ রাখো। জল পুরো পর্দা জুড়ে নড়লে ফ্রেম ধীর হয়, তাই এক রিলে এমন দৃশ্য একটাই।
**দেখো:** মুখ ফোনে পরিষ্কার (ছায়ায় ঢাকা নয়), সাদা জায়গা জ্বলে যায়নি, চরিত্র আগের মতোই। রিলের লেখা ঢাকা পড়েনি।
**সময়:** মাপা (২৮ ডিসে): ঘরের দৃশ্য ~২২ সে. প্রতি ফ্রেম (আগে ~২১), পুরো পর্দার জল ~৩০ সে.। ২৮ সে. রিল ≈ ২ ঘণ্টা ৪০ মিনিট, তাই রেন্ডার **রাত ৮:১৫-র মধ্যে** শুরু। `studio.py`-র samples আর denoise ইচ্ছে করে কমানো, বাড়াবে না।

## ৩. মান (প্রতি রিলে আগেরটার চেয়ে একটা জিনিস ভালো)
- ফ্রেম ১ = বড়, আওয়াজ ছাড়াও মজার। মুখ বড় (lens ৬৮–৭৮)। প্রতি দৃশ্যে নতুন ক্যামেরা, ≤ ৩.৫ সে.।
- হাত-মাথা-চোখ সবসময় কিছু করছে; মোচড়ে `T.pop` (লাফিয়ে ওঠা)। যে শোনে সে-ও মুখের ভাব বদলায়।
- দেখো: হাত জিনিস ফুঁড়ে যাচ্ছে না, লেখা মুখ ঢাকছে না, চোখ যেদিকে কথা সেদিকে, পর্দার ধারে কাটা জিনিস নয়, `moving`-এর বাইরে কিছু নড়ে না (নড়লে জোড়ার দাগ পড়ে)।
- মুখ কাছে রাখো (lens ৬৮–৭৮), নইলে চামড়া আর চুলের কাজ ফোনে ধরা পড়ে না। নতুন চুল/গোঁফ = `people.strands` (আলাদা আলাদা চুল), কাপড় = `cloth` (নরম কোঁচ)।
- টেক্সচার: উল, স্টিল, মাটি, কাঠ, ঘাসের মতো আসল জিনিস; নতুন জিনিসও `lib3d.py`-র `lathe`/`tube`/`ball` + noise-bump দিয়ে, সমতল রং নয়।
- 3D **কার্টুন**, আসল মানুষের মতো মুখ নয় (Meta সীমা দেয়)। অন্যের চরিত্র বা ডিজাইন নকল নয়।
- নতুন সেট বা জিনিস বানালে `sets.py`-তে রেখে push করো, পরের রিলে কাজে লাগবে।

## ৪. সময়ে না হলে
3D রাত ১২টার মধ্যে শেষ না হলে যা হয়েছে push করে (shots ফাইল + গলা `voice/H<n>/`) খাতায় লেখো কোথায় আটকেছে। সকালের রান তখন 3D-টাই শেষ করে পোস্ট করবে, দেরি হলে হোক (রাত ৯টা পর্যন্ত)। তাও না হলে সেদিন রিল নেই, মালিককে সোজা কারণ বলো। **2D কখনো নয়**, আধখানা 3D-ও নয়।

## ৫. মাপা
3D রিলগুলোর (H3b, H5–H7) skip %, গড় দেখা, শেয়ার আগের 2D-র H2, H3-র পাশে রেখে ২ জানুয়ারির রিপোর্টে সোজা বলো: 3D-তে ভালো হলো, না খারাপ।
