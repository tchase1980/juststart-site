#!/usr/bin/env python3
"""Merge a per-post view reading into channel-posts.json. See CHANNEL-DATA.md.
Usage: python3 tools/update_channel_posts.py reading.txt [YYYY-MM-DD]
reading.txt: one line per channel, "<key> id=views id=views ..."; key is tt:<handle>, ig:<handle> or yt:<handle>.
YouTube ids carry their publish time: id@YYYY-MM-DDTHH=views. Views may be 1,874 / 31.6k / 1.2M. Empty views are skipped."""
import json, os, re, statistics, sys
from datetime import datetime, timezone
P = "channel-posts.json"
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
def views(t):
    m = re.fullmatch(r"([\d.]+)([KM]?)", t.replace(",", "").upper())
    return round(float(m[1]) * {"": 1, "K": 1e3, "M": 1e6}[m[2]]) if m else None
def iso(sec): return datetime.fromtimestamp(sec, timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
def posted(net, pid, given):
    if given: return given
    if net == "tt": return iso(int(pid) >> 32)
    if net == "ig":
        n = 0
        for c in pid: n = n * 64 + A.index(c)
        return iso(((n >> 23) + 1314220021721) / 1000)
def url(net, handle, pid):
    return {"tt": f"https://www.tiktok.com/@{handle}/video/{pid}", "ig": f"https://www.instagram.com/reel/{pid}/",
            "yt": f"https://www.youtube.com/watch?v={pid}"}[net]
def main():
    day = sys.argv[2] if len(sys.argv) > 2 else datetime.now(timezone.utc).strftime("%Y-%m-%d")
    d = json.load(open(P, encoding="utf-8")) if os.path.exists(P) else {"_note": "Views per post on every channel. See CHANNEL-DATA.md. readings = [date, views].", "channels": {}}
    for line in open(sys.argv[1], encoding="utf-8"):
        parts = line.split()
        if not parts: continue
        key = parts[0]; net, handle = key.split(":", 1)
        ch = d["channels"].setdefault(key, {}); ok = bad = 0
        for item in parts[1:]:
            left, _, v = item.rpartition("="); pid, _, given = left.partition("@"); n = views(v)
            if not pid or n is None: bad += 1; continue
            p = ch.setdefault(pid, {"url": url(net, handle, pid), "posted": posted(net, pid, given), "readings": []})
            p["readings"] = [r for r in p["readings"] if r[0] != day] + [[day, n]]; p["views"] = n; ok += 1
        vs = [p["views"] for p in ch.values()]
        print(f"{key}: {ok} read, {bad} skipped, median {statistics.median(vs) if vs else '-'}")
    d["updated"] = day
    json.dump(d, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
if __name__ == "__main__": main()
