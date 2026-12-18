# TikTok winners: how it works

Since 18 Dec 2026 (Tim's decision) there are two parts:

- **Daily Instagram winner.** Every day, the best-performing TikTok posted the day before, across all four Just Start TikTok clip accounts,
  goes out as a Reel on BOTH Instagram accounts (@timchasetc and @just.startpod). No article is written for it.
- **Weekly top 3 articles.** Every Monday, the three best-performing clips of the previous week (Monday to Sunday) each get a new website article.
  These replace the old one-article-a-day winner article.

Read ARTICLES.md as well: the article part follows it.

TikTok clip accounts (all posted via OpusClip, see CLIPS.md): @juststartpodcastc, @timchaseclips, @foundermotivation, @brightonentrepren.
Never use @timchasestriver or @striveaid.official here.

Instagram accounts:
- @timchasetc: account `6b169c46a928f653ba4e7651`, sub-account `17841425331400998`, mediaType `reel`
- @just.startpod: account `6b1c44184b47b7f71721e224`, sub-account `17841461533020408`, mediaType `reel`

## 1. Read TikTok views (needs Tim's Chrome; the computer task "Daily Just Start winner")

For each of the four accounts, open https://www.tiktok.com/@<handle> in a Claude in Chrome tab (Latest), collect every video's URL (`/video/<id>`)
and view count (scroll until no more load), and roughly how many days ago it was posted. Pass the data on as text, one video per line:
`account | URL | views | days since posted (or ?)`. If Chrome isn't connected or TikTok won't load, stop and report that.

## 2. Match videos to OpusClip clips

Call `opusclip_list_scheduled_posts` with a date window covering the videos (one wide call, page through with the cursor) and match each video
to the post whose `post_url` contains its video ID. That gives `project_id`, `clip_id` and the exact publish date. Only count clips from the
podcast projects listed in ARTICLES.md. Skip videos that can't be matched.

## 3. Performance data (every video, every day)

- Typical views for an account = the median views of that account's last 30 videos. Accounts differ a lot in size, so performance is
  always compared as **ratio = views / that account's typical views** (2 decimals), never raw views across accounts.
- `tiktok-videos.json`: `videos[<tiktok_url>] = {account, project_id, clip_id, posted (YYYY-MM-DD), views, typical_views, ratio, checked (today)}` for every matched video. Overwrite the numbers each day.
- `clip-performance.json` (used by the clip engine, CLIPS.md): for each clip_id posted at least 2 days ago, keep the entry with the HIGHEST ratio across accounts:
  `clips[<clip_id>] = {project_id, account, tiktok_url, views, typical_views, ratio, checked}`.
- `banger-bank.json`: every video with at least 2x its account's typical views, posted at least 7 days ago, not already there:
  `{account, tiktok_url, views, typical_views, posted, project_id, clip_id, reposted: ""}`. The clip engine reposts these after 90 days.

## 4. Daily Instagram winner (the cloud task "Just Start winner: publish")

- Candidates = matched videos posted YESTERDAY (Europe/London) on any of the four accounts. Best = highest ratio.
- **No guest two days running:** skip any candidate whose guest (from the project, ARTICLES.md table) is the same as the previous day's entry in
  `ig-winners.json`. Go down the list until one fits.
- Also skip a clip that has already been on either Instagram account (check `ig-winners.json`, `clips-log.json` and `opusclip_list_scheduled_posts`),
  and any clip that breaks the safety rules in CLIPS.md. If nothing posted yesterday qualifies, use the best-ratio video from the last 3 days that does, and say so.
- Queue it on BOTH Instagram accounts in ONE `opusclip_publish_or_schedule_multiple_posts` call with publishAt today at 18:30 UK, so Tim gets a single approval link.
  Caption: one hook line from what the guest says, one or two short sentences on who they are and the moment, "Full episode on YouTube, link in bio.",
  then 5 to 7 hashtags including #juststartpodcast. Give @just.startpod a slightly different first line from @timchasetc. Never try to approve anything yourself.
- Never queue anything to LinkedIn (Tim, 12 Dec 2026: LinkedIn gets articles only, see LINKEDIN.md).
- Log `{date, account, tiktok_url, views, typical_views, ratio, project_id, clip_id, guest}` in `ig-winners.json`. Commit and push.
- Summary for Tim's phone: the approval link first (time-sensitive), then the clip, its account, views vs typical, the guest, and 2 lines of Instagram Story text.

## 5. Weekly top 3 articles (the cloud task "Weekly top 3 articles", Monday morning)

- Candidates = videos in `tiktok-videos.json` posted in the previous Monday-to-Sunday week. Rank by ratio (if one clip was on several accounts, use its best ratio).
- Pick the top 3 distinct clips that pass these rules (check `articles.json`):
  - the clip has no article yet;
  - at most 2 of the 3 from one guest;
  - never a clip whose story an existing article already tells (compare its transcript with each article's `topics` and title).
  If fewer than 3 qualify, write as many as do and say so.
- Write each article following ARTICLES.md steps 2 to 8 (same template and quality bar), with `"winner": true` in its `articles.json` entry.
- Append `{date, account, tiktok_url, views, typical_views, ratio, project_id, clip_id, article_slug}` to `winners.json`, commit and push.
- Summary for Tim: the 3 articles (title, link, the clip's account, views vs typical), and for each a short message Tim can forward to the guest
  with the article link + `?utm_source=guest&utm_medium=referral&utm_campaign=winner`. Tim sends it himself; never contact a guest directly.
  The LinkedIn articles task shares these on Tuesday to Thursday (LINKEDIN.md: newest winner article first).
