# News watch: promote clips when they match the news

Twice a day, check what's happening in football and sport. If a Just Start clip or article is genuinely relevant to a story people are talking about right now, promote it quickly with a news angle.
Read ARTICLES.md (article rules and source projects) and WINNERS.md (social account IDs) as well.

## 1. Scan the news

Use web search for the last 24 hours. Cover at least: Premier League and Arsenal news, transfers and agents, men's mental health in sport, academy and youth football, football parenting, and anything trending about people our guests mention (for example Arsène Wenger, Thierry Henry, Dennis Bergkamp, Martin Keown, Kobe Bryant). Also check upcoming dates in the next 7 days: awareness days (for example Men's Health Week, World Mental Health Day), Father's Day, anniversaries, big matches.

## 2. Find a genuine match

Compare each story with:
- `articles.json` (published articles and their topics)
- clip titles and descriptions from `opusclip_list_clips` for the podcast projects in ARTICLES.md

A match is only good enough when a reader would immediately see why the clip is relevant to the story, for example a guest talking about Wenger when Wenger is in the news, or Jérémie on football parents when academy pressure is a big story. Loose keyword overlaps don't count.

## 3. Hard rules

- Never promote off a death, serious injury, illness, abuse, crime, discrimination or any tragedy, even if a clip is related. Skip those stories entirely.
- Never suggest a guest commented on the news. They spoke before it happened. Write "In a Just Start conversation recorded earlier, Jérémie said...", never "Jérémie reacts to...".
- No clickbait, no invented quotes, no claims about the news you haven't confirmed in at least one reputable source (BBC, Sky Sports, The Athletic, Guardian, club or league sites).
- At most one news promotion per day. Skip if the same clip or article was promoted for news in the last 14 days (see `news.json`).
- If nothing clears the bar, do nothing. Most runs should end with no action.

## 4. Act on a match

1. **Website.** If an article already covers it, add a short "In the news" paragraph at the top of that article's body (2–3 sentences naming the story and why the conversation is relevant, with a link to the reputable source) and update `dateModified`. In its `articles.json` entry set `updated` to today and `in_the_news` to a short headline (under 8 words), then run `python3 tools/build_site.py`: that moves it to the top of the homepage with an "In the news" label. If no article covers it, write one now following ARTICLES.md, opening with that news context.
2. **Social posts in OpusClip.** Opus returns an `approval_url` for each and posts nothing until Tim approves:
   - Instagram Reel on @timchasetc, using the account IDs in WINNERS.md: a news-led caption, the clip, and the article link tagged per TRACKING.md (`utm_campaign=news`). Never LinkedIn: no clips go there (Tim, 12 Dec 2026). The updated article is picked up for LinkedIn by the articles task (LINKEDIN.md), which favours "In the news" articles.
   - TikTok @juststartpodcastc (account `6aaa7b1996d07d13229a97b4`) only if `opusclip_list_scheduled_posts` shows this clip hasn't been posted there in the last 30 days.
3. **Log it** in `news.json`: date, headline, source URL, project_id, clip_id, article slug, what was queued. Commit and push.

## 5. Report

If you acted, finish with: the news story and source, why the clip fits, the article link, and the approval links, marked as time-sensitive.
If you didn't, finish with one line: "No strong news match today."
