"""Build The Fan Line newsletter from newsletter/issues/*.json.

Writes, for each issue:
  newsletter/<date>.html        web version (site header/footer are filled in by build_site.py)
  newsletter/email/<date>.html  email version with inline styles, for pasting into Kit
and the archive page newsletter/index.html.

Run on its own (python3 tools/build_newsletter.py) or via tools/build_site.py, which calls it.
"""
import datetime, glob, html, json, os

BASE = "https://juststartpodcast.com"
NAME = "The Fan Line"
SIGNUP = f"{BASE}/newsletter/"

def esc(s): return html.escape(s, quote=True)

def tag(url, medium="email"):
    """Add UTM tags to links pointing at our own site."""
    if not url.startswith(BASE): return url
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}utm_source=newsletter&utm_medium={medium}&utm_campaign=fan-line"

def nice_date(d): return datetime.date.fromisoformat(d).strftime("%-d %B %Y")

def load():
    issues = [json.load(open(p, encoding="utf-8")) for p in sorted(glob.glob("newsletter/issues/*.json"))]
    return sorted(issues, key=lambda i: i["date"], reverse=True)

HEAD = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Just Start Podcast">
<meta property="og:type" content="article">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://juststartpodcast.com/logo.jpg">
<meta name="twitter:card" content="summary">
<link rel="icon" href="../favicon.png" type="image/png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&family=Oswald:wght@500;600;700&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css">
<link rel="stylesheet" href="../article.css">
</head>
<body class="read">
<!-- SITE:HEADER -->
<!-- /SITE:HEADER -->
"""

FOOT = """
<!-- SITE:FOOTER -->
<!-- /SITE:FOOTER -->
</body>
</html>
"""

def signup_form(root="../"):
    # The form markup lives in partials/newsletter-form.html so the homepage and newsletter pages stay in step.
    return open("partials/newsletter-form.html", encoding="utf-8").read().replace("{{id}}", "nl").strip()

def web_page(i):
    url = f"{BASE}/newsletter/{i['date']}"
    out = [HEAD.format(title=esc(f"{NAME} #{i['number']}: {i['title']} | Just Start Podcast"),
                       desc=esc(i["preview"]), url=url, ogtitle=esc(f"{NAME} #{i['number']}: {i['title']}"))]
    out.append(f"""<header class="story-hero">
  <div class="story-hero-inner">
    <div class="crumbs"><a href="index.html">{NAME}</a><span>Issue {i['number']} · {nice_date(i['date'])}</span></div>
    <h1>{esc(i['title'])}</h1>
    <p class="dek">{esc(i['preview'])}</p>
    <div class="byline"><img src="../logo.jpg" alt="" width="40" height="40"><span>By <strong>Tim Chase</strong> and <strong>Eleanor Hall</strong></span></div>
  </div>
</header>
<main class="story" id="main">
  <article class="prose">""")
    out += [f"    <p>{esc(p)}</p>" for p in i["intro"]]
    for sec in i["sections"]:
        out.append(f"    <h2>{esc(sec['heading'])}</h2>")
        for it in sec["items"]:
            out.append(f"    <h3 class=\"nl-item\">{esc(it['title'])}</h3>")
            out += [f"    <p>{esc(p)}</p>" for p in it["body"]]
            if it.get("takeaway"):
                out.append(f"    <p class=\"nl-take\"><strong>{esc(it.get('takeaway_label','Why it worked'))}:</strong> {esc(it['takeaway'])}</p>")
            more = f" · Our report: <a href=\"{esc(it['article_url'].replace(BASE, '..'))}\">Just Start newsdesk</a>" if it.get("article_url") else ""
            out.append(f"    <p class=\"nl-src\">Source: <a href=\"{esc(it['source_url'])}\" rel=\"noopener\">{esc(it['source_name'])}</a>{more}</p>")
    a = i["action"]
    out.append(f"""    <aside class="takeaways"><h2>{esc(a['heading'])}</h2><p style="margin:0;font-family:var(--body);font-size:17px;line-height:1.55">{esc(a['text'])}</p></aside>""")
    s = i.get("from_the_show")
    if s:
        out.append(f"    <h2>From the show</h2>\n    <p>{esc(s['text'])} <a href=\"{esc(s['url'].replace(BASE, '..'))}\">{esc(s['title'])}</a></p>")
    out.append(f"""  </article>
  <section class="nl-signup">
    <h2>Get {NAME} every Friday</h2>
    <p>Who just started, what just launched in sports tech, and one lesson to use. Free, weekly, unsubscribe any time.</p>
    {signup_form()}
  </section>
</main>""")
    out.append(FOOT)
    return "\n".join(out)

E = {  # inline styles for email clients
    "body": "margin:0;padding:0;background:#f5f2e9;",
    "wrap": "max-width:640px;margin:0 auto;background:#ffffff;font-family:Georgia,'Times New Roman',serif;color:#1b2a47;",
    "top": "background:#1b2a47;color:#f5f2e9;padding:28px 32px;",
    "kicker": "font-family:Arial,Helvetica,sans-serif;font-size:12px;letter-spacing:2px;text-transform:uppercase;color:#f7b24b;margin:0 0 8px;",
    "h1": "font-family:Georgia,serif;font-size:28px;line-height:1.2;margin:0;color:#f5f2e9;",
    "pad": "padding:24px 32px;",
    "p": "font-size:17px;line-height:1.6;margin:0 0 16px;",
    "h2": "font-family:Arial,Helvetica,sans-serif;font-size:14px;letter-spacing:2px;text-transform:uppercase;color:#e8345e;margin:28px 0 12px;border-top:2px solid #f7b24b;padding-top:14px;",
    "h3": "font-family:Georgia,serif;font-size:21px;line-height:1.3;margin:18px 0 8px;",
    "take": "font-size:16px;line-height:1.55;margin:0 0 10px;background:#f5f2e9;padding:10px 14px;border-left:4px solid #e8345e;",
    "src": "font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#5a6478;margin:0 0 14px;",
    "a": "color:#1b2a47;text-decoration:underline;",
    "box": "background:#1b2a47;color:#f5f2e9;padding:20px 24px;border-radius:8px;margin:24px 0;",
    "foot": "font-family:Arial,Helvetica,sans-serif;font-size:13px;color:#5a6478;padding:20px 32px 32px;line-height:1.5;",
}

def email_html(i):
    web = tag(f"{BASE}/newsletter/{i['date']}")
    o = [f'<div style="{E["body"]}"><div style="{E["wrap"]}">',
         f'<div style="{E["top"]}"><p style="{E["kicker"]}">{NAME} · Issue {i["number"]} · {nice_date(i["date"])}</p>'
         f'<h1 style="{E["h1"]}">{esc(i["title"])}</h1></div><div style="{E["pad"]}">']
    o += [f'<p style="{E["p"]}">{esc(p)}</p>' for p in i["intro"]]
    for sec in i["sections"]:
        o.append(f'<h2 style="{E["h2"]}">{esc(sec["heading"])}</h2>')
        for it in sec["items"]:
            o.append(f'<h3 style="{E["h3"]}">{esc(it["title"])}</h3>')
            o += [f'<p style="{E["p"]}">{esc(p)}</p>' for p in it["body"]]
            if it.get("takeaway"):
                o.append(f'<p style="{E["take"]}"><strong>{esc(it.get("takeaway_label","Why it worked"))}:</strong> {esc(it["takeaway"])}</p>')
            more = f' · Our report: <a style="{E["a"]}" href="{esc(tag(it["article_url"]))}">Just Start newsdesk</a>' if it.get("article_url") else ""
            o.append(f'<p style="{E["src"]}">Source: <a style="{E["a"]}" href="{esc(it["source_url"])}">{esc(it["source_name"])}</a>{more}</p>')
    a = i["action"]
    o.append(f'<div style="{E["box"]}"><p style="{E["kicker"]}">{esc(a["heading"])}</p><p style="font-size:17px;line-height:1.55;margin:0;color:#f5f2e9;">{esc(a["text"])}</p></div>')
    s = i.get("from_the_show")
    if s:
        o.append(f'<h2 style="{E["h2"]}">From the show</h2><p style="{E["p"]}">{esc(s["text"])} <a style="{E["a"]}" href="{esc(tag(s["url"]))}">{esc(s["title"])}</a></p>')
    o.append(f'<p style="{E["p"]}">Thanks for reading,<br>Tim and Eleanor</p></div>')
    o.append(f'<div style="{E["foot"]}">Forwarded this? <a style="{E["a"]}" href="{esc(tag(SIGNUP))}">Sign up to {NAME}</a>. '
             f'Read it on the web: <a style="{E["a"]}" href="{esc(web)}">juststartpodcast.com</a>.</div></div></div>')
    return "\n".join(o)

def archive(issues):
    url = f"{BASE}/newsletter"
    out = [HEAD.format(title=f"{NAME}: the weekly Just Start email | Just Start Podcast",
                       desc="A free weekly email from Tim Chase and Eleanor Hall: young founders and new launches, the sports tech worth knowing about, and one lesson to use.",
                       url=url, ogtitle=f"{NAME} by Just Start")]
    out.append(f"""<header class="story-hero">
  <div class="story-hero-inner">
    <div class="crumbs"><span>Every Friday</span></div>
    <h1>{NAME}</h1>
    <p class="dek">A free weekly email from Tim Chase and Eleanor Hall. The founders who just started, the launches worth knowing about, what sports tech is building, and one lesson you can use in your own business.</p>
    {signup_form()}
  </div>
</header>
<main class="story" id="main">
  <p class="nl-confirmed" id="nl-confirmed" hidden>You're subscribed. The next issue lands on Friday.</p>
  <script>if (/confirmed=1/.test(location.search)) document.getElementById('nl-confirmed').hidden = false;</script>
  <article class="prose">
    <h2>Past issues</h2>
    <ul class="nl-list">""")
    for i in issues:
        out.append(f'      <li><a href="{i["date"]}.html"><span>Issue {i["number"]} · {nice_date(i["date"])}</span><strong>{esc(i["title"])}</strong></a></li>')
    out.append("""    </ul>
  </article>
</main>""")
    out.append(FOOT)
    return "\n".join(out)

def main():
    issues = load()
    os.makedirs("newsletter/email", exist_ok=True)
    for i in issues:
        open(f"newsletter/{i['date']}.html", "w", encoding="utf-8").write(web_page(i))
        open(f"newsletter/email/{i['date']}.html", "w", encoding="utf-8").write(email_html(i))
    open("newsletter/index.html", "w", encoding="utf-8").write(archive(issues))
    print(f"Newsletter: {len(issues)} issue(s) built")
    return issues

if __name__ == "__main__":
    main()
