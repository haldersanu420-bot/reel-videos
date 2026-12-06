# টুল আর কানেক্টর (Windsor, vidIQ, Gemini, ElevenLabs)

> এটা নিয়মের খাতার অংশ — `CLAUDE.md`-এর মতোই সমান জোর। আগে `CLAUDE.md` পড়ো (বিশেষ করে §৫ "কখনো নয়")। কে পড়বে: যে এজেন্ট Windsor/vidIQ/Gemini/ElevenLabs ছোঁয় — প্রায় সবাই, চেকার।
> Part of the rulebook, same weight as `CLAUDE.md`. Read `CLAUDE.md` first. Section numbers (§) are the same as before the split.

## ৮. টুল আর জায়গা (Where things are)

- এই রিপো (`haldersanu420-bot/reel-videos`): `tools/` (রেন্ডার, ভয়েস, ছবি), `fonts/`, `music/` + `CREDITS.md`, `examples/project.json`, `connector/worker.js` (Gemini কানেক্টর, Cloudflare Worker `reel-videos`)।
- Gemini কানেক্টর: লেখার কাজে (হুক/আইডিয়ার দ্বিতীয় মত), মডেল `gemini-3.5-flash-lite`। **গবেষণার ফ্রি টুলও এখানে (মালিক, ৬ ডিসেম্বর):** `yt_search`, `yt_videos`, `yt_channel`, `yt_comments`, `yt_suggest`, `gemini_watch_youtube` — কীভাবে ব্যবহার → `rules/strategy.md` §6a। YouTube কী (`YOUTUBE_API_KEY`) শুধু Cloudflare Secrets-এ, এজেন্ট কখনো দেখে না/চায় না। কোটা: দিনে ১০,০০০ ইউনিট, সার্চ ১০০টা, রিসেট দুপুর ১:৩০ IST। **ভাগ (৬ ডিসেম্বর):** রিল ওয়াচার দিনে ≤ ২,০০০ ইউনিট (১৫টা সার্চ), বাকিটা স্ট্র্যাটেজিস্ট, ট্রেন্ড রাডার আর বাকিদের। `<worker>/health`-এ `youtube_key_set` দেখায় কী বসানো কিনা।
- **yt-dlp নয়:** ক্লাউড সেশন থেকে youtube.com বন্ধ (প্রক্সি 403, ৬ ডিসেম্বর পরীক্ষা), আর ভিডিও/অডিও নামানো §৫-এ মানা। ট্রান্সক্রিপ্ট লাগলে `gemini_watch_youtube`।
- নেটওয়ার্কে অ্যালাউ করা: speech.platform.bing.com, api.elevenlabs.io, elevenlabsusercontent.com, incompetech.com, GitHub, npm।

## ১২. টেকনিক্যাল নিয়ম (খাতা থেকে এখানে সরানো, বস, ৫ ডিসেম্বর) — সবাই মানবে

**Accounts:** YouTube "Shouvranil Halder" Windsor youtube 140901, vidIQ channel UCllGznUS59oxKeFVk0v664Q · Facebook Page "The Bong Stranger" facebook_organic 107216060824227 · Instagram "thebongstranger" instagram 17841404072850283 (Hindi only) · NEVER "JIV FUN".

**Windsor:** get_fields before get_data; ask 3–6 fields, ONE account, short date_preset (last_7d / last_30d). Async: if "pending" or slow, repeat the IDENTICAL call (up to ~10×). YouTube field names: "video" (= id), "video_title", "views". YouTube data lags 2–3 days — missing rows ≠ flop. The YouTube daily quota (reads + upload_video) is often used up until ~13:30 IST: before that, read with vidIQ and retry uploads after 13:30. publish_at only works on PRIVATE uploads (not used now).

**vidIQ (free plan only, never buy):** use it at once whenever Windsor gives no numbers. vidiq_balance (free) first, stop if < 20. vidiq_video_stats = 5 credits; whole team max 2 stats calls/day; reuse any numbers logged in the last 12 h. Write "source: vidIQ" + credits left. No retention data → "provisional". Credits reset ~19th. vidiq_update_video_thumbnail works (owner verified 2 Dec).

**Gemini:** always model "gemini-3.5-flash-lite" (default gives 503). If it fails, skip it — never block.

**ElevenLabs (Shorts):** free tier only (10,000 chars/month); use only if chars left ≥ script chars + 1500. Audio url = creative_get_flow_run_status → media[i].url ("?Expires=…&Signature=…", without response-content-disposition); curl-check each; one failure → whole reel edge-tts (never mix engines). Default free voice bn-IN-BashkarNeural.

**Facebook Manager limits:** the connector can't reply to/hide FB comments or read Messenger (no pages_messaging permission) → ready replies go in the log for the owner; owner checks the inbox.
