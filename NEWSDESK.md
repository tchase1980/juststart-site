# Newsdesk: fast news articles on founders, launches and sports tech

> **STOPPED on 18 Dec 2026 (Tim's decision).** Tim only wants articles that come from the best-performing podcast clips (see WINNERS.md). Do not write newsdesk articles. The scheduled task is turned off; published news articles stay up.

Several times a day, check for genuinely new stories in the "Just Start" spirit: **people starting things**. Since 13 Dec 2026 the newsdesk no longer covers abuse of players, coaches or officials (Tim's decision); earlier abuse articles stay published but get no follow-ups. When there's a genuinely new, notable story, publish a short, well-sourced news article on juststartpodcast.com as quickly as possible, with the Just Start angle.

This is different from NEWS.md (news watch), which promotes existing clips. The newsdesk writes new news articles. The Friday newsletter (NEWSLETTER.md) can then round them up.

## 1. Find the story
Beats, in order of priority:
1. **Sports tech platforms**: new apps, platforms and products for athletes, clubs and fans (fan engagement, creator and player-channel platforms, performance and data tech, ticketing, streaming), sports tech funding rounds, accelerators (e.g. Leaders, SportsTechX, Eagle Labs) and partnerships between clubs or athletes and startups.
2. **Young founders**: founders in their teens and twenties (adults only, 18+) launching a company, raising money, hitting a milestone, or athletes and creators turning founder.
3. **Cool new tech launches**: notable product launches from startups and tech companies that founders and creators will care about (AI tools, creator tools, consumer apps, hardware), especially UK and European ones.

- Search the web for the last 6 hours first, then the last 24 hours, with separate searches per beat (e.g. "sports tech startup launch", "sports tech funding round", "fan engagement app launch", "athlete founder startup", "young founder raises", "startup launches app", "UK startup launch", "Product Hunt launch").
- A story qualifies only if: it broke in the last 24 hours; it's covered by at least one reputable outlet (BBC, Sky News, Reuters, AP, Guardian, The Athletic, Telegraph, Times, FT, Bloomberg, TechCrunch, The Verge, Wired, Sifted, UKTN, Tech.eu, Forbes, SportBusiness, SportsPro, Sports Business Journal, The Drum, Campaign) or by the company's own official announcement, backed by a reputable outlet or a public filing; it's a real launch, raise or milestone, not a rumour or a paid "press release only" story; and it isn't already covered in `articles.json` (check `topics` and `source_url` of entries with `"section": "news"`).
- Pick the single strongest story: real-world significance first, then how useful the lesson is for founders. At most 3 news articles per day (count today's entries with `"section": "news"`). If nothing qualifies, publish nothing. That is the normal outcome for most runs.
- If a story is about a direct competitor to Striver (player channels, fan-creator platforms), it can still run, reported straight, and the article must say Tim is the founder of Striver.

## 2. Legal and safety rules (must follow)
- Report funding amounts, valuations, user numbers and revenue only as the company or a reputable outlet stated them, and attribute them ("the company said it raised…"). Never estimate or round up.
- No investment advice: never tell readers to buy, invest in or back anything, and don't hype a company's prospects.
- If a story turns into legal trouble, fraud allegations or a collapse, report only what courts, regulators or the company have said, or skip it.
- No children: never name or describe a minor (under 18), so no teenage-founder stories unless every founder named is an adult. Skip stories centred on a child.
- Never lead with injury, illness, death, self-harm or suicide. If a story involves these, skip it unless it's essential context, and then keep it to one factual line.
- No defamation: don't call anyone dishonest, guilty or failing unless a court or regulator has found it. Attribute every claim ("the company said…", "TechCrunch reported…").
- Politically neutral. No opinions about politicians.
- Paraphrase everything. At most one short quote (under 15 words) per source, in quotation marks, attributed.
- If a story involves Striver directly (Tim's company), say so in the article. Never promote Striver in news reports.
- Never suggest a Just Start guest commented on the story. They spoke earlier: "In a Just Start conversation recorded earlier, X said…".

## 3. Write it (450 to 750 words, published fast)
Create `news/<slug>.html`. Copy the structure, head, styles and markers of `episodes/jeremie-aliadiere-arsene-wenger.html`, with these changes:
- `slug`: short, keyword-led, e.g. `fan-engagement-app-raises-seed-round-madrid`. No dates in the slug.
- `<title>` and `h1`: clear news headline, keywords first, 60 characters or fewer. No clickbait.
- Crumbs: `In the news` and the date. Byline: "By the Just Start newsdesk · Edited by Tim Chase" (link the newsdesk to `../editorial-standards.html` and the editor to `../about.html#hosts`). Use Eleanor Hall instead only when Tim asks for it on a given story. JSON-LD `author` is that editor as a `Person` (see the reference news page). Remove the clip/video embed, the "Key takeaways" box and the FAQ unless genuinely useful.
- JSON-LD: `"@type": "NewsArticle"` with `headline`, `datePublished` and `dateModified` (full ISO time, Europe/London), `author` the editor as a `Person` (Tim Chase by default, with `jobTitle` "Editor, Just Start newsdesk", `url` https://juststartpodcast.com/about#hosts and his LinkedIn/Instagram in `sameAs`), `publisher` as in the template, `mainEntityOfPage`.
- Body: (1) what happened, who, when, in 2 short paragraphs; (2) what the founders, company, investors or partners have said; (3) context: the market, similar launches or raises, with sources; (4) "Why it matters": 1 short paragraph from the Just Start perspective: the lesson for anyone starting something (founders, athletes, creators), factual and measured; (5) "From the Just Start archive": 1 to 3 genuinely related links from `articles.json` (episodes or earlier news) and, if relevant, the newsletter page `../newsletter/`; (6) "Sources": a list of every source link.
- Keep the `<!-- SITE:SHARE -->` markers so share buttons are added.

SEO (copy from `news/kettering-town-racism-investigation-redditch-united.html`, the reference news page):
- Headline and `<title>`: lead with the names people search (company, founder, club or product) plus what happened, e.g. "<Company> raises £2m to …". Meta description 140–160 characters, a factual summary with the key names.
- Head: `<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">`, `article:published_time`, `article:modified_time`, `article:section` News, 2–4 `article:tag`, `og:locale` en_GB, `og:image:alt`.
- JSON-LD `@graph` with a `NewsArticle` (also `articleSection`, `inLanguage` en-GB, `wordCount`, `keywords`, `isBasedOn` with the main source URLs, `about`, publisher with `publishingPrinciples` and `correctionsPolicy` pointing to `/editorial-standards`) and a `BreadcrumbList`. Validate that the JSON parses.
- Byline links the newsdesk to `../editorial-standards.html` and the editor to `../about.html#hosts`. Crumb "In the news" links to `../articles.html`.
- In `articles.json` also set `published` (full ISO time) so the Google News sitemap carries the exact time.
- Internal links: link earlier newsdesk articles on the same company, founder or theme so related stories build a cluster. When a story updates an earlier one, link both ways and set `updated` on the older entry.
- Corrections: if an article is corrected, add a dated "Correction:" line at the end and update `dateModified`.

Append to `articles.json` → `articles`: `date` (today), `slug`, `section: "news"`, `title`, `guest` (the main subject, e.g. company or founder name, or "News"), `category: "News"`, `summary` (under 30 words), `read_minutes`, `topics` (people, companies, products, themes, plus the beat: "sports tech", "young founders" or "tech launch"), `source_url` (main source).

## 4. Publish
Run `python3 tools/build_site.py` (adds it to the homepage top slot, the Articles page under News, the sitemap and the Google News sitemap `news-sitemap.xml`, and makes its share image). Check the new page renders (open the HTML file, check headings and links). Commit "News: <headline>" and push to main. GitHub Pages publishes within a few minutes.

## 5. Report
Finish with: the headline and URL `https://juststartpodcast.com/news/<slug>`, the main source, and a one-line LinkedIn post suggestion with the link tagged `?utm_source=linkedin&utm_medium=social&utm_campaign=newsdesk`. Don't queue social posts yourself. If nothing qualified, finish with one line: "Newsdesk: no qualifying story this run."
