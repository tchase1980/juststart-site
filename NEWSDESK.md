# Newsdesk: fast news articles on player abuse and fan engagement

Several times a day, check for breaking stories about **online or in-person abuse of players, coaches and officials** and **fan engagement** (campaigns, club–supporter initiatives, fan-led moments going viral, ticketing/membership ideas, supporter protests or wins). When there's a genuinely new, notable story, publish a short, well-sourced news article on juststartpodcast.com as quickly as possible, with the Just Start angle.

This is different from NEWS.md (news watch), which promotes existing clips. The newsdesk writes new news articles. The Friday newsletter (NEWSLETTER.md) can then round them up.

## 1. Find the story
- Search the web for the last 6 hours first, then the last 24 hours, with separate searches for: racist / online abuse of footballers, abuse of referees, police / UKFPU / arrests / charges for football abuse, Kick It Out / PFA / FA / Premier League statements on abuse, social media platform action on athlete abuse, fan engagement campaigns, supporter initiatives, viral fan moments, club fan announcements. Prefer football, then other sport.
- A story qualifies only if: it broke in the last 24 hours, it's covered by at least one reputable outlet (BBC, Sky Sports, PA, Reuters, AP, Guardian, The Athletic, Telegraph, Times, ESPN, club, league, police or CPS sites; for marketing stories also The Drum, Campaign, SportBusiness), and it isn't already covered in `articles.json` (check `topics` and `source_url` of entries with `"section": "news"`).
- Pick the single strongest story. At most 3 news articles per day (count today's entries with `"section": "news"`). If nothing qualifies, publish nothing. That is the normal outcome for most runs.

## 2. Legal and safety rules (must follow)
- UK contempt of court: once someone is arrested or charged, report only what police, CPS or the court have said publicly. No speculation about guilt, no commentary on evidence, no naming of anyone police haven't named. Never name or describe anonymous abusers.
- Never quote or reproduce the abusive messages, slurs or images. Describe them ("racist messages", "threats").
- Name an athlete as a target only if they, their club, police or a reputable outlet have named them publicly.
- No children: never name or describe a minor, and skip stories centred on a child.
- Never lead with injury, illness, death, self-harm or suicide. If a story involves these, skip it unless it's essential context, and then keep it to one factual line.
- No defamation: don't call anyone racist, guilty or abusive unless a court has found it. Attribute every claim ("Kick It Out said…", "police said…").
- Politically neutral. No opinions about politicians.
- Paraphrase everything. At most one short quote (under 15 words) per source, in quotation marks, attributed.
- If a story involves Striver directly (Tim's company), say so in the article. Never promote Striver in news reports.
- Never suggest a Just Start guest commented on the story. They spoke earlier: "In a Just Start conversation recorded earlier, X said…".

## 3. Write it (450 to 750 words, published fast)
Create `news/<slug>.html`. Copy the structure, head, styles and markers of `episodes/jeremie-aliadiere-arsene-wenger.html`, with these changes:
- `slug`: short, keyword-led, e.g. `premier-league-players-racist-abuse-police-investigate`. No dates in the slug.
- `<title>` and `h1`: clear news headline, keywords first, under 70 characters. No clickbait.
- Crumbs: `In the news` and the date. Byline: "By the Just Start newsdesk · Edited by Tim Chase" (link the newsdesk to `../editorial-standards.html` and the editor to `../about.html#hosts`). Use Eleanor Hall instead only when Tim asks for it on a given story. JSON-LD `author` is that editor as a `Person` (see the reference news page). Remove the clip/video embed, the "Key takeaways" box and the FAQ unless genuinely useful.
- JSON-LD: `"@type": "NewsArticle"` with `headline`, `datePublished` and `dateModified` (full ISO time, Europe/London), `author` the editor as a `Person` (Tim Chase by default, with `jobTitle` "Editor, Just Start newsdesk", `url` https://juststartpodcast.com/about#hosts and his LinkedIn/Instagram in `sameAs`), `publisher` as in the template, `mainEntityOfPage`.
- Body: (1) what happened, who, when, in 2 short paragraphs; (2) what the club, league, police or organisations have said; (3) context: recent figures or similar cases, with sources; (4) "Why it matters": 1 short paragraph from the Just Start perspective (players, fans, founders and brands building communities), factual and measured; (5) "From the Just Start archive": 1 to 3 genuinely related links from `articles.json` (episodes or earlier news) and, if relevant, the newsletter page `../newsletter/`; (6) "Sources": a list of every source link.
- Keep the `<!-- SITE:SHARE -->` markers so share buttons are added.

SEO (copy from `news/kettering-town-racism-investigation-redditch-united.html`, the reference news page):
- Headline and `<title>`: lead with the names people search (club, player, organisation) plus the issue, e.g. "Kettering Town racism probe: …". Meta description 140–160 characters, a factual summary with the key names.
- Head: `<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">`, `article:published_time`, `article:modified_time`, `article:section` News, 2–4 `article:tag`, `og:locale` en_GB, `og:image:alt`.
- JSON-LD `@graph` with a `NewsArticle` (also `articleSection`, `inLanguage` en-GB, `wordCount`, `keywords`, `isBasedOn` with the main source URLs, `about`, publisher with `publishingPrinciples` and `correctionsPolicy` pointing to `/editorial-standards`) and a `BreadcrumbList`. Validate that the JSON parses.
- Byline links the newsdesk to `../editorial-standards.html` and the editor to `../about.html#hosts`. Crumb "In the news" links to `../articles.html`.
- In `articles.json` also set `published` (full ISO time) so the Google News sitemap carries the exact time.
- Internal links: link earlier newsdesk articles on the same club, organisation or theme so related stories build a cluster. When a story updates an earlier one, link both ways and set `updated` on the older entry.
- Corrections: if an article is corrected, add a dated "Correction:" line at the end and update `dateModified`.

Append to `articles.json` → `articles`: `date` (today), `slug`, `section: "news"`, `title`, `guest` (the main subject, e.g. club or player name, or "News"), `category: "News"`, `summary` (under 30 words), `read_minutes`, `topics` (people, clubs, organisations, themes), `source_url` (main source).

## 4. Publish
Run `python3 tools/build_site.py` (adds it to the homepage top slot, the Articles page under News, the sitemap and the Google News sitemap `news-sitemap.xml`, and makes its share image). Check the new page renders (open the HTML file, check headings and links). Commit "News: <headline>" and push to main. GitHub Pages publishes within a few minutes.

## 5. Report
Finish with: the headline and URL `https://juststartpodcast.com/news/<slug>`, the main source, and a one-line LinkedIn post suggestion with the link tagged `?utm_source=linkedin&utm_medium=social&utm_campaign=newsdesk`. Don't queue social posts yourself. If nothing qualified, finish with one line: "Newsdesk: no qualifying story this run."
