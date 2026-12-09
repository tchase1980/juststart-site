"""Clip embeds and stills in episode articles. Called by build_site.py.

For episodes/<slug>.html:
- media/<slug>/meta.json present (clip.mp4, poster.jpg, still-1.jpg, still-2.jpg made from the OpusClip clip):
  a self-hosted video straight after "Key takeaways", the two stills before the 3rd and 6th h2,
  and a VideoObject in the page's JSON-LD (so Google can show a video result).
- otherwise, if the articles.json entry has "youtube_id" (and optional "youtube_start" in seconds):
  a click-to-play YouTube embed (nothing loads from YouTube until the reader taps play) and a VideoObject.
Everything sits between <!-- SITE:CLIP -->, <!-- SITE:STILL1 --> and <!-- SITE:STILL2 --> markers, so rebuilding is safe.
"""
import datetime, html, json, os, re

BASE = "https://juststartpodcast.com"

def _strip(s):
    return re.sub(r"\n?<!-- SITE:(CLIP|STILL\d) -->.*?<!-- /SITE:\1 -->", "", s, flags=re.S)

def _wrap(name, inner): return f"\n<!-- SITE:{name} -->\n{inner}\n<!-- /SITE:{name} -->"

def _iso_dur(sec): sec = int(round(sec)); return f"PT{sec // 60}M{sec % 60}S" if sec >= 60 else f"PT{sec}S"

def _video_ld(s, obj):
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
    if not m: return s
    try: d = json.loads(m.group(2))
    except ValueError: return s
    g = d.setdefault("@graph", [])
    g[:] = [x for x in g if x.get("@type") != "VideoObject"] + [obj]
    return s[:m.start(2)] + "\n" + json.dumps(d, ensure_ascii=False, indent=2) + "\n" + s[m.end(2):]

def apply(s, art):
    slug, guest = art["slug"], art.get("guest", "")
    s = _strip(s)
    d, meta = f"media/{slug}", f"media/{slug}/meta.json"
    url = f"{BASE}/episodes/{slug}"
    date = art.get("updated") or art["date"]
    name = f'{guest} on the Just Start Podcast: {art["title"].split(": ", 1)[-1]}'
    if os.path.exists(meta):
        m = json.load(open(meta))
        clip = (f'<figure class="clip">\n  <video controls playsinline preload="none" poster="../{d}/poster.jpg" width="{m["width"]}" height="{m["height"]}">'
                f'<source src="../{d}/clip.mp4" type="video/mp4"></video>\n'
                f'  <figcaption>{html.escape(guest)} on the Just Start Podcast</figcaption>\n</figure>')
        obj = {"@type": "VideoObject", "@id": url + "#video", "name": name, "description": art.get("summary", ""),
               "thumbnailUrl": f"{BASE}/{d}/poster.jpg", "contentUrl": f"{BASE}/{d}/clip.mp4", "uploadDate": date,
               "duration": _iso_dur(m["duration"]), "publisher": {"@type": "Organization", "name": "Just Start Podcast", "logo": {"@type": "ImageObject", "url": BASE + "/logo.jpg"}}}
        stills = [f"{d}/still-{i}.jpg" for i in (1, 2) if os.path.exists(f"{d}/still-{i}.jpg")]
    elif art.get("youtube_id"):
        yid, start = art["youtube_id"], int(art.get("youtube_start", 0))
        thumb = f"https://i.ytimg.com/vi/{yid}/hqdefault.jpg"
        src = f"https://www.youtube-nocookie.com/embed/{yid}?autoplay=1&rel=0" + (f"&start={start}" if start else "")
        clip = (f'<figure class="clip wide">\n  <button type="button" class="yt" data-src="{html.escape(src)}" aria-label="Play the episode with {html.escape(guest)}">'
                f'<img src="{thumb}" alt="{html.escape(guest)} on the Just Start Podcast" width="480" height="360" loading="lazy"><span class="play" aria-hidden="true"></span></button>\n'
                f'  <figcaption>Watch {html.escape(guest)} on the Just Start Podcast</figcaption>\n</figure>\n'
                '<script>document.querySelectorAll(".clip .yt").forEach(function(b){b.addEventListener("click",function(){var f=document.createElement("iframe");'
                'f.src=b.dataset.src;f.allow="autoplay; encrypted-media; picture-in-picture";f.allowFullscreen=true;f.title=b.getAttribute("aria-label");b.replaceWith(f);});});</script>')
        obj = {"@type": "VideoObject", "@id": url + "#video", "name": name, "description": art.get("summary", ""),
               "thumbnailUrl": thumb, "embedUrl": f"https://www.youtube.com/embed/{yid}", "uploadDate": date}
        stills = []
    else:
        return s
    s = s.replace("</aside>", "</aside>" + _wrap("CLIP", clip), 1) if '<aside class="takeaways"' in s else s
    body_start = s.find('<article class="prose">')
    h2s = [m.start() for m in re.finditer(r"\n    <h2>", s) if m.start() > body_start]
    for (n, path), at in reversed(list(zip(enumerate(stills, 1), [2, 5]))):
        if at < len(h2s):
            fig = f'<figure class="still"><img src="../{path}" alt="{html.escape(guest)} talking to Tim Chase on the Just Start Podcast" width="720" height="720" loading="lazy"></figure>'
            s = s[:h2s[at]] + _wrap(f"STILL{n}", fig) + s[h2s[at]:]
    return _video_ld(s, obj)
