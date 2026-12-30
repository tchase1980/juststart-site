#!/usr/bin/env python3
"""Rebuild the generated parts of the site. Run from the repo root after any content change.

- Injects partials/header.html and partials/footer.html into every page between
  <!-- SITE:HEADER --> ... <!-- /SITE:HEADER --> and <!-- SITE:FOOTER --> ... <!-- /SITE:FOOTER -->
- Builds article cards from articles.json into index.html (latest 5) and articles.html (all)
- Makes missing share images (tools/make_share_images.py) and points each article's preview tags at them
- Adds share buttons (partials/share.html) to article pages at <!-- SITE:SHARE --> markers
- Makes guest pages (guests/) and the two-way "More from" links at the end of each article (tools/build_guests.py)
- Adds the clip video, stills and video structured data to articles (tools/build_media.py)
- Tidies internal links and long titles (tools/seo_finish.py)
- Rebuilds sitemap.xml (lastmod = article date) and news-sitemap.xml (Google News, last 2 days)

articles.json entries need: date, slug, title, guest, category (Football, Founders,
Mental fitness or Fatherhood), summary (one sentence), read_minutes.
Optional: updated (YYYY-MM-DD), in_the_news (short headline shown on the card).
"""
import datetime, html, json, os, re

BASE = "https://juststartpodcast.com"
CATS = ["Football", "Founders", "Mental fitness", "Fatherhood"]
PAGES = ["index.html", "episode-guide.html", "articles.html", "about.html", "partners.html", "partner.html", "ask.html", "privacy.html", "editorial-standards.html", "media-kit.html", "thanks.html"]
SUBDIRS = ("episodes/", "newsletter/", "news/", "guests/", "start/", "guides/", "toolkit/", "for/")

def read(p): return open(p, encoding="utf-8").read()
def write(p, s): open(p, "w", encoding="utf-8").write(s)

def between(s, name, content):
    pat = re.compile(rf"(<!-- {name} -->)(.*?)(<!-- /{name} -->)", re.S)
    if not pat.search(s): return s
    return pat.sub(lambda m: m.group(1) + "\n" + content + "\n" + m.group(3), s)

def slugify(c): return c.lower().replace(" ", "-")

def card(a, root="", lead=False):
    news = f'<span class="news">In the news: {html.escape(a["in_the_news"])}</span>' if a.get("in_the_news") else ""
    d = datetime.date.fromisoformat(a.get("updated") or a["date"]).strftime("%-d %b %Y")
    return (f'<a class="card{" lead" if lead else ""}" href="{root}{a.get("section","episodes")}/{a["slug"]}.html" data-cat="{slugify(a.get("category","Football"))}">'
            f'<span class="cat">{html.escape(a.get("category",""))} · {html.escape(a.get("guest",""))}</span>'
            f'<div><h3>{html.escape(a["title"])}</h3><p>{html.escape(a.get("summary",""))}</p></div>'
            f'<span class="foot">{news}<span>{d}</span><span>· {a.get("read_minutes", 6)} min read</span></span></a>')

def share_tags(s, slug):
    img = f"{BASE}/images/share/{slug}.png"
    if not os.path.exists(f"images/share/{slug}.png"): return s
    s = re.sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{img}">', s)
    s = re.sub(r'\n<meta property="og:image:(width|height|alt)" content="[^"]*">', '', s)
    s = s.replace(f'<meta property="og:image" content="{img}">', f'<meta property="og:image" content="{img}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">', 1)
    s = re.sub(r'<meta name="twitter:card" content="[^"]*">', '<meta name="twitter:card" content="summary_large_image">', s)
    s = re.sub(r'<meta name="twitter:image" content="[^"]*">\n?', '', s)
    s = s.replace('<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{img}">', 1)
    s = s.replace('"image": "https://juststartpodcast.com/logo.jpg",', f'"image": "{img}",', 1)
    return s

def fmt_big(n):
    if n >= 1_000_000: return f"{int(n/100_000)/10:g}M+"
    if n >= 10_000: return f"{int(n/1000):,},000+"
    return f"{n:,}"

def stats_html(full=False):
    if not os.path.exists("stats.json"): return None
    st = json.load(open("stats.json", encoding="utf-8"))
    views = sum(a.get("views", 0) for a in st["accounts"])
    vids = sum(a.get("videos", 0) for a in st["accounts"])
    vids_s = f"{(vids // 50) * 50:,}+" if vids >= 100 else str(vids)
    d = datetime.date.fromisoformat(st["updated"]).strftime("%-d %b %Y")
    cells = [f'<div class="stat stat-wide"><b>{fmt_big(views)}</b><span>Views across Tim and Eleanor\'s channels</span></div>',
             '<div class="stat"><b>6</b><span>Long-form conversations</span></div>']
    cells.append('<div class="stat"><b>Daily</b><span>New articles on juststartpodcast.com</span></div>' if full
                 else '<div class="stat"><b><a href="partners.html">Alloy</a></b><span>Collectors, our launch partner</span></div>')
    note = f'<p class="stat-note">TikTok, Instagram and YouTube. Updated daily, last on {d}.</p>'
    return "\n".join(cells), note

def platforms_html():
    """Views per platform (TikTok, Instagram, YouTube...) for the sponsor pages, from stats.json."""
    if not os.path.exists("stats.json"): return None
    st = json.load(open("stats.json", encoding="utf-8"))
    plat = {}
    for a in st["accounts"]:
        v = plat.setdefault(a["platform"], [0, 0]); v[0] += a.get("views", 0); v[1] += 1
    cells = [f'<div class="plat"><span class="plat-name">{html.escape(k)}</span><b>{fmt_big(v)}</b>'
             f'<span>views · {n} account{"s" if n != 1 else ""}</span></div>'
             for k, (v, n) in sorted(plat.items(), key=lambda kv: -kv[1][0])]
    return "\n".join(cells)

def main():
    try:
        import subprocess, sys
        subprocess.run([sys.executable, "tools/make_share_images.py"], check=True)
    except Exception as e:
        print("Share images not made (articles keep the logo preview):", e)
    import importlib.util
    spec = importlib.util.spec_from_file_location("bn", "tools/build_newsletter.py"); bn = importlib.util.module_from_spec(spec); spec.loader.exec_module(bn)
    issues = bn.main()
    spec2 = importlib.util.spec_from_file_location("bd", "tools/build_dashboard.py"); bd = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(bd)
    if os.path.exists("dashboard/history.json"): bd.build()
    bd.build_experiments()
    nl_form = read("partials/newsletter-form.html").strip()
    data = json.load(open("articles.json", encoding="utf-8"))
    arts = sorted(data["articles"], key=lambda a: (a.get("updated") or a["date"]), reverse=True)
    eps = [a for a in arts if a.get("section", "episodes") == "episodes"]
    latest = ([a for a in eps if a.get("lesson")] + [a for a in eps if not a.get("lesson")])[:5]  # homepage: founder stories first
    # Newsdesk switched to founders, launches and sports tech on 13 Dec 2026; older abuse news stays off the homepage
    fresh_news = [a for a in arts if a.get("section") == "news" and a["date"] >= "2026-12-14"][:3]
    news_html = ("" if not fresh_news else '<section class="section tight">\n  <div class="wrap">\n    <div class="section-head"><div><span class="eyebrow">In the news</span>'
                 '<h2 class="h-lg">Just started: founders, launches and sports tech</h2></div><a class="btn ghost" href="articles.html#news">All news</a></div>\n    <div class="cards">\n'
                 + "\n".join(card(a) for a in fresh_news) + "\n    </div>\n  </div>\n</section>")
    latest_html = "\n".join(card(a, lead=(i == 0)) for i, a in enumerate(latest))
    all_html = "\n".join(card(a) for a in arts)
    header, footer = read("partials/header.html"), read("partials/footer.html")
    share, share_js = read("partials/share.html").strip(), read("partials/share-script.html").strip()
    ga = json.load(open("site.json")).get("ga_measurement_id", "").strip() if os.path.exists("site.json") else ""
    ga_head = read("partials/analytics.html").replace("{{GA_ID}}", ga).strip() if ga else ""
    consent = read("partials/consent.html").strip() if ga else ""
    spec3 = importlib.util.spec_from_file_location("bg", "tools/build_guests.py"); bg = importlib.util.module_from_spec(spec3); spec3.loader.exec_module(bg)
    guests = bg.load()
    spec4 = importlib.util.spec_from_file_location("bm", "tools/build_media.py"); bm = importlib.util.module_from_spec(spec4); spec4.loader.exec_module(bm)
    guest_files = bg.build_pages(arts, card, nl_form)
    spec5 = importlib.util.spec_from_file_location("bs", "tools/build_start.py"); bs = importlib.util.module_from_spec(spec5); spec5.loader.exec_module(bs)
    start_files, guides = bs.build(arts, card, nl_form)
    spec6 = importlib.util.spec_from_file_location("ba", "tools/build_audiences.py"); ba = importlib.util.module_from_spec(spec6); spec6.loader.exec_module(ba)
    start_files += ba.build(bs, arts, card)
    tool_files = ["toolkit/" + f for f in sorted(os.listdir("toolkit")) if f.endswith(".html")] if os.path.isdir("toolkit") else []
    spec7 = importlib.util.spec_from_file_location("sf", "tools/seo_finish.py"); sf = importlib.util.module_from_spec(spec7); spec7.loader.exec_module(sf)
    by_slug = {a["slug"]: a for a in arts}
    files = [p for p in PAGES if os.path.exists(p)] + ["episodes/" + f for f in sorted(os.listdir("episodes")) if f.endswith(".html")] \
        + ["news/" + f for f in sorted(os.listdir("news")) if f.endswith(".html")] \
        + ["newsletter/" + f for f in sorted(os.listdir("newsletter")) if f.endswith(".html")] + guest_files + start_files + tool_files
    for p in files:
        s = read(p)
        root = "../" if p.startswith(SUBDIRS) else ""
        page = p.replace(".html", "")
        h = header.replace("{{root}}", root)
        for k in ["episode-guide", "articles", "about", "partners", "partner", "start", "toolkit", "ask", "stories"]:
            cur = page == k or (k == "articles" and p.startswith(("episodes/", "news/"))) or (k == "start" and p.startswith(("start/", "guides/", "for/"))) \
                or (k == "toolkit" and p.startswith("toolkit/")) or (k == "episode-guide" and p.startswith("guests/"))
            h = h.replace("{{cur:%s}}" % k, ' aria-current="page"' if cur else "")
        s = between(s, "SITE:HEADER", h.strip())
        s = re.sub(r"\n?<!-- SITE:ANALYTICS -->.*?<!-- /SITE:ANALYTICS -->", "", s, flags=re.S)
        s = re.sub(r"\n?<!-- SITE:CONSENT -->.*?<!-- /SITE:CONSENT -->", "", s, flags=re.S)
        if ga:
            s = s.replace("</head>", "<!-- SITE:ANALYTICS -->\n" + ga_head + "\n<!-- /SITE:ANALYTICS -->\n</head>", 1)
            s = s.replace("</body>", "<!-- SITE:CONSENT -->\n" + consent.replace("{{root}}", root) + "\n<!-- /SITE:CONSENT -->\n</body>", 1)
        s = between(s, "SITE:FOOTER", footer.replace("{{root}}", root).strip())
        if p.startswith(("episodes/", "news/")) or (p.startswith("guides/") and not p.endswith("index.html")):
            s = share_tags(s, os.path.basename(p)[:-5])
            s = between(s, "SITE:SHARE", share)
            s = between(s, "SITE:SHARESCRIPT", share_js)
            art = by_slug.get(os.path.basename(p)[:-5])
            if art and p.startswith("episodes/"): s = bm.apply(bg.apply_related(s, art, arts, guests), art)
        if p == "index.html": s = between(bs.home_blocks(between(s, "ARTICLES:LATEST", latest_html), guides), "NEWS:SECTION", news_html)
        if p == "index.html": s = between(s, "NEWSLETTER:FORM", nl_form.replace("{{id}}", "home"))
        if p in ("index.html", "start/index.html"): s = between(s, "AUDIENCES:TILES", ba.home_tiles("" if p == "index.html" else "../"))
        if p == "articles.html": s = between(s, "ARTICLES:ALL", all_html)
        if p in ("index.html", "partner.html", "media-kit.html") and stats_html():
            cells, note = stats_html(full=(p != "index.html"))
            s = between(s, "STATS:REACH", cells)
            s = between(s, "STATS:NOTE", note)
            if p != "index.html": s = between(s, "STATS:PLATFORMS", platforms_html())
        write(p, sf.apply(p, s))
    today = datetime.date.today().isoformat()
    urls = [BASE + "/"] + [f"{BASE}/{p[:-5]}" for p in PAGES[1:-1] if os.path.exists(p)] + [f"{BASE}/{a.get('section','episodes')}/{a['slug']}" for a in arts] \
        + [f"{BASE}/{f[:-5].replace('/index', '/')}" for f in guest_files] + [f"{BASE}/newsletter/"] + [f"{BASE}/newsletter/{i['date']}" for i in issues] \
        + [f"{BASE}/{f[:-5]}".replace("/index", "/") for f in start_files + tool_files]
    art_mod = {f"{BASE}/{a.get('section','episodes')}/{a['slug']}": (a.get("updated") or a["date"]) for a in arts}
    art_mod.update({f"{BASE}/guides/{g['slug']}": (g.get("updated") or g["date"]) for g in guides})
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc><lastmod>{art_mod.get(u, today)}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    # Google News sitemap: news articles from the last 2 days (Google only reads those)
    cutoff = (datetime.date.today() - datetime.timedelta(days=2)).isoformat()
    news = [a for a in arts if a.get("section") == "news" and a["date"] >= cutoff]
    write("news-sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n'
          + "".join(f"  <url><loc>{BASE}/news/{a['slug']}</loc><news:news><news:publication><news:name>Just Start Podcast</news:name><news:language>en</news:language></news:publication>"
                    f"<news:publication_date>{a.get('published') or a['date']}</news:publication_date><news:title>{html.escape(a['title'])}</news:title></news:news></url>\n" for a in news)
          + "</urlset>\n")
    print(f"Built {len(files)} pages, {len(arts)} article cards, {len(urls)} sitemap URLs")

if __name__ == "__main__":
    main()
