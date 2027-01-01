# Socials dashboard (private, unlisted)

https://juststartpodcast.com/dashboard/ — total views and views gained this week, month and year (per account, per group and for all channels combined), plus likes, followers and growth for Striver, Tim, Eleanor and Just Start.
Unlisted: noindex, not in the sitemap, disallowed in robots.txt. Anyone with the link can still open it.

Data: `dashboard/history.json` (one snapshot per day). Page: built by `tools/build_dashboard.py` (run by `tools/build_site.py`).

Daily flow (every day just after 9:00, UK time; needs Tim's computer on with Chrome open):
1. "Daily socials: collect" (Tim's computer, Chrome, 9:06 UK time) reads every account and fires "Daily socials: publish" with
   a JSON message: {"reach": {...handle: [videos, views]...}, "dashboard": {...account key: {followers, likes, posts, views}...}}.
2. "Daily socials: publish" (cloud) runs `python3 tools/update_stats.py '<reach>'`, `python3 tools/update_dashboard.py '<dashboard>'`,
   `python3 tools/build_site.py`, commits "Daily socials update" and pushes. Its summary (sent to Tim's phone shortly after collection) gives the
   headline numbers and changes and the dashboard link.

Account keys and where to read them (all in history.json):
- TikTok (`tt-<handle>`): fetch https://www.tiktok.com/@<handle> in a TikTok tab and read "followerCount", "heartCount" (likes),
  "videoCount" from the page HTML; views = sum of the grid's view counts after scrolling to the end.
- Instagram (`ig-<handle>`: ig-striver_app, ig-striver.football, ig-striver.brasil (both added 18 Dec 2026), ig-timchasetc, ig-itseleanorhall, ig-just.startpod; reach key "@just.startpod"): open the profile, read "<n> posts" and "<n> followers" from the header; views = sum of view counts on /reels/. ig-striver_app has about 1,260 reels and takes 6 to 10 minutes to scroll: allow 15, or its views stay frozen (they did from 11 to 30 Dec 2026).
- LinkedIn: Tim's profile (`li-timchase`) "<n> followers"; Striver page (`li-striver`) at https://www.linkedin.com/company/108337330/admin/dashboard/ "<n> followers".
- YouTube (`yt-tcchase`, `yt-strivertv`, `yt-juststartpodclips` = the Just Start Pod Shorts channel, added 24 Dec 2026): fetch https://www.youtube.com/@<handle>/about and read "<n> subscribers", "<n> videos", "<n> views" from the HTML. Take the channel totals from `subscriberCountText`, `videoCountText` and `viewCountText`: the page also lists view counts for single videos.
- Spotify (`sp-juststart`): no longer collected or shown. Podcast downloads were removed from the dashboard at Tim's request; past readings stay in history.json.
Eleanor's TikTok is `tt-itseleanorhall` (same handle as her Instagram, so in the "reach" JSON use "TikTok:@itseleanorhall" and "Instagram:@itseleanorhall").
To add an account, add it to the latest snapshot in history.json with a new key, and to the collect task.

Views lead the page (total views, views gained since yesterday/week/month/year, and the "Total views over time" chart); followers, posts and likes sit underneath.
Views gained are like-for-like: an account marked `"views_since": "<date>"` in a snapshot had its views re-based that day (the earlier read was incomplete), so that day's jump is not counted as growth. `update_dashboard.py` marks this automatically for jumps over 1.5x, except when followers rose 10%+ (and 10+) since the last reading with no more than 10 new posts: that is a post going viral, so the jump counts as growth.

Daily growth (Tim, 1 Jan 2027): views and followers gained by every channel on each of the last 7 reading days. `update_dashboard.py` records in `"read"` the day each field was last really read, so a channel that wasn't read shows a dash, not 0, and its next gain says how many days it covers. The top figures, brand cards and Day columns use the latest day on which at least half the channels were read, so a failed morning never shows as 0. TikTok `tt-brightonentrepren` was added the same day.

## Growth experiments (unlisted)
https://juststartpodcast.com/dashboard/experiments — the weekly experiment log from the growth playbook. Edit `dashboard/experiments.json`
(newest first; status planned, running or done; on done fill `result` and `decision`) and run `python3 tools/build_site.py`. Not linked from the
public site or from the partner-facing dashboard. Run one experiment at a time where possible so its effect can be seen.
