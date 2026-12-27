# 3D লুক — এখন থেকে সব রিল এভাবে (মালিক, ২৭ ডিসেম্বর ২০২৬ ২০:৩৯)
OWNER 27 Dec 20:39 (after seeing the 3D picnic sample): "দারুণ হয়েছে… এরকমই তুমি করো… প্রডিউসারকে ইনস্ট্রাকশন দাও যে এরকমভাবে এরপর থেকে করতে হবে" and "আরেকটু বেটার করতে হবে". **From the reel of 29 Dec on, every new reel is made in this 3D look.** It wins over every older rule about the flat 2D drawing. Story, voice, captions, CTA, INDIA RULE, music and posting rules stay as they are. **FINAL (owner 27 Dec 22:19): this look, with the realistic faces of 27 Dec night (skin pores, real hair strands, sculpted nose and cheeks). NO anime: he saw a trial and disliked it. Never draw anime eyes, ink outlines or speed-line characters.** Exception: H3b (28 Dec) stays 2D, because it has to be built the same morning.

## ১. কী দিয়ে
- `tools/three/people.py` = পুরো পরিবার (mama, dadu, tumpa, ma, baba, bablu), মুখের ভাব, হাত, চোখ, ঠোঁট নড়া। `sets.py` = picnic, room, uthon + জিনিস (trunk, gur_pot, plate, phone, card)। `studio.py` = ক্যামেরা, আলো, burst (রঙিন গ্যাগ-পর্দা)। `reel3d.py` = পুরো রিল।
- নমুনা: `scripts/specs/H5-shots.py` (৮টা দৃশ্য, সব স্টিল দেখা)। প্রতি রিলে কপি → `scripts/specs/H<n>-shots.py`।
- একবার: `pip install --break-system-packages bpy opencv-python-headless scipy` (Blender, ৪২৮ MB, ফ্রি)। ইনস্টল না হলে মালিককে বলো, চুপচাপ 2D নয়।

## ২. ধাপ (আগের সন্ধ্যায়)
1. গলা + `tools/tighten.py` (hashi-series §3)। মোচড়ের আগের থামা: SHOTS-এ `after=.4`।
2. `python3 tools/three/reel3d.py audio SHOTS W` → সময়। তারপর `sheet` → `sheet.png` **চোখে দেখো**; সন্দেহ হলে `still SHOTS W N সেকেন্ড` (১৫ সে.)।
3. `render SHOTS W 560` বারবার, "ALL DONE" পর্যন্ত (১০ মিনিটের কমান্ডে ধরে; থামলে যেখানে ছিল সেখান থেকে চলে)। ~১৫ সে. প্রতি ফ্রেম, ২৮ সে. রিল = ৪২০ ফ্রেম ≈ ১০০–১২০ মিনিট (task prompt-এ ৬০–৭০ লেখা, সেটা পুরনো)। একসঙ্গে দুটো রেন্ডার নয়।
4. `join` → `W/raw.mp4` → `tools/watermark.py apply raw.mp4 wm.mp4` → `tools/soundtrack.py W/mix.json W/cartoon.json wm.mp4 videos/<date>-hashi-<n>.mp4` → `qc.py --hashi`, `retention_check.py --hashi`। দুটোই PASS + `look.png` দেখা।
5. একটা দৃশ্য বদলালে শুধু তার ফ্রেম মোছো (`timing.json`-এর সেকেন্ড × ১৫), তারপর আবার `render`।

## ৩. মান (প্রতি রিলে আগেরটার চেয়ে একটা জিনিস ভালো)
- ফ্রেম ১ = বড়, আওয়াজ ছাড়াও মজার। মুখ বড় (lens ৬০–৭২)। প্রতি দৃশ্যে নতুন ক্যামেরা, ≤ ৩.৫ সে.।
- হাত-মাথা-চোখ সবসময় কিছু করছে; মোচড়ে `T.pop` (লাফিয়ে ওঠা)। যে শোনে সে-ও মুখের ভাব বদলায়।
- দেখো: হাত জিনিস ফুঁড়ে যাচ্ছে না, লেখা মুখ ঢাকছে না, চোখ যেদিকে কথা সেদিকে, পর্দার ধারে কাটা জিনিস নয়, `moving`-এর বাইরে কিছু নড়ে না (নড়লে জোড়ার দাগ পড়ে)।
- মুখ কাছে রাখো (lens ৬৮–৭৮), নইলে চামড়া আর চুলের কাজ ফোনে ধরা পড়ে না। নতুন চুল/গোঁফ = `people.strands` (আলাদা আলাদা চুল), কাপড় = `cloth` (নরম কোঁচ)।
- টেক্সচার: উল, স্টিল, মাটি, কাঠ, ঘাসের মতো আসল জিনিস; নতুন জিনিসও `lib3d.py`-র `lathe`/`tube`/`ball` + noise-bump দিয়ে, সমতল রং নয়।
- 3D **কার্টুন**, আসল মানুষের মতো মুখ নয় (Meta সীমা দেয়)। অন্যের চরিত্র বা ডিজাইন নকল নয়।
- নতুন সেট বা জিনিস বানালে `sets.py`-তে রেখে push করো, পরের রিলে কাজে লাগবে।

## ৪. সময়ে না হলে
3D রাত ১১:৩০-এর মধ্যে শেষ না হলে যা হয়েছে push করে (shots ফাইল + গলা `voice/H<n>/`) খাতায় লেখো কোথায় আটকেছে। সকালের রান তখন পুরনো 2D লুকে বানাবে, আর মালিককে সোজা বলবে কেন। দিন ফাঁকা যাবে না, আধখানা 3D-ও যাবে না।

## ৫. মাপা
প্রথম তিনটে 3D রিলের (H5–H7) skip %, গড় দেখা, শেয়ার 2D-র H2, H3, H3b-র পাশে রেখে ২ জানুয়ারির রিপোর্টে সোজা বলো: 3D-তে ভালো হলো, না খারাপ।
