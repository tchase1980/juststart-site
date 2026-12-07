#!/usr/bin/env python3
"""Rebuild the generated parts of the site. Run from the repo root after any content change.

- Injects partials/header.html and partials/footer.html into every page between
  <!-- SITE:HEADER --> ... <!-- /SITE:HEADER --> and <!-- SITE:FOOTER --> ... <!-- /SITE:FOOTER -->
- Builds article cards from articles.json into index.html (latest 5) and articles.html (all)
- Adds share buttons (partials/share.html) to article pages at <!-- SITE:SHARE --> markers
- Rebuilds sitemap.xml

articles.json entries need: date, slug, title, guest, category (Football, Founders,
Mental fitness or Fatherhood), summary (one sentence), read_minutes.
Optional: updated (YYYY-MM-DD), in_the_news (short headline shown on the card).
"""
import datetime, html, json, os, re

BASE = "https://juststartpodcast.com"
CATS = ["Football", "Founders", "Mental fitness", "Fatherhood"]
PAGES = ["index.html", "episode-guide.html", "articles.html", "about.html", "partner.html", "thanks.html"]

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
    return (f'<a class="card{" lead" if lead else ""}" href="{root}episodes/{a["slug"]}.html" data-cat="{slugify(a.get("category","Football"))}">'
            f'<span class="cat">{html.escape(a.get("category",""))} · {html.escape(a.get("guest",""))}</span>'
            f'<div><h3>{html.escape(a["title"])}</h3><p>{html.escape(a.get("summary",""))}</p></div>'
            f'<span class="foot">{news}<span>{d}</span><span>· {a.get("read_minutes", 6)} min read</span></span></a>')

def main():
    data = json.load(open("articles.json", encoding="utf-8"))
    arts = sorted(data["articles"], key=lambda a: (a.get("updated") or a["date"]), reverse=True)
    latest = arts[:5]
    latest_html = "\n".join(card(a, lead=(i == 0)) for i, a in enumerate(latest))
    all_html = "\n".join(card(a) for a in arts)
    header, footer = read("partials/header.html"), read("partials/footer.html")
    share, share_js = read("partials/share.html").strip(), read("partials/share-script.html").strip()
    files = [p for p in PAGES if os.path.exists(p)] + ["episodes/" + f for f in sorted(os.listdir("episodes")) if f.endswith(".html")]
    for p in files:
        s = read(p)
        root = "../" if p.startswith("episodes/") else ""
        page = p.replace(".html", "")
        h = header.replace("{{root}}", root)
        for k in ["episode-guide", "articles", "about", "partner"]:
            cur = page == k or (k == "articles" and p.startswith("episodes/"))
            h = h.replace("{{cur:%s}}" % k, ' aria-current="page"' if cur else "")
        s = between(s, "SITE:HEADER", h.strip())
        s = between(s, "SITE:FOOTER", footer.replace("{{root}}", root).strip())
        if p.startswith("episodes/"):
            s = between(s, "SITE:SHARE", share)
            s = between(s, "SITE:SHARESCRIPT", share_js)
        if p == "index.html": s = between(s, "ARTICLES:LATEST", latest_html)
        if p == "articles.html": s = between(s, "ARTICLES:ALL", all_html)
        write(p, s)
    today = datetime.date.today().isoformat()
    urls = [BASE + "/"] + [f"{BASE}/{p[:-5]}" for p in PAGES[1:-1] if os.path.exists(p)] + [f"{BASE}/episodes/{a['slug']}" for a in arts]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    print(f"Built {len(files)} pages, {len(arts)} article cards, {len(urls)} sitemap URLs")

if __name__ == "__main__":
    main()
