#!/usr/bin/env python3
"""Make 1200x630 share images (for WhatsApp, LinkedIn, Facebook, X previews) for each article.

Usage (from the repo root):
  python3 tools/make_share_images.py            -> make images that don't exist yet
  python3 tools/make_share_images.py --force    -> remake all
Output: images/share/<slug>.png. If images/guests/<guest-slug>.jpg exists (guest-slug = guest name,
lowercase, hyphens, accents removed), the guest photo is shown on the right.
Needs Playwright with a Chromium or Chrome browser. tools/build_site.py points each article's
preview tags at its image once the file exists.
"""
import base64, html, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()

def page(a):
    f = lambda n: data_uri(os.path.join(ROOT, "tools/fonts", n), "font/woff2")
    logo = data_uri(os.path.join(ROOT, "logo.jpg"), "image/jpeg")
    photo_path = os.path.join(ROOT, "images/guests", slug(a.get("guest", "")) + ".jpg")
    photo = data_uri(photo_path, "image/jpeg") if os.path.exists(photo_path) else None
    width = "700px" if photo else "1000px"
    photo_html = f'<div class="photo" style="background-image:url({photo})"></div>' if photo else ""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: N; src: url({f('newsreader-latin-600-normal.woff2')}); font-weight: 600; }}
@font-face {{ font-family: O; src: url({f('oswald-latin-600-normal.woff2')}); font-weight: 600; }}
@font-face {{ font-family: B; src: url({f('barlow-latin-500-normal.woff2')}); font-weight: 500; }}
@font-face {{ font-family: B; src: url({f('barlow-latin-600-normal.woff2')}); font-weight: 600; }}
* {{ margin: 0; box-sizing: border-box; }}
body {{ width: 1200px; height: 630px; background: #1b2a47; color: #f2efe3; font-family: B; position: relative; overflow: hidden; }}
.glow {{ position: absolute; right: -160px; top: -200px; width: 640px; height: 640px; border-radius: 50%; background: radial-gradient(closest-side, rgba(232,52,94,.35), transparent); }}
.bar {{ position: absolute; left: 0; top: 0; bottom: 0; width: 14px; background: linear-gradient(180deg,#f7b24b,#ee5a4a 50%,#e3166b); }}
.photo {{ position: absolute; right: 0; top: 0; bottom: 0; width: 430px; background-size: cover; background-position: center; }}
.photo::before {{ content: ""; position: absolute; inset: 0; background: linear-gradient(90deg,#1b2a47 0%, rgba(27,42,71,0) 40%); }}
.wrap {{ position: absolute; left: 76px; top: 56px; bottom: 56px; width: {width}; display: flex; flex-direction: column; }}
.brand {{ display: flex; align-items: center; gap: 16px; }}
.brand img {{ width: 60px; height: 60px; border-radius: 10px; }}
.brand span {{ font-family: O; font-size: 30px; letter-spacing: .06em; text-transform: uppercase; }}
.eyebrow {{ margin-top: 44px; font-family: O; font-size: 22px; letter-spacing: .14em; text-transform: uppercase; color: #f7b24b; }}
h1 {{ margin-top: 16px; font-family: N; font-weight: 600; line-height: 1.08; letter-spacing: -.01em; }}
.foot {{ margin-top: auto; display: flex; justify-content: space-between; align-items: center; font-size: 24px; font-weight: 600; color: rgba(242,239,227,.8); }}
.cta {{ background: #e8345e; color: #fff; padding: 12px 22px; border-radius: 999px; }}
</style></head><body>
<div class="glow"></div><div class="bar"></div>{photo_html}
<div class="wrap">
  <div class="brand"><img src="{logo}"><span>Just Start Podcast</span></div>
  <div class="eyebrow">{html.escape(a.get('category',''))} · {html.escape(a.get('guest',''))}</div>
  <h1 id="h">{html.escape(a['title'])}</h1>
  <div class="foot"><span>juststartpodcast.com</span><span class="cta">{html.escape(a.get('cta', 'Read the story →'))}</span></div>
</div></body></html>"""

def main():
    from playwright.sync_api import sync_playwright
    force = "--force" in sys.argv
    arts = json.load(open(os.path.join(ROOT, "articles.json"), encoding="utf-8"))["articles"]
    gp = os.path.join(ROOT, "guides.json")
    if os.path.exists(gp):  # founder guides: "Founder guide · <stage>" and a "Read the guide" button
        names = {"idea": "Got an idea", "validate": "Test it", "set-up": "Set it up", "first-customers": "First customers", "funding": "Fund it", "grow": "Grow it"}
        arts += [{"slug": g["slug"], "title": g["title"], "category": "Founder guide", "guest": names.get(g["stage"], ""), "cta": "Read the guide →"}
                 for g in json.load(open(gp, encoding="utf-8"))["guides"]]
    todo = [a for a in arts if force or not os.path.exists(os.path.join(ROOT, "images/share", a["slug"] + ".png"))]
    if not todo:
        print("All share images exist"); return
    with sync_playwright() as p:
        exe = next((x for x in ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"] if os.path.exists(x)), None)
        b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        for a in todo:
            pg.set_content(page(a)); pg.wait_for_timeout(200)
            pg.evaluate("""() => { const h = document.getElementById('h'); let s = 76;
              h.style.fontSize = s + 'px';
              const room = () => document.querySelector('.foot').getBoundingClientRect().top - h.getBoundingClientRect().bottom;
              while (room() < 30 && s > 36) { s -= 2; h.style.fontSize = s + 'px'; } }""")
            out = os.path.join(ROOT, "images/share", a["slug"] + ".png")
            pg.screenshot(path=out)
            print("made", out)
        b.close()

if __name__ == "__main__":
    main()
