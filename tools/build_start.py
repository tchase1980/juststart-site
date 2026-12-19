"""The founder hub: Start here, stage pages, guides index, founder stories. Called by build_site.py.

Data
- guides.json -> guides: date, slug, stage, title, summary, read_minutes, optional updated, stories (article slugs), tools (toolkit slugs)
- articles.json -> episode articles may carry "stages" (list of stage slugs) and "lesson" (one of LESSONS)
- guides/<slug>.html are full article pages (written like episode articles, see GUIDES.md); this module
  fills their <!-- GUIDE:NEXT --> block (stage context, tools, founder stories, next guide)

Pages written
- start/index.html (the hub), start/<stage>.html for every stage
- guides/index.html (every guide, by stage)
- stories.html (founder stories, by lesson)
Blocks filled in index.html: <!-- STAGES:TILES -->, <!-- GUIDES:LATEST -->
"""
import datetime, html, json, os, re

BASE = "https://juststartpodcast.com"

STAGES = [
    {"slug": "idea", "name": "Got an idea", "short": "Idea",
     "q": "You've got an idea, or the itch to start something.",
     "lede": "Deciding whether an idea is worth your time, and whether now is the moment to go for it.",
     "for": "You keep thinking about starting something but haven't committed yet."},
    {"slug": "validate", "name": "Test it", "short": "Test",
     "q": "Before you spend money, find out if anyone wants it.",
     "lede": "Cheap, fast ways to find out whether people will actually pay for what you want to build.",
     "for": "You've picked an idea and want proof before you go all in."},
    {"slug": "set-up", "name": "Set it up", "short": "Set up",
     "q": "Sole trader or limited company, tax, bank account, the boring bits done right.",
     "lede": "The legal and money basics for starting a business in the UK, in plain English.",
     "for": "You're ready to make it official and want to get the admin right first time."},
    {"slug": "first-customers", "name": "First customers", "short": "Customers",
     "q": "Getting the first ten people to pay you.",
     "lede": "Finding, winning and keeping your first customers, before you have a brand or a budget.",
     "for": "You've launched (or nearly) and need people to buy."},
    {"slug": "funding", "name": "Fund it", "short": "Funding",
     "q": "Bootstrapping, loans, grants and investors: what fits and when.",
     "lede": "How UK founders pay for the early days, and what each route really costs you.",
     "for": "You need money to get going or to grow, and want to know your options."},
    {"slug": "grow", "name": "Grow it", "short": "Grow",
     "q": "Hiring, pricing up, staying sane while it gets bigger.",
     "lede": "Taking a business that works and making it bigger without breaking it, or yourself.",
     "for": "You've got customers and income and you're ready for the next step."},
]
BY_STAGE = {s["slug"]: s for s in STAGES}
CARD = None  # article card renderer from build_site.py, set in build()

LESSONS = [
    ("Starting before you're ready", "Founders on the moment they stopped waiting, and how they made the leap without being reckless."),
    ("Failure, rejection and bouncing back", "What getting it wrong taught them, and why the setbacks mattered more than the wins."),
    ("Backing your own judgement", "Choosing who to work with, saying no, and trusting your instinct when the numbers only tell half the story."),
    ("Learning in the deep end", "Being thrown in before you feel ready, and how people learned fastest when nobody held their hand."),
]

TOOLS = {
    "idea-scorecard": ("Idea scorecard", "Score your business idea on ten questions in five minutes, and see where it's weak."),
    "break-even": ("Pricing and break-even calculator", "Work out what to charge and how many sales you need to cover your costs."),
    "one-page-plan": ("One-page business plan", "Fill in a plan that fits on one page. Save it, print it or share it."),
    "launch-checklist": ("UK launch checklist", "Every set-up job for a UK business in order: tick them off as you go."),
}
TOOL_STAGES = {"idea-scorecard": ["idea", "validate"], "break-even": ["validate", "funding", "grow", "first-customers"],
               "one-page-plan": ["idea", "validate", "funding"], "launch-checklist": ["set-up"]}

def esc(s): return html.escape(s or "")

def load_guides():
    if not os.path.exists("guides.json"): return []
    g = json.load(open("guides.json", encoding="utf-8"))["guides"]
    return sorted(g, key=lambda a: (a.get("updated") or a["date"]), reverse=True)

def nice_date(d): return datetime.date.fromisoformat(d).strftime("%-d %b %Y")

def guide_card(g, root="../", lead=False):
    st = BY_STAGE.get(g["stage"], {"name": g["stage"]})
    return (f'<a class="card{" lead" if lead else ""}" href="{root}guides/{g["slug"]}.html" data-cat="{g["stage"]}">'
            f'<span class="cat">Guide · {esc(st["name"])}</span>'
            f'<div><h3>{esc(g["title"])}</h3><p>{esc(g.get("summary"))}</p></div>'
            f'<span class="foot"><span>{nice_date(g.get("updated") or g["date"])}</span><span>· {g.get("read_minutes", 6)} min read</span></span></a>')

def tool_card(slug, root="../"):
    name, desc = TOOLS[slug]
    return (f'<a class="tool-card" href="{root}toolkit/{slug}.html"><span class="cat">Free tool</span>'
            f'<strong>{esc(name)}</strong><span>{esc(desc)}</span><span class="go">Open the tool →</span></a>')

def stage_tiles(guides, root=""):
    out = []
    for i, s in enumerate(STAGES, 1):
        n = sum(1 for g in guides if g["stage"] == s["slug"])
        out.append(f'<a class="stage-tile" href="{root}start/{s["slug"]}.html"><span class="num">{i:02d}</span>'
                   f'<strong>{esc(s["name"])}</strong><span>{esc(s["q"])}</span>'
                   f'<span class="count">{n} guide{"s" if n != 1 else ""} →</span></a>')
    return "\n".join(out)

HEAD = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Just Start Podcast">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://juststartpodcast.com/logo.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&family=Oswald:wght@500;600;700&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}styles.css">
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
{extra}
    </div>
  </div>
</section>
{body}
</main>

<!-- SITE:FOOTER -->
<!-- /SITE:FOOTER -->
</body>
</html>
"""

def section(inner, cls="section"):
    return f'<section class="{cls}">\n  <div class="wrap">\n{inner}\n  </div>\n</section>'

def head_block(eyebrow, h2, link=None):
    a = f'<a class="btn ghost" href="{link[0]}">{esc(link[1])}</a>' if link else ""
    return f'    <div class="section-head"><div><span class="eyebrow">{esc(eyebrow)}</span><h2 class="h-lg">{esc(h2)}</h2></div>{a}</div>'

def ask_band(root):
    return section(f"""    <div class="ask-band">
      <div><span class="eyebrow">Ask Tim</span><h2 class="h-lg">Stuck on something?</h2>
      <p>Send Tim your business question. The best ones get answered in a guide or on the podcast, without your name unless you want it.</p></div>
      <div class="btn-row"><a class="btn flame" href="{root}ask.html">Ask a question</a></div>
    </div>""", "section tight")

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

def stage_page(s, i, guides, arts, nl_form):
    root = "../"
    mine = [g for g in guides if g["stage"] == s["slug"]]
    stories = [a for a in arts if s["slug"] in (a.get("stages") or [])]
    tools = [t for t, st in TOOL_STAGES.items() if s["slug"] in st]
    url = f"{BASE}/start/{s['slug']}"
    body = []
    if mine:
        body.append(section(head_block(f"Stage {i} guides", f"Guides for this stage") + '\n    <div class="cards">\n'
                            + "\n".join(guide_card(g) for g in mine) + "\n    </div>"))
    else:
        body.append(section(head_block(f"Stage {i} guides", "Guides for this stage") +
                            '\n    <p class="lede">New guides for this stage are on the way. A new founder guide is published every day.</p>'))
    if tools:
        body.append(section(head_block("Free tools", "Do it now") + '\n    <div class="tool-grid">\n' + "\n".join(tool_card(t) for t in tools) + "\n    </div>", "section tight"))
    if stories:
        body.append(section(head_block("From the podcast", "Founders who've been here", ("../stories.html", "All founder stories")) + '\n    <div class="cards">\n'
                            + "\n".join(CARD(a, root="../") for a in stories[:6]) + "\n    </div>"))
    prev_s = STAGES[i - 2] if i > 1 else None
    next_s = STAGES[i] if i < len(STAGES) else None
    nav = '    <nav class="stage-nav" aria-label="Stages">'
    nav += (f'<a href="{prev_s["slug"]}.html"><span>← Stage {i-1}</span><strong>{esc(prev_s["name"])}</strong></a>' if prev_s else '<a href="index.html"><span>←</span><strong>All stages</strong></a>')
    nav += (f'<a class="next" href="{next_s["slug"]}.html"><span>Stage {i+1} →</span><strong>{esc(next_s["name"])}</strong></a>' if next_s else '<a class="next" href="index.html"><span>→</span><strong>All stages</strong></a>')
    nav += "</nav>"
    body.append(section(nav, "section tight"))
    body.append(ask_band(root))
    body.append(section(f'    <div class="signup-band"><div class="prose-block"><span class="eyebrow">The Fan Line · every Friday</span>'
                        f'<h2 class="h-lg">One email a week for people starting things</h2><p style="color:rgba(242,239,227,.8)">New founders and launches, the sports tech worth knowing, and one lesson to use.</p></div>'
                        + nl_form.replace("{{id}}", "stage-" + s["slug"]) + '</div>', "section tight"))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "url": url, "name": f"{s['name']}: guides for founders", "description": s["lede"],
         "isPartOf": {"@type": "WebSite", "name": "Just Start Podcast", "url": BASE + "/"},
         "hasPart": [{"@type": "Article", "headline": g["title"], "url": f"{BASE}/guides/{g['slug']}"} for g in mine]},
        crumbs_ld([("Just Start", BASE + "/"), ("Start here", BASE + "/start/"), (s["name"], url)])]}
    extra = (f'      <p class="stage-for"><b>This stage is for you if:</b> {esc(s["for"])}</p>\n'
             f'      <p style="margin:0"><a class="btn light" href="index.html">← All six stages</a></p>')
    return HEAD.format(title=esc(f"{s['name']}: free guides for UK founders | Just Start"), desc=esc(s["lede"] + " Free guides, tools and founder stories from the Just Start Podcast."),
                       url=url, root=root, ld=json.dumps(ld, ensure_ascii=False, indent=2), eyebrow=f"Start here · Stage {i} of {len(STAGES)}",
                       h1=esc(s["name"]), lede=esc(s["q"] + " " + s["lede"]), extra=extra, body="\n".join(body))

def hub_page(guides, nl_form):
    root = "../"
    url = f"{BASE}/start/"
    tiles = '    <div class="stage-grid">\n' + stage_tiles(guides, root="../").replace('href="../start/', 'href="') + "\n    </div>"
    which = "\n".join(f'      <li><a href="{s["slug"]}.html"><span>{esc(s["for"])}</span><b>{esc(s["name"])} →</b></a></li>' for s in STAGES)
    body = [section(head_block("Who are you?", "Start from where you are", ("../for/", "Who it's for")) + '\n    <div class="stage-grid">\n<!-- AUDIENCES:TILES -->\n<!-- /AUDIENCES:TILES -->\n    </div>', "section tight"),
            section(head_block("Six stages", "Where are you right now?") + "\n" + tiles),
            section('    <div class="split"><div class="prose-block"><span class="eyebrow">Not sure?</span><h2 class="h-lg">Pick the line that sounds most like you</h2>'
                    '<p>Most people are somewhere between two stages. Start with the earliest one that still feels unfinished.</p></div>'
                    f'<ul class="which">\n{which}\n    </ul></div>', "section tight")]
    if guides:
        body.append(section(head_block("Newest guides", "Fresh this week", ("../guides/", "Every guide")) + '\n    <div class="cards">\n'
                            + "\n".join(guide_card(g) for g in guides[:6]) + "\n    </div>"))
    body.append(section(head_block("Free tools", "Do the work, not just the reading", ("../toolkit/", "All tools")) + '\n    <div class="tool-grid">\n'
                        + "\n".join(tool_card(t) for t in TOOLS) + "\n    </div>", "section tight"))
    body.append(ask_band(root))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "url": url, "name": "Start here: how to start a business in the UK",
         "description": "Free stage-by-stage guides, tools and founder stories for anyone starting a business in the UK.",
         "hasPart": [{"@type": "CollectionPage", "name": s["name"], "url": f"{BASE}/start/{s['slug']}"} for s in STAGES]},
        crumbs_ld([("Just Start", BASE + "/"), ("Start here", url)])]}
    extra = '      <div class="btn-row"><a class="btn flame" href="idea.html">Start at stage 1</a><a class="btn light" href="../ask.html">Ask Tim a question</a></div>'
    return HEAD.format(title="Start here: how to start a business in the UK, step by step | Just Start",
                       desc="Thinking of starting a business, or already started? Free stage-by-stage guides, tools and real founder stories from the Just Start Podcast.",
                       url=url, root=root, ld=json.dumps(ld, ensure_ascii=False, indent=2), eyebrow="Start here",
                       h1='Starting a business? <span class="grad">Just start</span> here.',
                       lede="Six stages, from the first idea to your first hire. Practical guides in plain English, free tools, and the honest stories of founders who've done it.",
                       extra=extra, body="\n".join(body))

def guides_index(guides):
    root = "../"
    url = f"{BASE}/guides/"
    body = []
    for i, s in enumerate(STAGES, 1):
        mine = [g for g in guides if g["stage"] == s["slug"]]
        if not mine: continue
        body.append(section(head_block(f"Stage {i}", s["name"], (f"../start/{s['slug']}.html", "Stage page")) + '\n    <div class="cards">\n'
                            + "\n".join(guide_card(g) for g in mine) + "\n    </div>", "section tight"))
    body.append(ask_band(root))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "url": url, "name": "Founder guides",
          "hasPart": [{"@type": "Article", "headline": g["title"], "url": f"{BASE}/guides/{g['slug']}"} for g in guides]}
    return HEAD.format(title="Founder guides: starting and growing a business in the UK | Just Start",
                       desc="Every Just Start founder guide, from testing an idea to hiring your first employee. Practical, UK-focused and free.",
                       url=url, root=root, ld=json.dumps(ld, ensure_ascii=False, indent=2), eyebrow="Founder guides",
                       h1="Every guide, by stage", lede=f"{len(guides)} practical guides for people starting and growing a business in the UK. New ones every day.",
                       extra='      <p style="margin:0"><a class="btn light" href="../start/">Start here</a></p>', body="\n".join(body))

def stories_page(arts, card):
    root = ""
    url = f"{BASE}/stories"
    body = []
    for name, desc in LESSONS:
        mine = [a for a in arts if a.get("lesson") == name]
        if not mine: continue
        body.append(section(f'    <div class="section-head"><div><span class="eyebrow">Lesson</span><h2 class="h-lg">{esc(name)}</h2><p class="lede" style="font-size:18px">{esc(desc)}</p></div></div>'
                            '\n    <div class="cards">\n' + "\n".join(card(a) for a in mine) + "\n    </div>", "section tight"))
    body.append(section('    <p class="lede"><a href="guests/">Every guest</a> · <a href="episode-guide.html">Episode guide</a> · <a href="articles.html">All articles</a></p>', "section tight"))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "url": url, "name": "Founder stories from the Just Start Podcast",
          "hasPart": [{"@type": "Article", "headline": a["title"], "url": f"{BASE}/{a.get('section','episodes')}/{a['slug']}"} for a in arts if a.get("lesson")]}
    page = HEAD.format(title="Founder stories: real lessons from people who started | Just Start Podcast",
                       desc="Founders, athletes and creators on starting before they were ready, failing, backing their judgement and learning in the deep end.",
                       url=url, root=root, ld=json.dumps(ld, ensure_ascii=False, indent=2), eyebrow="Founder stories",
                       h1="Lessons from people who started", lede="The Just Start conversations, sorted by the lesson rather than the guest. Honest stories you can use in your own business.",
                       extra='      <div class="btn-row"><a class="btn flame" href="start/">Start here</a><a class="btn light" href="index.html#listen">Listen to the podcast</a></div>', body="\n".join(body))
    return page

def next_block(g, guides, arts, card):
    """The block at the end of every guide: stage context, tools, stories, more guides."""
    s = BY_STAGE.get(g["stage"])
    if not s: return ""
    i = STAGES.index(s) + 1
    out = ['  <div class="related">']
    tools = g.get("tools") or [t for t, st in TOOL_STAGES.items() if g["stage"] in st][:2]
    if tools:
        out.append("    <h2>Free tools</h2>")
        out += [f'    <a href="../toolkit/{t}.html"><span>Free tool</span><strong>{esc(TOOLS[t][0])}: {esc(TOOLS[t][1][0].lower() + TOOLS[t][1][1:])}</strong></a>' for t in tools if t in TOOLS]
    by_slug = {a["slug"]: a for a in arts}
    stories = [by_slug[x] for x in (g.get("stories") or []) if x in by_slug]
    if stories:
        out.append("    <h2>From the podcast</h2>")
        out += [f'    <a href="../{a.get("section","episodes")}/{a["slug"]}.html"><span>Founder story · {esc(a.get("guest",""))}</span><strong>{esc(a["title"])}</strong></a>' for a in stories[:3]]
    same = [x for x in guides if x["stage"] == g["stage"] and x["slug"] != g["slug"]]
    if same:
        out.append(f"    <h2>More on {esc(s['name'].lower())}</h2>")
        out += [f'    <a href="{x["slug"]}.html"><span>Guide · {esc(s["name"])}</span><strong>{esc(x["title"])}</strong></a>' for x in same[:3]]
    nxt = STAGES[i] if i < len(STAGES) else None
    out.append("    <h2>Where next</h2>")
    out.append(f'    <a href="../start/{s["slug"]}.html"><span>Stage {i} of {len(STAGES)}</span><strong>Everything for “{esc(s["name"])}”</strong></a>')
    if nxt:
        out.append(f'    <a href="../start/{nxt["slug"]}.html"><span>Next stage</span><strong>Stage {i+1}: {esc(nxt["name"])}</strong></a>')
    out.append('    <a href="../ask.html"><span>Ask Tim</span><strong>Still stuck? Send Tim your question</strong></a>')
    out.append("  </div>")
    return "\n".join(out)

def build(arts, card, nl_form):
    """Write the hub pages and fill guide pages. Returns (written files, guides, sitemap entries)."""
    global CARD; CARD = card
    guides = load_guides()
    os.makedirs("start", exist_ok=True); os.makedirs("guides", exist_ok=True)
    files = []
    open("start/index.html", "w", encoding="utf-8").write(hub_page(guides, nl_form)); files.append("start/index.html")
    for i, s in enumerate(STAGES, 1):
        p = f"start/{s['slug']}.html"
        open(p, "w", encoding="utf-8").write(stage_page(s, i, guides, arts, nl_form)); files.append(p)
    open("guides/index.html", "w", encoding="utf-8").write(guides_index(guides)); files.append("guides/index.html")
    open("stories.html", "w", encoding="utf-8").write(stories_page(arts, card)); files.append("stories.html")
    for g in guides:
        p = f"guides/{g['slug']}.html"
        if not os.path.exists(p): print("Missing guide page:", p); continue
        s = open(p, encoding="utf-8").read()
        s = re.sub(r"(<!-- GUIDE:NEXT -->).*?(<!-- /GUIDE:NEXT -->)", lambda m: m.group(1) + "\n" + next_block(g, guides, arts, card) + "\n" + m.group(2), s, flags=re.S)
        open(p, "w", encoding="utf-8").write(s); files.append(p)
    return files, guides

def home_blocks(s, guides):
    s = re.sub(r"(<!-- STAGES:TILES -->).*?(<!-- /STAGES:TILES -->)", lambda m: m.group(1) + "\n" + stage_tiles(guides) + "\n" + m.group(2), s, flags=re.S)
    latest = "\n".join(guide_card(g, root="", lead=(i == 0)) for i, g in enumerate(guides[:5]))
    s = re.sub(r"(<!-- GUIDES:LATEST -->).*?(<!-- /GUIDES:LATEST -->)", lambda m: m.group(1) + "\n" + latest + "\n" + m.group(2), s, flags=re.S)
    return s
