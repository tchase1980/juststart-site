# Weekly TikTok winner: how it works

Every Monday, find the best-performing Just Start clip on TikTok from the past week and promote it:
a website article, an Instagram Reel, a LinkedIn post, and Instagram Story text for Tim.
Read ARTICLES.md as well: the article part follows it.

## 1. Read TikTok views (needs Tim's Chrome)

- Open https://www.tiktok.com/@juststartpodcastc in a new Claude in Chrome tab, sorted by Latest.
- With the page's own links, collect each video's URL (`/video/<id>`) and its view count for the videos posted in the last 30 days. A short `javascript_tool` script that reads the grid's `a[href*="/video/"]` links and the view-count text inside each one is the quickest way. Scroll to load more if needed.
- If Chrome isn't connected or TikTok won't load, stop and report that, so Tim can run it later.

## 2. Pick the winner

- Typical views = the median of the last 30 videos.
- Candidates = videos posted 3 to 10 days ago that are not already in `winners.json`.
- Winner = the candidate with the most views, if it has at least 2x typical views.
  If none reaches 2x, take the best candidate only if it reaches 1.5x. Otherwise there is no winner this week: report the top 3 with their views and stop.

## 3. Match it to the OpusClip clip

- Call `opusclip_list_scheduled_posts` with a date window covering the last 14 days and find the post whose `post_url` contains the winner's video ID. That gives `project_id` and `clip_id`.
- Only promote clips from the podcast projects listed in ARTICLES.md.

## 4. Website article

- If `articles.json` already has this `clip_id`, reuse that article: set `"winner": true` on its entry.
- Otherwise write a new article following ARTICLES.md steps 2 to 8, adding `"winner": true` to its `articles.json` entry. Publish it before step 5 so the link works.

## 5. Queue the social posts in OpusClip

Opus returns an `approval_url` for each post. Nothing goes out until Tim approves it in the OpusClip app.

- **Instagram Reel (@timchasetc):** account `6b169c46a928f653ba4e7651`, sub-account `17841425331400998`. If `opusclip_list_social_accounts` still lists it, call `opusclip_create_post_task` with the clip, mediaType `reel`, and a caption: one hook line from the clip, two short sentences of context, "Full story at juststartpodcast.com (link in bio)" (the bio link is already tracked, see TRACKING.md), then 5 to 8 relevant hashtags. If Instagram isn't connected, skip this and say so in the summary.
- **LinkedIn (Tim's personal profile):** account `6b16955117be56e6fa403d0c`, sub-account `urn:li:person:XylIkxZzas`. Call `opusclip_create_post_task` with the clip. Write the text in Tim's voice as a founder (host of Just Start, founder of Striver): one strong opening line, 3 to 5 short lines on the lesson for founders and leaders, then "Full article: <article URL>?utm_source=linkedin&utm_medium=social&utm_campaign=winner" (see TRACKING.md). No hashtag walls: 3 hashtags at most. Put the title in `title` and the full post in `description`. Never post to the Striver, TruChallenge or Equip Recruitment pages.

## 6. Log and report

- Append `{date, tiktok_url, views, typical_views, project_id, clip_id, article_slug}` to `winners.json`, commit and push.
- Finish with a short summary for Tim:
  1. The winning clip, its views and typical views.
  2. The article link.
  3. The approval links for the Instagram Reel and LinkedIn post.
  4. Ready-to-use Instagram Story text: 2 short lines plus "Read the full story" for a link sticker pointing to the article URL + `?utm_source=instagram&utm_medium=story&utm_campaign=winner`.
