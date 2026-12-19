#!/usr/bin/env python3
"""'Who is this for?' pages, run by tools/build_site.py.

Reads audiences.json and writes:
- for/index.html (pick the line that sounds like you) and for/<slug>.html (one page per kind of reader):
  a four-step path, the guides, free tools and podcast stories that fit, and an Ask Tim prompt.
- The 'Who are you?' tiles: home_tiles(root) fills <!-- AUDIENCES:TILES --> on the homepage and Start here.

Slugs in audiences.json that no longer exist are skipped, so a removed guide or episode never leaves a broken link.
"""
import html, json, os

BASE = "https://juststartpodcast.com"

def esc(s): return html.escape(s or "")

def load():
    if not os.path.exists("audiences.json"): return []
    return json.load(open("audiences.json", encoding="utf-8"))["audiences"]

def home_tiles(root=""):
    return "\n".join(
        f'<a class="stage-tile who-tile" href="{root}for/{a["slug"]}.html"><span class="num">{esc(a["tag"])}</span>'
        f'<strong>{esc(a["who"])}</strong><span>{esc(a["short"])}</span><span class="count">Show me where to start →</span></a>'
        for a in load())

def page(a, auds, bs, arts, card):
    root = "../"
    guides = {g["slug"]: g for g in bs.load_guides()}
    by_slug = {x["slug"]: x for x in arts}
    url = f"{BASE}/for/{a['slug']}"
    steps = "\n".join(
        f'      <li><a href="{root}{href}"><span class="step-n">{i}</span><span><strong>{esc(t)}</strong><span>{esc(d)}</span></span></a></li>'
        for i, (t, d, href) in enumerate(a["steps"], 1))
    body = [bs.section(bs.head_block("Your path", "Four steps, in this order") + f'\n    <ol class="path">\n{steps}\n    </ol>')]
    gs = [guides[s] for s in a.get("guides", []) if s in guides]
    if gs:
        body.append(bs.section(bs.head_block("Founder guides", "Read these first", ("../guides/", "Every guide")) + '\n    <div class="cards">\n'
                               + "\n".join(bs.guide_card(g) for g in gs) + "\n    </div>"))
    ts = [t for t in a.get("tools", []) if t in bs.TOOLS and os.path.exists(f"toolkit/{t}.html")]
    if ts:
        body.append(bs.section(bs.head_block("Free tools", "Do it now, in minutes", ("../toolkit/", "All free tools")) + '\n    <div class="tool-grid">\n'
                               + "\n".join(bs.tool_card(t) for t in ts) + "\n    </div>", "section tight"))
    ss = [by_slug[s] for s in a.get("stories", []) if s in by_slug]
    if ss:
        body.append(bs.section(bs.head_block("From the podcast", "People who've been where you are", ("../stories.html", "All founder stories")) + '\n    <div class="cards">\n'
                               + "\n".join(card(x, root="../") for x in ss) + "\n    </div>"))
    body.append(bs.section(f"""    <div class="ask-band">
      <div><span class="eyebrow">Ask Tim</span><h2 class="h-lg">Got a question we haven't answered?</h2>
      <p>Ask it, for example: <i>&ldquo;{esc(a["ask"])}&rdquo;</i> Your name is never published unless you say so.</p></div>
      <div class="btn-row"><a class="btn flame" href="{root}ask.html">Ask Tim</a></div>
    </div>""", "section tight"))
    others = "\n".join(f'      <li><a href="{o["slug"]}.html"><span>{esc(o["who"])}</span><b>{esc(o["tag"])} →</b></a></li>' for o in auds if o["slug"] != a["slug"])
    body.append(bs.section('    <div class="split"><div class="prose-block"><span class="eyebrow">Not quite you?</span><h2 class="h-lg">Try another starting point</h2>'
                           '<p>Or go stage by stage, from the first idea to your first hire.</p><p><a class="btn ghost" href="../start/">See all six stages</a></p></div>'
                           f'<ul class="which">\n{others}\n    </ul></div>', "section tight"))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "url": url, "name": a["title"], "description": a["lede"],
         "isPartOf": {"@type": "WebSite", "name": "Just Start Podcast", "url": BASE + "/"},
         "hasPart": [{"@type": "Article", "headline": g["title"], "url": f"{BASE}/guides/{g['slug']}"} for g in gs]},
        bs.crumbs_ld([("Just Start", BASE + "/"), ("Who it's for", BASE + "/for/"), (a["tag"], url)])]}
    extra = (f'      <div class="btn-row"><a class="btn flame" href="{root}{a["steps"][0][2]}">Take step 1: {esc(a["steps"][0][0].lower())}</a>'
             f'<a class="btn light" href="{root}ask.html">Ask Tim a question</a></div>')
    return bs.HEAD.format(title=esc(a["title"] + " | Just Start"), desc=esc(a["lede"]), url=url, root=root,
                          ld=json.dumps(ld, ensure_ascii=False, indent=2), eyebrow=esc("For you if " + a["who"].lower().replace("i'm", "you're").replace("i've", "you've").replace("my ", "your ")),
                          h1=esc(a["h1"]), lede=esc(a["lede"]), extra=extra, body="\n".join(body))

def index_page(auds, bs):
    root = "../"
    url = f"{BASE}/for/"
    tiles = '    <div class="stage-grid">\n' + home_tiles("../").replace('href="../for/', 'href="') + "\n    </div>"
    body = [bs.section(bs.head_block("Who are you?", "Pick the one that sounds most like you") + "\n" + tiles),
            bs.section('    <div class="split"><div class="prose-block"><span class="eyebrow">Prefer to go step by step?</span>'
                       '<h2 class="h-lg">Six stages, from idea to first hire</h2><p>Whoever you are, every business goes through the same stages. Start with the earliest one that still feels unfinished.</p></div>'
                       '<p><a class="btn flame" href="../start/">See the six stages</a></p></div>', "section tight")]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "url": url, "name": "Who Just Start is for",
         "description": "Free guides, tools and founder stories for first-time founders, side hustlers, footballers and athletes, creators, sports tech founders and anyone growing a business.",
         "hasPart": [{"@type": "CollectionPage", "name": a["title"], "url": f"{BASE}/for/{a['slug']}"} for a in auds]},
        bs.crumbs_ld([("Just Start", BASE + "/"), ("Who it's for", url)])]}
    return bs.HEAD.format(title="Who Just Start is for: find your starting point | Just Start",
                          desc="First business, side hustle, footballer, creator, sports tech or already running? Find the free guides, tools and stories that fit you.",
                          url=url, root=root, ld=json.dumps(ld, ensure_ascii=False, indent=2), eyebrow="Who it's for",
                          h1='Find <span class="grad">your</span> starting point',
                          lede="Tell us who you are and we'll show you the guides, tools and podcast stories that fit, in the order to use them.",
                          extra='      <div class="btn-row"><a class="btn light" href="../ask.html">Ask Tim a question</a></div>', body="\n".join(body))

def build(bs, arts, card):
    auds = load()
    if not auds: return []
    os.makedirs("for", exist_ok=True)
    files = []
    with open("for/index.html", "w", encoding="utf-8") as f: f.write(index_page(auds, bs))
    files.append("for/index.html")
    for a in auds:
        p = f"for/{a['slug']}.html"
        with open(p, "w", encoding="utf-8") as f: f.write(page(a, auds, bs, arts, card))
        files.append(p)
    return files
