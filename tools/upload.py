#!/usr/bin/env python3
"""Upload one approved Short. Called only by .github/workflows/publish.yml.
Refuses unless APPROVED_SHA matches the start of the sha256 of the exact video file, so an approval can never cover another cut."""
import hashlib, json, os, pathlib, sys
video, meta = pathlib.Path(sys.argv[1]), json.load(open(sys.argv[2])); sha = hashlib.sha256(video.read_bytes()).hexdigest(); ok = os.environ.get("APPROVED_SHA", "").strip().lower()
if len(ok) < 12 or not sha.startswith(ok): sys.exit(f"BLOCKED: this file is {sha[:12]}, the approval was for {ok or 'nothing'}. Nothing was uploaded.")
if "--check" in sys.argv: print("approval matches", sha[:12]); sys.exit()
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
yt = build("youtube", "v3", cache_discovery=False, credentials=Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"], token_uri="https://oauth2.googleapis.com/token", scopes=["https://www.googleapis.com/auth/youtube.upload"]))
body = {"snippet": {"title": meta["title"][:100], "description": meta.get("description", ""), "tags": meta.get("tags", []), "categoryId": str(meta.get("category", "24"))},
        "status": {"privacyStatus": os.environ.get("PRIVACY") or "private", "selfDeclaredMadeForKids": bool(meta.get("made_for_kids", False)), "containsSyntheticMedia": bool(meta.get("synthetic", True))}}
req = yt.videos().insert(part="snippet,status", body=body, media_body=MediaFileUpload(str(video), mimetype="video/mp4", chunksize=8 << 20, resumable=True)); r = None
while r is None: _, r = req.next_chunk()
print("uploaded:", f"https://youtube.com/shorts/{r['id']}", "as", r.get("status", {}).get("privacyStatus"))
