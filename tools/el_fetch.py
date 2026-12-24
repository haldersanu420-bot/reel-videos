#!/usr/bin/env python3
"""Turn a saved ElevenLabs creative_get_flow_run_status result (JSON file, _save_result_to_file: true) into l0.mp3 + l0.json …, music.mp3 and sfx.
Usage: python3 tools/el_fetch.py <result.json> <work folder> [sfx names in order, e.g. splash slide water]
Speech lines are numbered in the order of session_ids, so pass the ids in script order."""
import json, os, subprocess, sys
d = json.load(open(sys.argv[1])); W = sys.argv[2]; names = sys.argv[3:]; os.makedirs(W, exist_ok=True)
med = {m["generation_id"]: m for m in d["media"]}; n = k = 0
for g in d["generations"]:
    m = med.get(g["id"])
    if not m: sys.exit(f"not finished: {g['prompt'][:60]}")
    kind = "music" if "music" in m["model_id"] else "sfx" if "sound" in m["model_id"] else "voice"
    f = "music.mp3" if kind == "music" else (names[k] if k < len(names) else f"sfx{k}") + ".mp3" if kind == "sfx" else f"l{n}.mp3"
    subprocess.run(["curl", "-sSfL", "--max-time", "60", "-o", os.path.join(W, f), m["url"]], check=True)
    if kind == "voice":
        ws, tag = [], False
        for x in m["words"]:
            tag = tag or x["text"].startswith("[")
            if not tag: ws.append({q: x[q] for q in ("text", "start", "end")})
            if x["text"].endswith("]"): tag = False
        json.dump(ws, open(os.path.join(W, f"l{n}.json"), "w"), ensure_ascii=False); n += 1
    elif kind == "sfx": k += 1
    print(f, g.get("duration_secs"), g["prompt"][:50])
