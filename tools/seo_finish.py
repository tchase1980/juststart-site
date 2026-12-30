"""Last step of build_site.py, run on every built page (safe to run again and again).

- Clean links: internal links drop ".html" and "index.html", so every link matches the page's canonical address
  (juststartpodcast.com/guides/x, not /guides/x.html). Write links either way in new pages: this tidies them.
- Titles: a <title> over 60 characters loses " Podcast" from its suffix, then the whole suffix, so Google shows it in full.
"""
import html, posixpath, re

LINK = re.compile(r'(<a\b[^>]*?\shref=")(?!https?:|mailto:|tel:|//|#|\{)([^"#?]+\.html)([#?][^"]*)?(")')
MAX = 60

def clean(page, target, tail):
    here = posixpath.basename(page)
    if tail and tail.startswith("#") and target == here: return tail   # link to a section of the same page
    if target == "index.html": return "./" + tail
    if target.endswith("/index.html"): return target[:-len("index.html")] + tail
    return target[:-5] + tail

def links(page, s):
    return LINK.sub(lambda m: m.group(1) + clean(page, m.group(2), m.group(3) or "") + m.group(4), s)

def title(s):
    m = re.search(r"<title>(.*?)</title>", s, re.S)
    if not m: return s
    t = html.unescape(m.group(1))
    if len(t) > MAX: t = re.sub(r" \| Just Start Podcast$", " | Just Start", t)
    if len(t) > MAX: t = re.sub(r" \| Just Start$", "", t)
    return s if t == html.unescape(m.group(1)) else s.replace(m.group(0), f"<title>{html.escape(t, quote=False)}</title>", 1)

def apply(page, s): return title(links(page, s))
