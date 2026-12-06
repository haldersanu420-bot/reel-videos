# পোস্ট করা: SEO, আপলোড, পোস্টের সময়, থাম্বনেল, ড্যাশবোর্ড

> এটা নিয়মের খাতার অংশ — `CLAUDE.md`-এর মতোই সমান জোর। আগে `CLAUDE.md` পড়ো (বিশেষ করে §৫ "কখনো নয়")। কে পড়বে: সব প্রোডিউসার, SEO অপ্টিমাইজার, ফেসবুক ম্যানেজার, থাম্বনেল মেকার, বস রিপোর্ট, চেকার।
> Part of the rulebook, same weight as `CLAUDE.md`. Read `CLAUDE.md` first. Section numbers (§) are the same as before the split.

## ৪. কীভাবে রিল বানাতে হবে — ধাপ ৯–১১ (SEO, আপলোড, পরিষ্কার)

9. **SEO (শর্টস):** টাইটেল ৬০ অক্ষরের কম (বাংলা হুক + একটা ইংরেজি সার্চ শব্দ, সৎ কৌতূহল); বাংলা বিবরণ; ৩–৫ হ্যাশট্যাগ (#Shorts সহ); ১০–১৫ বাংলা/ইংরেজি/বাংলিশ ট্যাগ। টাকার বিষয়ে "এটা আর্থিক পরামর্শ নয়"। লম্বা ভিডিওর SEO আলাদা — নিচে দেখো।
10. **আপলোড:** MP4 `videos/`-এ push → raw লিংক 200 দিচ্ছে কিনা দেখো → Windsor `upload_video` (account 140901, public, made_for_kids false)। rate-limit হলে ১০ মিনিট পর আবার, সর্বোচ্চ ৩ বার; প্রতিবার আগে দেখো ভিডিও আগেই উঠে গেছে কিনা।
10b. **Facebook (শুধু শর্টস — লম্বা ভিডিও Facebook-এ যাবে না):** YouTube আপলোডের পরে (একই raw লিংক থাকতে থাকতে) Windsor `facebook_organic`, account `107216060824227`, execute_action `create_reel` (video_url = একই raw লিংক, description = বাংলা ক্যাপশন: হুক লাইন + ২–৩ লাইন + কমেন্ট প্রশ্ন + ৫–৮ হ্যাশট্যাগ, টাকার বিষয়ে "এটা আর্থিক পরামর্শ নয়", স্ক্যামে 1930 হেল্পলাইন, মিউজিক ক্রেডিট লাইন)। একবারই চালাও (দুবার = দুটো পোস্ট); ব্যর্থ হলে ১০ মিনিট পর একবার, আগে Page-এর সাম্প্রতিক পোস্ট দেখে নাও উঠে গেছে কিনা। খাতায় Facebook post id লেখো। Facebook ব্যর্থ হলেও YouTube পোস্ট ঠিক থাকবে — শুধু খাতায় আর মালিককে জানাও।
10c. **Instagram (শুধু শর্টস, শুধু হিন্দি):** Facebook-এর ~১৫ মিনিট পরে Windsor `instagram`, account `17841404072850283`, `create_video_post` {video_url = হিন্দি MP4-এর raw লিংক, caption = হিন্দি ক্যাপশন ≤২২০০, share_to_feed: true}। একবারই। হিন্দি ভার্সন বা Instagram ব্যর্থ হলে Problems-এ এক লাইন — YouTube/Facebook আটকাবে না। হিন্দি বানানোর নিয়ম §১২-তে।
11. **পরিষ্কার:** YouTube, Facebook আর Instagram শেষ হলে (বা চূড়ান্ত ব্যর্থ হলে) তবেই রেন্ডার করা MP4 রিপো থেকে মুছে দাও (`voice/` কখনো নয়)। খাতায় "posted" লেখো, মালিককে ২ লাইনে লিংক পাঠাও।

### পোস্টের সময় (owner, ৩ + ৫ ডিসেম্বর)
- প্রোডিউসার: তৈরি হলেই YouTube-এ public (সঙ্গে সঙ্গে), তারপর §১-এর ক্রমে Facebook আর Instagram। খাতার "## Posting time"-এ এক লাইন: তারিখ, ধরন, তিনটে সময়।
- স্ট্র্যাটেজিস্ট: রিল ৪৮ ঘণ্টা পেরোলে কোন দিন/ঘণ্টায় ছাড়া ভিডিও ভালো চলছে মিলিয়ে "## Posting time"-এ এক লাইনের সুপারিশ লিখবে। নির্ধারিত কাজের সময় (scheduled task) কেউ নিজে বদলাবে না — দরকার হলে খাতায় লেখো, বস (মালিকের চ্যাট) বদলাবে।

## ১২. টেকনিক্যাল নিয়ম — থাম্বনেল আর ড্যাশবোর্ড

**Thumbnails:** tools/thumbnail.py, 1280×720, spec JSON next to each JPG in thumbnails/. Shorts → "layout":"center" (YouTube shows only x 438–842); LONG → full width. One of our characters with one clear emotion, 2–3 short Bengali lines, one red/yellow word, must match the video. Set via vidIQ with a commit-pinned raw link, only if balance ≥ 40. Facebook Reel covers can't be set by the connector → owner. **When (owner, 6 Dec):** the thumbnail maker has no clock schedule; it runs ONCE per video, started by the producer ~10 min after the YouTube upload (producer step 7b, fire_trigger trig_01MCpDFn8tFyGJPXypp9KKCC with the video id).

**Dashboard "রিল টিম কন্ট্রোল রুম"** (artifact 4605ee47-687d-4f35-bf00-b6320d42809d): producers (after posting) and the boss report refresh it — ToolSearch "select:mcp__claude-artifacts__db_get,mcp__claude-artifacts__db_write" → db_get "dash/snap" → keep its field shape (at, views, viewsNote, reels[{n,niche,st 1-4,when,say,info[]}], niche[[…]], plat, issues[[status,text]], res, notes[[status,text]]) → db_write op "set" with ifVersion. Bengali, facts from the log only. If it fails: one line under Problems, never block posting.
