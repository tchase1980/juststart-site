# Reach stats (homepage + partner page)

`stats.json` holds video and view counts for Tim's and Eleanor's channels.
`tools/build_site.py` turns it into the stat cells between `<!-- STATS:REACH -->`
and `<!-- STATS:NOTE -->` on index.html, partner.html and media-kit.html, plus the
per-platform tiles between `<!-- STATS:PLATFORMS -->` markers (partner.html, media-kit.html).

Daily flow:
1. "Just Start reach: collect" (runs on Tim's computer, Chrome) scrolls each
   profile, sums the view counts and fires "Just Start reach: publish" with JSON
   like `{"@timchasestriver": [126, 961045], ...}`.
2. "Just Start reach: publish" (cloud) runs
   `python3 tools/update_stats.py '<json>'`, then `python3 tools/build_site.py`,
   commits and pushes to main. GitHub Pages publishes it.

To add an account, add a row to `stats.json` and add its URL to the collect task.
