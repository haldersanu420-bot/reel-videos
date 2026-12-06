// Gemini MCP connector for Claude — Cloudflare Worker (no build step).
// Secrets/bindings to set in the Cloudflare dashboard:
//   GEMINI_API_KEY  (Secret)  your Google AI Studio API key
//   PATH_SECRET     (Secret)  a long random word; the connector URL is /mcp/<PATH_SECRET>
//   IMAGES          (KV namespace binding) stores generated images for 2 days
//   YOUTUBE_API_KEY (Secret)  free YouTube Data API v3 key (Google Cloud, no billing) for the yt_* research tools
// Optional plain variables: TEXT_MODEL (default gemini-3.8-flash), IMAGE_MODEL (default gemini-2.5-flash-image),
//   VIDEO_MODEL (default gemini-3.5-flash-lite) for gemini_watch_youtube
//
// Research tools (owner approved 6 Dec 2026): the YouTube key stays in Cloudflare Secrets (CLAUDE.md §5),
// so cloud agents never see it. YouTube free quota: 10,000 units/day, search 100 calls/day, resets 1:30 PM IST.

const TOOLS = [
  {
    name: "gemini_generate_text",
    description: "Ask Google Gemini to write or brainstorm text (e.g. alternative Bengali hooks, script ideas, title options). Returns plain text.",
    inputSchema: {
      type: "object",
      properties: {
        prompt: { type: "string", description: "What Gemini should write." },
        model: { type: "string", description: "Optional Gemini model id." },
      },
      required: ["prompt"],
    },
  },
  {
    name: "gemini_generate_image",
    description: "Generate one image with Google Gemini and return a download URL (PNG/JPEG, kept 2 days). Download it with curl and use it as a reel scene.",
    inputSchema: {
      type: "object",
      properties: {
        prompt: { type: "string", description: "English scene description. Say 'vertical 9:16, no text'." },
        model: { type: "string", description: "Optional image model id." },
      },
      required: ["prompt"],
    },
  },
  {
    name: "yt_search",
    description: "Search YouTube (free Data API) and return the most-viewed matching videos with views, likes, comments, length, age and views/day. Use to find high-performing (lakh/million view) Bengali Shorts in a niche. Costs 1 of 100 daily searches.",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Search words, Bengali or English, e.g. 'দাদু গল্প টাকা' or 'bangla animation story'." },
        days: { type: "number", description: "Only videos published in the last N days (default 90, 0 = any time)." },
        shorts_only: { type: "boolean", description: "Keep only videos up to 3 minutes (default true)." },
        order: { type: "string", description: "viewCount (default), date, relevance or rating." },
        language: { type: "string", description: "relevanceLanguage, default bn." },
        region: { type: "string", description: "regionCode, default IN." },
        max: { type: "number", description: "How many to return, 1-25 (default 15)." },
      },
      required: ["query"],
    },
  },
  {
    name: "yt_videos",
    description: "Stats and details for up to 50 YouTube videos (ids or URLs): views, likes, comments, length, publish date, channel, tags, start of description. 1 quota unit.",
    inputSchema: {
      type: "object",
      properties: { ids: { type: "string", description: "Video ids or URLs, separated by commas or spaces." } },
      required: ["ids"],
    },
  },
  {
    name: "yt_channel",
    description: "A channel's subscribers and its latest uploads with views, the median, and OUTLIERS (>= 3x the median, the rule in rules/strategy.md §6a). Accepts a UC.. id, @handle or channel URL. ~3 quota units.",
    inputSchema: {
      type: "object",
      properties: {
        channel: { type: "string", description: "UC... id, @handle or https://www.youtube.com/@handle" },
        count: { type: "number", description: "How many latest uploads to check, 5-50 (default 30)." },
        shorts_only: { type: "boolean", description: "Only count videos up to 3 minutes (default false)." },
      },
      required: ["channel"],
    },
  },
  {
    name: "yt_comments",
    description: "Top comments of a public YouTube video (text and likes only, no names), to learn what viewers ask and like. 1 quota unit.",
    inputSchema: {
      type: "object",
      properties: {
        video: { type: "string", description: "Video id or URL." },
        max: { type: "number", description: "1-100 (default 40)." },
        order: { type: "string", description: "relevance (default) or time." },
      },
      required: ["video"],
    },
  },
  {
    name: "yt_suggest",
    description: "YouTube search autocomplete: what people type after these words (free, no key, no quota). Good for Bengali keyword ideas and titles.",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Start of a search, e.g. 'পেট্রোলের দাম'." },
        language: { type: "string", description: "hl, default bn." },
      },
      required: ["query"],
    },
  },
  {
    name: "gemini_watch_youtube",
    description: "Gemini watches a PUBLIC YouTube video (Shorts too) and answers: by default a transcript in the original language plus the hook (first 3 s), structure with timestamps, pacing, background music (mood, tempo, when it changes), every sound effect with its timestamp, silences, ending/CTA and why it works. Free tier: max 8 hours of video a day. Study only, never copy.",
    inputSchema: {
      type: "object",
      properties: {
        url: { type: "string", description: "https://www.youtube.com/watch?v=... or /shorts/... link, or a video id." },
        question: { type: "string", description: "Optional own question instead of the default analysis." },
        model: { type: "string", description: "Optional Gemini model id (default VIDEO_MODEL or gemini-3.5-flash-lite)." },
      },
      required: ["url"],
    },
  },
];

const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json" } });
const rpcResult = (id, result) => json({ jsonrpc: "2.0", id, result });
const rpcError = (id, code, message) => json({ jsonrpc: "2.0", id, error: { code, message } });
const toolText = (id, text, isError = false) => rpcResult(id, { content: [{ type: "text", text }], isError });

async function gemini(env, model, body) {
  const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
    method: "POST",
    headers: { "content-type": "application/json", "x-goog-api-key": String(env.GEMINI_API_KEY || "").trim() },
    body: JSON.stringify(body),
  });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(`Gemini error ${r.status}: ${data?.error?.message || "unknown"}`);
  return data;
}

// ---------- YouTube research helpers ----------
const YT = "https://www.googleapis.com/youtube/v3/";
const DEFAULT_WATCH_PROMPT = `You are helping a faceless Bengali YouTube Shorts team study a successful video. Do NOT suggest copying it: the team keeps its own format (a Bengali family cartoon story) and only learns topics, niches and what works.
Answer in this order, short and concrete:
0. TOPIC: what the video is about, its niche, and why this audience cares about it right now (one or two lines).
1. TRANSCRIPT: every spoken word in the original language, with [m:ss] marks about every 5 seconds. Write "(no speech)" if none.
2. HOOK (0-3 s): exactly what is seen, heard and written on screen, and why it stops the scroll.
3. STRUCTURE: beats with timestamps (setup, turn/twist, payoff, ending).
4. PACING: number of cuts/scene changes, words per second, captions style (size, colour, words per line).
5. MUSIC: is there background music? mood (tense/sad/funny/hopeful...), genre/instruments, tempo (slow/medium/fast), loudness under the voice (low/medium/high). Every moment it starts, stops, drops or changes [m:ss], and what happens in the story at that moment. Name the track only if you are sure; otherwise describe it.
6. SOUND EFFECTS: a list of every sound effect with [m:ss] and what it marks (whoosh on cut, ding on a number, riser before the twist, boom on reveal, cash sound, laugh...). Count them.
7. SILENCE: any deliberate pause or music cut for effect [m:ss].
8. ENDING: the last line / question / call to action, and how the sound ends.
9. WHY IT WORKS: 3 bullets a different creator could learn from (format, sound and pacing only).
10. RISKS: anything misleading, copyrighted or unsafe in it (including copyrighted songs).`;

function ytKey(env) {
  const k = String(env.YOUTUBE_API_KEY || "").trim();
  if (!k) throw new Error("YOUTUBE_API_KEY is not set in the Worker secrets yet. The owner must add it (rules/connectors.md). Skip this step, do not block.");
  return k;
}

async function yt(env, path, params) {
  const u = new URL(YT + path);
  for (const [k, v] of Object.entries(params)) if (v !== undefined && v !== null && v !== "") u.searchParams.set(k, String(v));
  u.searchParams.set("key", ytKey(env));
  const r = await fetch(u.toString());
  const data = await r.json().catch(() => ({}));
  if (!r.ok) {
    const reason = data?.error?.errors?.[0]?.reason || "";
    if (reason === "quotaExceeded" || reason === "dailyLimitExceeded")
      throw new Error("YouTube free quota for today is used up (resets 1:30 PM IST). Try after that; do not retry now.");
    if (reason === "commentsDisabled") throw new Error("Comments are turned off on this video.");
    throw new Error(`YouTube API error ${r.status}: ${data?.error?.message || "unknown"}`);
  }
  return data;
}

function videoId(s) {
  s = String(s || "").trim();
  const m = s.match(/(?:v=|\/shorts\/|youtu\.be\/|\/embed\/|\/live\/)([A-Za-z0-9_-]{11})/);
  if (m) return m[1];
  return /^[A-Za-z0-9_-]{11}$/.test(s) ? s : null;
}

function isoSeconds(d) {
  const m = String(d || "").match(/P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/);
  if (!m) return 0;
  return (+m[1] || 0) * 86400 + (+m[2] || 0) * 3600 + (+m[3] || 0) * 60 + (+m[4] || 0);
}

const fmtNum = (n) => {
  n = Number(n || 0);
  if (n >= 1e7) return (n / 1e7).toFixed(1) + " Cr";
  if (n >= 1e5) return (n / 1e5).toFixed(1) + " L";
  if (n >= 1e3) return (n / 1e3).toFixed(1) + "K";
  return String(n);
};
const fmtDur = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
const clamp = (v, lo, hi, d) => Math.max(lo, Math.min(hi, Math.round(Number(v) || d)));
const median = (a) => {
  if (!a.length) return 0;
  const b = [...a].sort((x, y) => x - y), h = b.length >> 1;
  return b.length % 2 ? b[h] : (b[h - 1] + b[h]) / 2;
};

async function videoRows(env, ids) {
  const out = [];
  for (let i = 0; i < ids.length; i += 50) {
    const data = await yt(env, "videos", { part: "snippet,statistics,contentDetails", id: ids.slice(i, i + 50).join(","), maxResults: 50 });
    for (const v of data.items || []) {
      const secs = isoSeconds(v.contentDetails?.duration);
      const days = Math.max(1, (Date.now() - Date.parse(v.snippet?.publishedAt)) / 864e5);
      const views = Number(v.statistics?.viewCount || 0);
      out.push({
        id: v.id, title: v.snippet?.title || "", channel: v.snippet?.channelTitle || "", channelId: v.snippet?.channelId || "",
        published: String(v.snippet?.publishedAt || "").slice(0, 10), days: Math.round(days), secs, views,
        likes: Number(v.statistics?.likeCount || 0), comments: Number(v.statistics?.commentCount || 0),
        perDay: Math.round(views / days), tags: v.snippet?.tags || [], description: v.snippet?.description || "",
        language: v.snippet?.defaultAudioLanguage || v.snippet?.defaultLanguage || "",
      });
    }
  }
  return out;
}

const rowLine = (r, i) =>
  `${i + 1}. ${fmtNum(r.views)} views (${fmtNum(r.perDay)}/day) · ${fmtNum(r.likes)} likes · ${fmtNum(r.comments)} comments · ${fmtDur(r.secs)} · ${r.published} · ${r.channel}\n   ${r.title}\n   https://www.youtube.com/${r.secs <= 180 ? "shorts/" : "watch?v="}${r.id}`;

async function ytSearch(env, a) {
  const days = a.days === undefined ? 90 : Number(a.days);
  const shortsOnly = a.shorts_only !== false;
  const max = clamp(a.max, 1, 25, 15);
  const data = await yt(env, "search", {
    part: "id", type: "video", q: String(a.query || ""), maxResults: 50,
    order: a.order || "viewCount", relevanceLanguage: a.language || "bn", regionCode: a.region || "IN",
    videoDuration: shortsOnly ? "short" : undefined,
    publishedAfter: days > 0 ? new Date(Date.now() - days * 864e5).toISOString() : undefined,
  });
  const ids = (data.items || []).map((x) => x.id?.videoId).filter(Boolean);
  if (!ids.length) return "No videos found. Try other words, a longer 'days' or shorts_only=false.";
  let rows = await videoRows(env, ids);
  if (shortsOnly) rows = rows.filter((r) => r.secs <= 180);
  if (!a.order || a.order === "viewCount") rows.sort((x, y) => y.views - x.views);
  rows = rows.slice(0, max);
  return `YouTube search "${a.query}" (${shortsOnly ? "Shorts ≤3 min" : "all lengths"}, ${days > 0 ? `last ${days} days` : "any time"}, ${a.region || "IN"}/${a.language || "bn"}) — source: YouTube Data API\n` +
    rows.map(rowLine).join("\n");
}

async function ytVideos(env, a) {
  const ids = [...new Set(String(a.ids || "").split(/[\s,]+/).map(videoId).filter(Boolean))];
  if (!ids.length) throw new Error("No valid video id or URL given.");
  const rows = await videoRows(env, ids);
  if (!rows.length) return "No public videos found for these ids.";
  return rows.map((r, i) => rowLine(r, i) +
    `\n   language: ${r.language || "?"} · tags: ${r.tags.slice(0, 12).join(", ") || "-"}\n   description: ${r.description.replace(/\s+/g, " ").slice(0, 300)}`).join("\n");
}

async function ytChannel(env, a) {
  let c = String(a.channel || "").trim();
  const m = c.match(/(UC[A-Za-z0-9_-]{22})/) || null;
  const h = c.match(/@([A-Za-z0-9._\-ঀ-৿ऀ-ॿ]+)/);
  const params = { part: "snippet,statistics,contentDetails" };
  if (m) params.id = m[1];
  else if (h) params.forHandle = "@" + h[1];
  else params.forHandle = c.startsWith("@") ? c : "@" + c;
  const ch = (await yt(env, "channels", params)).items?.[0];
  if (!ch) throw new Error("Channel not found. Give the UC... id or the exact @handle.");
  const uploads = ch.contentDetails?.relatedPlaylists?.uploads;
  const count = clamp(a.count, 5, 50, 30);
  const pl = await yt(env, "playlistItems", { part: "contentDetails", playlistId: uploads, maxResults: 50 });
  let rows = await videoRows(env, (pl.items || []).map((x) => x.contentDetails?.videoId).filter(Boolean));
  if (a.shorts_only) rows = rows.filter((r) => r.secs <= 180);
  rows = rows.slice(0, count);
  const med = median(rows.map((r) => r.views));
  const st = ch.statistics || {};
  const head = `${ch.snippet?.title} (${ch.id}) · ${st.hiddenSubscriberCount ? "subs hidden" : fmtNum(st.subscriberCount) + " subs"} · ${fmtNum(st.videoCount)} videos · ${fmtNum(st.viewCount)} total views\n` +
    `Latest ${rows.length} uploads${a.shorts_only ? " (Shorts only)" : ""}: median ${fmtNum(med)} views. OUTLIER = at least 3x median (${fmtNum(med * 3)}).`;
  const sorted = [...rows].sort((x, y) => y.views - x.views);
  const outl = sorted.filter((r) => med > 0 && r.views >= 3 * med);
  return head + `\n\nOUTLIERS (${outl.length}):\n` + (outl.map((r, i) => rowLine(r, i) + `  [${(r.views / med).toFixed(1)}x]`).join("\n") || "none") +
    `\n\nAll checked, most viewed first:\n` + sorted.map(rowLine).join("\n");
}

async function ytComments(env, a) {
  const id = videoId(a.video);
  if (!id) throw new Error("No valid video id or URL given.");
  const data = await yt(env, "commentThreads", {
    part: "snippet", videoId: id, maxResults: clamp(a.max, 1, 100, 40), order: a.order === "time" ? "time" : "relevance", textFormat: "plainText",
  });
  const lines = (data.items || []).map((t) => {
    const s = t.snippet?.topLevelComment?.snippet || {};
    return `- (${fmtNum(s.likeCount)} likes, ${t.snippet?.totalReplyCount || 0} replies) ${String(s.textDisplay || "").replace(/\s+/g, " ").slice(0, 300)}`;
  });
  return `Top comments of ${id} (names left out on purpose):\n` + (lines.join("\n") || "no comments");
}

async function ytSuggest(a) {
  const u = new URL("https://suggestqueries.google.com/complete/search");
  u.searchParams.set("client", "firefox");
  u.searchParams.set("ds", "yt");
  u.searchParams.set("hl", a.language || "bn");
  u.searchParams.set("q", String(a.query || ""));
  const r = await fetch(u.toString(), { headers: { "user-agent": "Mozilla/5.0" } });
  if (!r.ok) throw new Error(`Autocomplete error ${r.status}`);
  const buf = await r.arrayBuffer();
  let text = new TextDecoder("utf-8").decode(buf);
  let data;
  try { data = JSON.parse(text); } catch { data = JSON.parse(new TextDecoder("iso-8859-1").decode(buf)); }
  const list = Array.isArray(data?.[1]) ? data[1] : [];
  return `YouTube autocomplete for "${a.query}" (unofficial, free):\n` + (list.map((x) => "- " + (Array.isArray(x) ? x[0] : x)).join("\n") || "no suggestions");
}

async function watchYoutube(env, a) {
  const id = videoId(a.url);
  if (!id) throw new Error("No valid YouTube URL or id given.");
  const data = await gemini(env, a.model || env.VIDEO_MODEL || "gemini-3.5-flash-lite", {
    contents: [{ role: "user", parts: [
      { file_data: { file_uri: `https://www.youtube.com/watch?v=${id}` } },
      { text: String(a.question || DEFAULT_WATCH_PROMPT) },
    ] }],
  });
  const parts = data?.candidates?.[0]?.content?.parts || [];
  return parts.map((p) => p.text || "").join("").trim() || "(Gemini returned no text — the video may be private, age-restricted or blocked)";
}

async function callTool(env, origin, name, args) {
  if (name === "gemini_generate_text") {
    const data = await gemini(env, args.model || env.TEXT_MODEL || "gemini-3.8-flash", {
      contents: [{ role: "user", parts: [{ text: String(args.prompt || "") }] }],
    });
    const parts = data?.candidates?.[0]?.content?.parts || [];
    return parts.map((p) => p.text || "").join("").trim() || "(Gemini returned no text)";
  }
  if (name === "gemini_generate_image") {
    if (!env.IMAGES) throw new Error("KV binding IMAGES is missing in the Worker settings.");
    const data = await gemini(env, args.model || env.IMAGE_MODEL || "gemini-2.5-flash-image", {
      contents: [{ role: "user", parts: [{ text: String(args.prompt || "") }] }],
      generationConfig: { responseModalities: ["IMAGE"] },
    });
    const parts = data?.candidates?.[0]?.content?.parts || [];
    const img = parts.find((p) => p.inlineData || p.inline_data);
    if (!img) throw new Error("Gemini returned no image (the prompt may have been blocked, or this model needs billing).");
    const inline = img.inlineData || img.inline_data;
    const id = crypto.randomUUID();
    await env.IMAGES.put(id, inline.data, { expirationTtl: 172800, metadata: { type: inline.mimeType || inline.mime_type || "image/png" } });
    return `${origin}/img/${String(env.PATH_SECRET || "").trim()}/${id}`;
  }
  if (name === "yt_search") return ytSearch(env, args);
  if (name === "yt_videos") return ytVideos(env, args);
  if (name === "yt_channel") return ytChannel(env, args);
  if (name === "yt_comments") return ytComments(env, args);
  if (name === "yt_suggest") return ytSuggest(args);
  if (name === "gemini_watch_youtube") return watchYoutube(env, args);
  throw new Error(`Unknown tool: ${name}`);
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const parts = url.pathname.split("/").filter(Boolean);
    // Trim stray spaces/newlines that sneak in when the secret is pasted from a phone.
    const secret = String(env.PATH_SECRET || "").trim();

    // Health check (shows only whether settings exist, never their values): /health
    if (request.method === "GET" && parts[0] === "health") {
      return json({
        ok: true,
        path_secret_set: secret.length > 0,
        path_secret_length: secret.length,
        path_secret_raw_length: String(env.PATH_SECRET || "").length,
        gemini_key_set: String(env.GEMINI_API_KEY || "").trim().length > 0,
        images_kv_bound: !!env.IMAGES,
        youtube_key_set: String(env.YOUTUBE_API_KEY || "").trim().length > 0,
      });
    }

    // Image download: /img/<PATH_SECRET>/<id>
    if (request.method === "GET" && parts[0] === "img" && secret && parts[1] === secret && parts[2]) {
      const { value, metadata } = await env.IMAGES.getWithMetadata(parts[2]);
      if (!value) return new Response("not found", { status: 404 });
      const bytes = Uint8Array.from(atob(value), (c) => c.charCodeAt(0));
      return new Response(bytes, { headers: { "content-type": metadata?.type || "image/png" } });
    }

    // MCP endpoint: /mcp/<PATH_SECRET>
    if (parts[0] !== "mcp" || !secret || parts[1] !== secret) {
      return new Response("not found", { status: 404 });
    }
    if (request.method === "GET") return new Response("method not allowed", { status: 405 });
    if (request.method === "DELETE") return new Response(null, { status: 204 });
    if (request.method !== "POST") return new Response("method not allowed", { status: 405 });

    let msg;
    try { msg = await request.json(); } catch { return rpcError(null, -32700, "Parse error"); }
    if (Array.isArray(msg)) return rpcError(null, -32600, "Batch requests are not supported");
    const { id, method, params } = msg;
    if (id === undefined || id === null) return new Response(null, { status: 202 }); // notification

    switch (method) {
      case "initialize":
        return rpcResult(id, {
          protocolVersion: params?.protocolVersion || "2025-06-18",
          capabilities: { tools: {} },
          serverInfo: { name: "gemini-reel-connector", version: "1.1.0" },
        });
      case "ping":
        return rpcResult(id, {});
      case "tools/list":
        return rpcResult(id, { tools: TOOLS });
      case "tools/call":
        try {
          const out = await callTool(env, url.origin, params?.name, params?.arguments || {});
          return toolText(id, out);
        } catch (e) {
          return toolText(id, String(e.message || e), true);
        }
      default:
        return rpcError(id, -32601, `Method not found: ${method}`);
    }
  },
};
