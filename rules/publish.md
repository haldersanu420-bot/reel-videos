# পোস্ট করা: SEO, আপলোড, পোস্টের সময়, থাম্বনেল, ড্যাশবোর্ড

> এটা নিয়মের খাতার অংশ — `CLAUDE.md`-এর মতোই সমান জোর। আগে `CLAUDE.md` পড়ো (বিশেষ করে §৫ "কখনো নয়")। কে পড়বে: সব প্রোডিউসার, SEO অপ্টিমাইজার, ফেসবুক ম্যানেজার, থাম্বনেল মেকার, বস রিপোর্ট, চেকার।
> Part of the rulebook, same weight as `CLAUDE.md`. Read `CLAUDE.md` first. Section numbers (§) are the same as before the split.

## ৪. কীভাবে রিল বানাতে হবে — ধাপ ৯–১১ (SEO, আপলোড, পরিষ্কার)

9. **SEO (শর্টস):** টাইটেল ৬০ অক্ষরের কম (বাংলা হুক + একটা ইংরেজি সার্চ শব্দ, সৎ কৌতূহল); বাংলা বিবরণ; ৩–৫ হ্যাশট্যাগ (#Shorts সহ); ১০–১৫ বাংলা/ইংরেজি/বাংলিশ ট্যাগ। টাকার বিষয়ে "এটা আর্থিক পরামর্শ নয়"। লম্বা ভিডিওর SEO আলাদা — নিচে দেখো।
10. **আপলোড:** MP4 `videos/`-এ push → raw লিংক 200 দিচ্ছে কিনা দেখো → Windsor `upload_video` (account 140901, public, made_for_kids false)। rate-limit হলে ১০ মিনিট পর আবার, সর্বোচ্চ ৩ বার; প্রতিবার আগে দেখো ভিডিও আগেই উঠে গেছে কিনা।
10b. **Facebook (শুধু রিল — লম্বা ভিডিও Facebook-এ যাবে না):** ৭ ডিসেম্বর থেকে নতুন রিল **আগে Facebook-এ** (নিচে "পোস্টের সময়")। raw লিংক থাকতে থাকতে Windsor `facebook_organic`, account `107216060824227`, execute_action `create_reel` (video_url = একই raw লিংক, description = বাংলা ক্যাপশন: হুক লাইন + ২–৩ লাইন + কমেন্ট প্রশ্ন + ৫–৮ হ্যাশট্যাগ, টাকার বিষয়ে "এটা আর্থিক পরামর্শ নয়", স্ক্যামে 1930 হেল্পলাইন, মিউজিক ক্রেডিট লাইন)। একবারই চালাও (দুবার = দুটো পোস্ট); ব্যর্থ হলে ১০ মিনিট পর একবার, আগে Page-এর সাম্প্রতিক পোস্ট দেখে নাও উঠে গেছে কিনা। খাতায় Facebook post id লেখো। Facebook ব্যর্থ হলেও YouTube পোস্ট ঠিক থাকবে — শুধু খাতায় আর মালিককে জানাও।
10c. **Instagram (শুধু রিল, শুধু হিন্দি):** Facebook-এর ~১৫ মিনিট পরে Windsor `instagram`, account `17841404072850283`, `create_video_post` {video_url = হিন্দি MP4-এর raw লিংক, caption = হিন্দি ক্যাপশন ≤২২০০, share_to_feed: true}। একবারই। হিন্দি ভার্সন বা Instagram ব্যর্থ হলে Problems-এ এক লাইন — YouTube/Facebook আটকাবে না। হিন্দি বানানোর নিয়ম §১২-তে।
11. **পরিষ্কার:** হিন্দি MP4 Instagram শেষ হলেই মুছে দাও। **বাংলা MP4 `videos/`-এ থাকবে যতক্ষণ না YouTube-এ ওঠে** (YT queue) — YouTube আপলোড শেষ (বা চূড়ান্ত ব্যর্থ) হলে তবেই মুছবে (`voice/` কখনো নয়)। queue-তে ৭ দিনের বেশি পুরনো রিল YouTube-এ না গেলে বস রিপোর্ট মালিককে জিজ্ঞেস করবে। খাতায় "posted" লেখো, মালিককে ২ লাইনে লিংক পাঠাও।

### পোস্টের সময় (মালিক, ৭ ডিসেম্বর — আগের ৩ + ৫ + ৬ ডিসেম্বরের নিয়ম বাতিল)
- **Facebook + Instagram: রোজ ২টো রিল, রবি/বুধ সহ।** সকালের রিল: প্রোডিউসার ২ ৯:৪৩-এ শুরু → Facebook **১০:০০–১০:৩০** (তৈরি হলেই, ১০:০০-র আগে নয়) → ১৫ মিনিট পরে Instagram (হিন্দি)। সন্ধ্যার রিল: প্রোডিউসার ৫:৪৩-এ শুরু → Facebook **~৭:০০** (৬:৫০-এর আগে নয়) → ১৫ মিনিট পরে Instagram (হিন্দি)।
- **রিল ১০–২০ সেকেন্ড** (মালিক, ৭ ডিসেম্বর; ৩০–৪২ সেকেন্ডের নিয়ম বাতিল) — `rules/shorts-make.md` ধাপ ২।
- **YouTube আলাদা — "YT queue":** YouTube-এর জন্য নতুন কিছু বানানো হয় না। Facebook-এ যাওয়া প্রতিটা রিল খাতার "## YT queue"-এ এক লাইনে ওঠে (তারিখ · পর্ব · slug · বাংলা MP4 path · FB id · YouTube টাইটেল/বিবরণ/ট্যাগ তৈরি)। YouTube স্লটে (মঙ্গল/বৃহ/শনি ১২:৪৩, সোম/শুক্র ৬:৪৩) প্রোডিউসার queue-র **সবচেয়ে পুরনো** রিলটা (একবারে একটাই) Windsor `upload_video`-এ তোলে, ১০ মিনিট পরে থাম্বনেল মেকার চালায়, তারপর MP4 মোছে আর queue থেকে লাইনটা "Posted reels"-এ সরায় (YT id সহ)। queue খালি হলে সেদিনের সকাল/সন্ধ্যার রিল Facebook-এ ওঠা পর্যন্ত ৪৫ মিনিট অপেক্ষা; তারপরও খালি হলে সেদিন YouTube নেই — Problems-এ এক লাইন।
- **রবিবার ১২:৪৩ আর বুধবার ৬:৪৩ = YouTube-এ লম্বা ভিডিও**; সেই রান শর্টস ছাড়ে না। মালিকের ভয়েস না থাকলে সেই রান YT queue থেকে একটা রিল YouTube-এ দেয় (নতুন রিল বানায় না)।
- একই সময়ে দুটো প্রোডিউসার রিপোতে push করতে পারে — push-এর আগে সবসময় `git pull --rebase origin main`।
- খাতার "## Posting time"-এ প্রতি পোস্টে এক লাইন: তারিখ, ধরন, Facebook / Instagram / YouTube সময়।
- স্ট্র্যাটেজিস্ট: রিল ৪৮ ঘণ্টা পেরোলে কোন দিন/ঘণ্টায় ছাড়া ভিডিও ভালো চলছে মিলিয়ে "## Posting time"-এ এক লাইনের সুপারিশ লিখবে। নির্ধারিত কাজের সময় (scheduled task) কেউ নিজে বদলাবে না — দরকার হলে খাতায় লেখো, বস (মালিকের চ্যাট) বদলাবে।

## ১২. টেকনিক্যাল নিয়ম — থাম্বনেল আর ড্যাশবোর্ড

**Thumbnails:** tools/thumbnail.py, 1280×720, spec JSON next to each JPG in thumbnails/. Shorts → "layout":"center" (YouTube shows only x 438–842); LONG → full width. One of our characters with one clear emotion, 2–3 short Bengali lines, one red/yellow word, must match the video. Set via vidIQ with a commit-pinned raw link, only if balance ≥ 40. Facebook Reel covers can't be set by the connector → owner. **When (owner, 6 Dec):** the thumbnail maker has no clock schedule; it runs ONCE per video, started by the producer ~10 min after the YouTube upload (producer step 7b, fire_trigger trig_01MCpDFn8tFyGJPXypp9KKCC with the video id).

**Dashboard "রিল টিম কন্ট্রোল রুম"** (artifact 4605ee47-687d-4f35-bf00-b6320d42809d): producers (after posting) and the boss report refresh it — ToolSearch "select:mcp__claude-artifacts__db_get,mcp__claude-artifacts__db_write" → db_get "dash/snap" → keep its field shape (at, views, viewsNote, reels[{n,niche,st 1-4,when,say,info[]}], niche[[…]], plat, issues[[status,text]], res, notes[[status,text]]) → db_write op "set" with ifVersion. Bengali, facts from the log only. If it fails: one line under Problems, never block posting.
