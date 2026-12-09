#!/usr/bin/env python3
"""Run by .github/workflows/clip-media.yml (GitHub Actions), not locally: the workspace can't reach the clip CDN.

media/queue.json: {"queue": [{"slug": "<article slug>", "url": "<OpusClip export_url>"}, ...]}
For each entry writes media/<slug>/clip.mp4 (720px wide, H.264, fast start), poster.jpg,
still-1.jpg and still-2.jpg (square crops from the top, clear of burned-in captions, at about 35% and 70% of the clip) and meta.json,
then removes the entry from the queue. Optional per entry: "stills": [seconds, seconds], "poster": seconds.
"""
import json, os, subprocess, urllib.request

Q = "media/queue.json"
q = json.load(open(Q)) if os.path.exists(Q) else {"queue": []}
left, done = [], []

def ff(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)

for e in q.get("queue", []):
    slug, d = e["slug"], f"media/{e['slug']}"
    try:
        os.makedirs(d, exist_ok=True)
        src = f"/tmp/{slug}.mp4"
        req = urllib.request.Request(e["url"], headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(src, "wb") as f: f.write(r.read())
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
        ff("-i", src, "-vf", "scale=720:-2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "27", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", f"{d}/clip.mp4")
        w, h = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", f"{d}/clip.mp4"], capture_output=True, text=True).stdout.strip().split(",")
        ff("-ss", str(e.get("poster", min(1.5, dur / 4))), "-i", src, "-frames:v", "1", "-vf", "scale=720:-2", "-q:v", "4", f"{d}/poster.jpg")
        for i, t in enumerate(e.get("stills", [dur * 0.35, dur * 0.7]), 1):
            ff("-ss", f"{t:.2f}", "-i", src, "-frames:v", "1", "-vf", "scale=720:-2,crop=iw:iw:0:ih*0.03", "-q:v", "4", f"{d}/still-{i}.jpg")
        json.dump({"duration": round(dur, 1), "width": int(w), "height": int(h)}, open(f"{d}/meta.json", "w"))
        done.append(slug)
    except Exception as ex:
        print("FAILED", slug, ex); left.append(e)
json.dump({"queue": left}, open(Q, "w"), indent=2)
open("/tmp/media-done.txt", "w").write(", ".join(done) or "none")
print("done:", done, "left:", [e["slug"] for e in left])
