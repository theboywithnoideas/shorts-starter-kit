#!/usr/bin/env python3
"""Search fish.audio for voices and make a short sample of the top hits. Runs in GitHub Actions (workflow: voice).
    NAMES="narrator,story" python3 tools/fish_find.py      -> out/voice/found.json and out/voice/<name>_<n>_<id>.mp3"""
import json, os, pathlib, urllib.error, urllib.parse, urllib.request
OUT = pathlib.Path("out/voice"); OUT.mkdir(parents=True, exist_ok=True)
H = {"Authorization": f"Bearer {os.environ['FISH_API_KEY']}"}; MODEL = os.environ.get("FISH_MODEL") or "s3-pro-free"
TEXT = os.environ.get("TEXT") or "Wait. That can't be right. It was here the whole time!"
found = {}
for name in [n.strip() for n in os.environ["NAMES"].split(",") if n.strip()]:
    q = "https://api.fish.audio/model?" + urllib.parse.urlencode({"title": name, "page_size": 10, "sort_by": "score"})
    items = json.load(urllib.request.urlopen(urllib.request.Request(q, headers=H), timeout=60)).get("items", [])
    found[name] = [{k: m.get(k) for k in ("_id", "title", "like_count", "tags", "languages", "description")} for m in items]
    safe = "".join(c if c.isalnum() else "-" for c in name)
    for i, m in enumerate(items[:3]):
        body = json.dumps({"text": TEXT, "reference_id": m["_id"], "format": "mp3"}).encode()
        try:
            r = urllib.request.urlopen(urllib.request.Request("https://api.fish.audio/v1/tts", data=body, headers={**H, "Content-Type": "application/json", "model": MODEL}), timeout=120)
            (OUT / f"{safe}_{i}_{m['_id'][:8]}.mp3").write_bytes(r.read()); print("ok", name, m["_id"], m.get("title"))
        except urllib.error.HTTPError as e: print("HTTP", e.code, e.read()[:200])
(OUT / "found.json").write_text(json.dumps(found, indent=1))
