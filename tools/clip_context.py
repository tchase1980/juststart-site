#!/usr/bin/env python3
"""Turn an OpusClip transcript (JSON from opusclip_get_transcript) into readable text.

Usage:
  python3 tools/clip_context.py TRANSCRIPT.json                 -> whole episode, plain text
  python3 tools/clip_context.py TRANSCRIPT.json "clip words" [MINUTES]  -> MINUTES either side of the clip (default 5)
Speaker labels are OpusClip's (speaker_0, speaker_1...). Silences are removed.
"""
import json, re, sys

def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", s.lower().replace("__silence", " "))

def load(path):
    raw = open(path, encoding="utf-8").read()
    start = raw.find("{")
    data = json.loads(raw[start:])
    paras = []
    for p in data.get("paragraphs", []):
        text = p["text"].replace("__silence", "").strip()
        if text:
            paras.append((p["start_ms"], p.get("speaker", "?"), re.sub(r"\s+", " ", text)))
    return paras

def fmt(paras):
    out, last = [], None
    for ms, spk, text in paras:
        m, s = divmod(ms // 1000, 60)
        if spk != last:
            out.append(f"\n[{m:02d}:{s:02d}] {spk}: {text}")
            last = spk
        else:
            out.append(text)
    return " ".join(out).strip()

def main():
    paras = load(sys.argv[1])
    if len(sys.argv) < 3:
        print(fmt(paras)); return
    words = norm(sys.argv[2]).split()
    probe = " ".join(words[: min(12, len(words))])
    best = None
    for i in range(len(paras)):
        window = norm(" ".join(t for _, _, t in paras[i:i + 6]))
        if probe and probe in window:
            best = i; break
    if best is None:  # fall back to best word overlap
        target = set(words)
        scores = [(len(target & set(norm(" ".join(t for _, _, t in paras[i:i + 6])).split())), i) for i in range(len(paras))]
        best = max(scores)[1]
    centre = paras[best][0]
    span = int(float(sys.argv[3]) * 60000) if len(sys.argv) > 3 else 300000
    near = [p for p in paras if centre - span <= p[0] <= centre + span]
    print(f"Clip found near {centre // 60000:02d}:{centre // 1000 % 60:02d}\n")
    print(fmt(near))

if __name__ == "__main__":
    main()
