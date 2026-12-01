// Gemini MCP connector for Claude — Cloudflare Worker (no build step).
// Secrets/bindings to set in the Cloudflare dashboard:
//   GEMINI_API_KEY  (Secret)  your Google AI Studio API key
//   PATH_SECRET     (Secret)  a long random word; the connector URL is /mcp/<PATH_SECRET>
//   IMAGES          (KV namespace binding) stores generated images for 2 days
// Optional plain variables: TEXT_MODEL (default gemini-2.5-flash), IMAGE_MODEL (default gemini-2.5-flash-image)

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

async function callTool(env, origin, name, args) {
  if (name === "gemini_generate_text") {
    const data = await gemini(env, args.model || env.TEXT_MODEL || "gemini-2.5-flash", {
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
          serverInfo: { name: "gemini-reel-connector", version: "1.0.0" },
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
