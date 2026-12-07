#!/usr/bin/env python3
"""Rebuild sitemap.xml from the homepage and every page in episodes/. Run from the repo root."""
import os, datetime
base = "https://juststartpodcast.com"
today = datetime.date.today().isoformat()
urls = [f"{base}/"] + [f"{base}/episodes/{f[:-5]}" for f in sorted(os.listdir("episodes")) if f.endswith(".html")]
body = "".join(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n" for u in urls)
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")
print(f"sitemap.xml: {len(urls)} URLs")
