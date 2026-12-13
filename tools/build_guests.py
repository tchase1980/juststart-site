"""Guest pages and two-way related links. Called by build_site.py.

- guests/<slug>.html for every guest in guests.json who has at least one article
- guests/index.html listing them
- the <!-- SITE:RELATED --> block at the end of every episode article:
  every other article by the same guest (newest first), a link to the guest page,
  then two articles from other guests (same category first), so links run both ways
"""
import html, json, os, re

BASE = "https://juststartpodcast.com"

def load():
    if not os.path.exists("guests.json"): return {}
    return {g["name"]: g for g in json.load(open("guests.json", encoding="utf-8"))["guests"]}

def href(a, root="../"):
    return f'{root}{a.get("section", "episodes")}/{a["slug"]}.html'

def link(a, label=None):
    return (f'    <a href="{href(a)}"><span>{html.escape(label or a.get("category", ""))}</span>'
            f'<strong>{html.escape(a["title"])}</strong></a>')

def related_html(art, arts, guests):
    g = guests.get(art.get("guest"))
    same = [a for a in arts if a.get("guest") == art.get("guest") and a["slug"] != art["slug"]]
    out = ['  <div class="related">']
    if g:
        out.append(f'    <h2>More from {html.escape(g["name"])}</h2>')
        out += [link(a) for a in same[:4]]
        n = len(same) + 1
        out.append(f'    <a href="../guests/{g["slug"]}.html"><span>Guest page</span>'
                   f'<strong>All {n} {"story" if n == 1 else "stories"} with {html.escape(g["name"])}, and the full episode</strong></a>')
    others = [a for a in arts if a.get("guest") != art.get("guest") and a.get("section", "episodes") == "episodes"]
    others.sort(key=lambda a: (a.get("category") != art.get("category"), -int((a.get("updated") or a["date"]).replace("-", ""))))
    picked, seen = [], set()
    for a in others:  # one per guest, so the links spread across the archive
        if a.get("guest") in seen: continue
        picked.append(a); seen.add(a.get("guest"))
        if len(picked) == 2: break
    if picked:
        out.append('    <h2>More from Just Start</h2>')
        out += [link(a, f'{a.get("category", "")} · {a.get("guest", "")}') for a in picked]
    out.append('  </div>')
    return "\n".join(out)

def apply_related(s, art, arts, guests):
    if "<!-- SITE:RELATED -->" not in s:
        s, n = re.subn(r'  <div class="related">.*?</div>', '<!-- SITE:RELATED -->\n<!-- /SITE:RELATED -->', s, count=1, flags=re.S)
        if not n: return s
    block = related_html(art, arts, guests)
    return re.sub(r"(<!-- SITE:RELATED -->).*?(<!-- /SITE:RELATED -->)", lambda m: m.group(1) + "\n" + block + "\n" + m.group(2), s, flags=re.S)

HEAD = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://juststartpodcast.com/logo.jpg">
<link rel="icon" href="../favicon.png" type="image/png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&family=Oswald:wght@500;600;700&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<!-- SITE:HEADER -->
<!-- /SITE:HEADER -->

<main id="main">
<section class="hero on-dark">
  <div class="wrap" style="grid-template-columns:1fr; padding-top:56px; padding-bottom:56px;">
    <div class="hero-copy">
      <span class="eyebrow">{eyebrow}</span>
      <h1 class="h-xl">{h1}</h1>
      <p class="lede">{lede}</p>
{buttons}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
{body}
  </div>
</section>
</main>

<!-- SITE:FOOTER -->
<!-- /SITE:FOOTER -->
</body>
</html>
"""

def transcript(g):
    """Full-episode transcript, shown once the episode is public on YouTube (guests.json "youtube_id")."""
    p = f"transcripts/{g['slug']}.json"
    if not g.get("youtube_id") or not os.path.exists(p): return None, 0
    names = {"speaker_0": "Tim Chase", "speaker_1": g["name"]}
    blocks, cur, mark, words = [], None, -1, 0
    for ms, spk, text in json.load(open(p, encoding="utf-8"))["paragraphs"]:
        if spk == "?" and cur: spk = cur[0]
        five = ms // 300000
        if five > mark:
            if cur: blocks.append(cur); cur = None
            mark = five
            blocks.append(("mark", f"{five * 5:02d}:00"))
        if cur and cur[0] == spk: cur[1].append(text)
        else:
            if cur: blocks.append(cur)
            cur = [spk, [text]]
        words += len(text.split())
    if cur: blocks.append(cur)
    out = []
    for b in blocks:
        if b[0] == "mark":
            out.append(f'      <p class="t-mark" id="t-{b[1][:2]}">{b[1]}</p>')
        else:
            out.append(f'      <p><b>{html.escape(names.get(b[0], "Speaker"))}:</b> {html.escape(" ".join(b[1]))}</p>')
    return "\n".join(out), words

def guest_page(g, mine, card, nl_form=""):
    url = f"{BASE}/guests/{g['slug']}"
    n = len(mine)
    tx, tx_words = transcript(g)
    yt = g.get("youtube_id")
    if tx:
        desc = f"{g['name']}, {g['role'][0].lower() + g['role'][1:]}, on the Just Start Podcast with Tim Chase: watch the full episode and read the full transcript."
    elif n:
        desc = f"{g['name']}, {g['role'][0].lower() + g['role'][1:]}, on the Just Start Podcast: {n} {'story' if n == 1 else 'stories'} from the conversation, told in full, plus the full episode."
    else:
        desc = f"{g['name']}, {g['role'][0].lower() + g['role'][1:]}, on the Just Start Podcast with Tim Chase."
    parts = [{"@type": "Article", "headline": a["title"], "url": f"{BASE}/{a.get('section','episodes')}/{a['slug']}"} for a in mine]
    if yt:
        ep = {"@type": "PodcastEpisode", "name": g.get("episode_title", g["name"]), "url": url,
              "partOfSeries": {"@type": "PodcastSeries", "name": "Just Start Podcast", "url": BASE + "/"},
              "actor": [{"@type": "Person", "name": "Tim Chase"}, {"@type": "Person", "name": g["name"]}],
              "associatedMedia": {"@type": "MediaObject", "embedUrl": f"https://www.youtube.com/embed/{yt}", "contentUrl": f"https://www.youtube.com/watch?v={yt}"}}
        if tx: ep["transcript"] = f"Full transcript, about {tx_words:,} words, on this page"
        parts.insert(0, ep)
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "url": url, "name": f"{g['name']} on the Just Start Podcast",
          "mainEntity": {"@type": "Person", "name": g["name"], "description": g["role"]},
          "hasPart": parts,
          "isPartOf": {"@type": "WebSite", "name": "Just Start Podcast", "url": BASE + "/"}}
    buttons = (f'      <p style="display:flex;gap:12px;flex-wrap:wrap;margin-top:20px">'
               f'<a class="btn flame" href="{html.escape(g["episode_url"])}">{html.escape(g["episode_label"])} ↗</a>'
               f'<a class="btn ghost" href="../episode-guide.html#{g["guide_anchor"]}">Episode guide</a></p>')
    body = ""
    if yt:
        body += (f'    <h2 class="h-lg" style="margin-top:0">Watch the full episode</h2>\n'
                 f'    <div class="ep-video"><iframe src="https://www.youtube-nocookie.com/embed/{yt}" title="{html.escape(g.get("episode_title", g["name"]))}" loading="lazy" '
                 f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div>\n')
    if mine:
        body += (f'    <h2 class="h-lg">Every story with {html.escape(g["name"])}</h2>\n'
                 f'    <div class="cards">\n' + "\n".join(card(a, root="../") for a in mine) + '\n    </div>\n')
    if nl_form:
        body += ('    <div class="ep-nl"><h2 class="h-md">Get The Fan Line every Friday</h2><p>New founders and launches, the sports tech worth knowing, new episodes and one lesson to use, in one short email.</p>\n'
                 + nl_form.replace("{{id}}", g["slug"]) + '\n    </div>\n')
    if tx:
        mins = sorted({m for m in re.findall(r'id="t-(\d\d)"', tx)})
        jump = " · ".join(f'<a href="#t-{m}">{m}:00</a>' for m in mins)
        body += (f'    <h2 class="h-lg" id="transcript">Full transcript: {html.escape(g["name"])} on Just Start</h2>\n'
                 f'    <p class="t-note">About {tx_words:,} words. Speaker labels and wording are automatic and may not be exact; times follow the original recording. Jump to: {jump}</p>\n'
                 f'    <details class="transcript" id="transcript-body"><summary>Read the full transcript</summary>\n{tx}\n    </details>\n'
                 '    <script>(function(){var d=document.getElementById("transcript-body");function go(){var h=location.hash;if(h.indexOf("#t-")===0){d.open=true;var e=document.getElementById(h.slice(1));if(e)e.scrollIntoView();}}'
                 'window.addEventListener("hashchange",go);go();})();</script>\n')
    body += f'    <p class="lede" style="margin-top:32px"><a href="index.html">All Just Start guests</a> · <a href="../articles.html">All articles</a> · <a href="../episode-guide.html">Episode guide</a></p>'
    title = f"{g['name']} podcast interview: full episode and transcript | Just Start" if tx else f"{g['name']}: every Just Start story | Just Start Podcast"
    return HEAD.format(title=html.escape(title), desc=html.escape(desc), url=url,
                       ld=json.dumps(ld, ensure_ascii=False, indent=2), eyebrow=html.escape(g["role"]), h1=html.escape(g["name"]),
                       lede=html.escape(g["bio"]), buttons=buttons, body=body)

def index_page(rows):
    url = f"{BASE}/guests/"
    desc = "Every guest on the Just Start Podcast, with the stories from each conversation told in full."
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "url": url, "name": "Just Start Podcast guests",
          "hasPart": [{"@type": "ProfilePage", "name": g["name"], "url": f"{BASE}/guests/{g['slug']}"} for g, _ in rows]}
    items = "\n".join(
        f'<a class="card" href="{g["slug"]}.html"><span class="cat">{html.escape(g["role"])}</span>'
        f'<div><h3>{html.escape(g["name"])}</h3><p>{html.escape(g["bio"])}</p></div>'
        f'<span class="foot"><span>{(str(len(m)) + (" story" if len(m) == 1 else " stories")) if m else "Full episode"}{" · transcript" if g.get("youtube_id") and os.path.exists("transcripts/" + g["slug"] + ".json") else ""}</span></span></a>' for g, m in rows)
    return HEAD.format(title="Guests | Just Start Podcast", desc=desc, url=url, ld=json.dumps(ld, ensure_ascii=False, indent=2),
                       eyebrow="Guests", h1="The people we talk to", lede="Every Just Start guest, with each story from the conversation told in full.",
                       buttons="", body=f'    <div class="cards">\n{items}\n    </div>')

def build_pages(arts, card, nl_form=""):
    """Write guest pages. Returns the list of written file paths."""
    guests = load()
    os.makedirs("guests", exist_ok=True)
    rows, files = [], []
    for g in guests.values():
        mine = [a for a in arts if a.get("guest") == g["name"]]
        if not mine and not g.get("youtube_id"): continue
        p = f"guests/{g['slug']}.html"
        open(p, "w", encoding="utf-8").write(guest_page(g, mine, card, nl_form)); files.append(p); rows.append((g, mine))
    open("guests/index.html", "w", encoding="utf-8").write(index_page(rows)); files.insert(0, "guests/index.html")
    return files
