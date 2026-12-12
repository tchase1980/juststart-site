# Daily TikTok winner: how it works

Every morning, find the best-performing Just Start clip on TikTok that hasn't been promoted yet and promote it:
a new website article, an Instagram Reel, a LinkedIn post, and Instagram Story text for Tim.
This is the site's one article a day (it replaced the old daily article task in December 2026).
Read ARTICLES.md as well: the article part follows it.

## 1. Read TikTok views (needs Tim's Chrome)

- Open https://www.tiktok.com/@juststartpodcastc in a new Claude in Chrome tab, sorted by Latest.
- With the page's own links, collect each video's URL (`/video/<id>`) and its view count for all videos on the profile (scroll until no more load). A short `javascript_tool` script that reads the grid's `a[href*="/video/"]` links and the view-count text inside each one is the quickest way. Scroll to load more if needed.
- If Chrome isn't connected or TikTok won't load, stop and report that, so Tim can run it later.

## 2. Pick the winner

- Typical views = the median of the last 30 videos.
- Candidates = videos posted at least 2 days ago (so the view count has settled) that are not already in `winners.json`.
- Winner = the candidate with the most views. Prefer one whose clip has no article yet in `articles.json`;
  if the top candidate already has an article, move down the list to the best-performing clip without one,
  so every day brings a new article. Note the winner's views against typical views in the summary.
- **Mix the guests.** Go down the list, best first, and skip any candidate that breaks these rules (check `articles.json` and `winners.json`):
  - never the same guest as yesterday's article (episode articles only; news articles don't count);
  - at most 2 articles for one guest in any 7 days;
  - never a clip whose story an existing article already tells: compare the clip transcript with each article's `topics` and title. Two articles can feature the same person (Arsène Wenger, say) only if they tell clearly different stories.
  If every candidate breaks a rule, relax them in this order: first the 7-day limit, then the yesterday rule. Never relax the repeated-story rule.
  Say in the summary if a higher-viewed clip was skipped, and why. The Instagram and LinkedIn posts follow the winner, so they rotate too.
- If no candidate can be matched to a podcast clip in step 3, try the next one. Only stop (and report the top 3) if none can be matched.

## 3. Match it to the OpusClip clip

- Call `opusclip_list_scheduled_posts` with a date window wide enough to cover the video's posting date and find the post whose `post_url` contains the winner's video ID. That gives `project_id` and `clip_id`.
- Only promote clips from the podcast projects listed in ARTICLES.md.

## 4. Website article

- Write a new article following ARTICLES.md steps 2 to 8 (1,000 to 1,400 words, same template and quality bar), adding `"winner": true` to its `articles.json` entry. Publish it before step 5 so the link works.
- Only if every remaining candidate already has an article: reuse the best one's article, set `"winner": true`, and say so in the summary.

## 5. Queue the social posts in OpusClip

Opus returns an `approval_url` for each post. Nothing goes out until Tim approves it in the OpusClip app.

- **Instagram Reel (@timchasetc):** account `6b169c46a928f653ba4e7651`, sub-account `17841425331400998`. If `opusclip_list_social_accounts` still lists it, call `opusclip_create_post_task` with the clip, mediaType `reel`, and a caption: one hook line from the clip, two short sentences of context, "Full story at juststartpodcast.com (link in bio)" (the bio link is already tracked, see TRACKING.md), then 5 to 8 relevant hashtags. If Instagram isn't connected, skip this and say so in the summary.
- **LinkedIn (Tim's personal profile), only when the LinkedIn rules below allow it:** account `6b16955117be56e6fa403d0c`, sub-account `urn:li:person:XylIkxZzas`. Queue it with `opusclip_schedule_publish` (see the rules for day and time) using the winner if its ratio is 2.0+, otherwise the best 2.0+ clip from `clip-performance.json` not yet on LinkedIn (the article link then points to that clip's article if it has one, or the guest page). Write the text in Tim's voice as a founder (host of Just Start, founder of Striver): one strong opening line, 3 to 5 short lines on the lesson for founders and leaders, then "Full article: <article URL>?utm_source=linkedin&utm_medium=social&utm_campaign=winner" (see TRACKING.md). No hashtag walls: 3 hashtags at most. Put the title in `title` and the full post in `description`. Never post to the Striver, TruChallenge or Equip Recruitment pages.

## LinkedIn rules (Tim, 12 Dec 2026): these apply to every task that posts to Tim's personal LinkedIn (winner, news watch, newsletter)
- **Days:** Tuesday, Wednesday and Thursday only (UK time), one post a day at most, so never more than 3 a week (Tim's ceiling is 4).
  Tuesday belongs to The Fan Line (NEWSLETTER.md); Wednesday and Thursday are for clips.
- **Only clips that performed really well:** TikTok views at least 2x typical (`ratio` 2.0+ in `clip-performance.json`, or in `banger-bank.json`).
  If no clip clears that bar, post nothing on LinkedIn: an empty slot is fine. Never a clip that has already been on LinkedIn.
- **Check first:** call `opusclip_list_scheduled_posts` with startAt/endAt covering this Monday to Sunday and count the LINKEDIN posts (posted and scheduled).
  If the target day already has one, use the next free allowed day this week or next; if none is free, skip LinkedIn and say so.
- **Timing:** schedule with `opusclip_schedule_publish` (publishAt 08:30 UK on the chosen Tue/Wed/Thu), so a clip found on a Friday or weekend waits for midweek.

## 5b. Banger bank

From the TikTok view data, every @juststartpodcastc video with at least 2x typical views (the median from step 2) that was posted at least 7 days ago,
and isn't already in `banger-bank.json`, gets added there: `{tiktok_url, views, typical_views, posted (YYYY-MM-DD, approximate is fine), project_id, clip_id, reposted: ""}`.
Match project and clip with step 3's method; if it can't be matched, still add it with project_id and clip_id null.
The clip engine (CLIPS.md) reposts these after 90 days.

## 5c. Clip performance (every video, every day)

The clip engine uses this to decide which of the ~245 library clips deserve more outings (Instagram, LinkedIn, Shorts, reposts) and which to retire.
For EVERY @juststartpodcastc video in the view data that was posted at least 2 days ago, update `clip-performance.json`:
`clips[<clip_id>] = {project_id, tiktok_url, views, typical_views, ratio (views / typical_views, 2 decimals), checked (today)}`.
Match clip_id with step 3's method (the `post_url` in `opusclip_list_scheduled_posts`; one call with a wide date window covers them all). Skip videos that can't be matched.
Overwrite the numbers each day (views keep growing). Commit it with the rest of this run.

## 6. Log and report

- Append `{date, tiktok_url, views, typical_views, project_id, clip_id, article_slug}` to `winners.json`, commit and push.
- Finish with a short summary for Tim:
  1. The winning clip, its views and typical views.
  2. The article link.
  3. The approval links for the Instagram Reel and, if one was queued, the LinkedIn post with its day (or one line saying why LinkedIn was skipped).
  4. A short message Tim can forward to the guest (WhatsApp or DM, 2 to 3 friendly lines in Tim's voice) with the article link + `?utm_source=guest&utm_medium=referral&utm_campaign=winner`, asking them to share it or link to it from their own site or socials. Tim sends it himself; never contact a guest directly.
  5. Ready-to-use Instagram Story text: 2 short lines plus "Read the full story" for a link sticker pointing to the article URL + `?utm_source=instagram&utm_medium=story&utm_campaign=winner`.
