# Weekly clip engine: how it works

Goal (growth playbook, Dec 2026): more clips, every day, on the Just Start clips accounts, plus banger-bank reposts and guest clip packs.
Runs every Sunday evening as the cloud task "Weekly clip engine" (Europe/London). Each run fills the WINDOW: every day from tomorrow up to and including
the first Sunday that is at least 6 days after tomorrow. A Sunday run therefore fills Monday to Sunday; an extra run on another day also covers the days before that.

Accounts (from `opusclip_list_social_accounts`):
- TikTok @juststartpodcastc: `6aaa7b1996d07d13229a97b4`
- YouTube (Tim Chase channel, Shorts): `6aaaced07b127417ad6b5713`, mediaType `short`, privacy `public`
- Instagram @timchasetc (Reels): `6b169c46a928f653ba4e7651`, subAccountId `17841425331400998`, mediaType `reel`
- TikTok @timchaseclips: `6aaa78a9a8b96806f6b583c3`
- TikTok @foundermotivation: `6aaa61da168b51ac2aa6b360`
- Instagram @just.startpod (the podcast's own Instagram, added 12 Dec 2026): `6b1c44184b47b7f71721e224`, subAccountId `17841461533020408`, mediaType `reel`
Tim asked (11 Dec 2026) to use every channel for podcast clips. Never post to @timchasestriver or StriveAid from this task, and never post clips to LinkedIn
(Tim, 12 Dec 2026: LinkedIn gets articles only, see LINKEDIN.md).

Tim chose automatic posting, approved once a week. The OpusClip connector can't post without the app's confirmation, so every post in the window
goes in ONE `opusclip_publish_or_schedule_multiple_posts` call (up to 100 posts). Tim confirms the whole week with one tap.
If OpusClip refuses a multi-clip call (some workspaces allow one clip per call), queue nothing further and say so in the summary.

## Target for each day in the window
- TikTok @juststartpodcastc: 3 posts a day at 12:00, 17:00 and 20:00 UK time.
- YouTube Shorts: 2 a day at 13:00 and 19:00 UK time.
- Daily cross-post: 1 clip a day at 18:30 UK time, posted to Instagram @timchasetc (Reel), @timchaseclips and @foundermotivation together.
  Use a clip that none of those three accounts has had (Instagram and the two TikToks), and that isn't on @juststartpodcastc that week.
  The daily winner task also posts a Reel most days, so keep this to one a day.
- Extra per-account clips (Tim, 12 Dec 2026: reuse the library on every channel). Each of these is its OWN clip, not shared with another account that day:
  - TikTok @timchaseclips: +1 a day at 10:00 UK. TikTok @foundermotivation: +1 a day at 21:30 UK (founder and mindset clips suit it best).
  - A clip the account hasn't had, picked with "Using the whole library" below. Clips that did well on @juststartpodcastc are the first choice.
  - Don't give @timchaseclips and @foundermotivation the same clip within 7 days of each other.
- Instagram @just.startpod: 2 Reels a day at 12:30 and 19:30 UK time (the podcast's main Instagram, run like a big-show clips page: every day, the guest's
  best line first). Rules on top of "Picking clips" below:
  - Never a clip that has been on ANY Instagram account (@timchasetc included) or is booked for @timchasetc in the window, so the two pages never show the same moment.
  - Proven first: favour clips that beat typical views on TikTok (`banger-bank.json`, `winners.json`) before untested ones.
  - One of the two Reels each day should be football (Aliadière, Samu Mura, or any football story), the other founder or mindset, so the page serves both audiences.
  - `opusclip_list_scheduled_posts` can't tell the two Instagram accounts apart, so count @just.startpod's existing posts from `clips-log.json` (account `@just.startpod`).
  - Caption: the guest's line in quotes, one sentence on who they are and the moment, "Full episode on YouTube, link in bio." (launch week: "Full episode on YouTube now, link in bio."),
    then 5–7 hashtags including #juststartpodcast. Add "Follow for a new Just Start moment every day." to at most one post a day.
- Posts already scheduled count towards the target. Check `opusclip_list_scheduled_posts` for the whole window (startAt/endAt) and only add enough to reach 3 TikToks + 2 Shorts + 2 @just.startpod Reels each day.
  Keep 2 hours between any two posts on one account; move a slot if it clashes.
- **Aliadière launch week (17–24 Dec 2026):** at least 2 of the 3 TikToks and 1 of the 2 Shorts come from the Aliadière project (P3091609OaIp).
  Each caption ends with "Full episode on YouTube now". From 17 Dec, the Shorts description also links juststartpodcast.com/guests/jeremie-aliadiere.

## Picking clips
Use only the podcast projects listed in ARTICLES.md. For each slot, choose the best unused clip:
- Not posted to that platform before. Check `opusclip_list_scheduled_posts` with each projectId and compare clip_id per platform.
  A clip that has only been on TikTok can still go on YouTube Shorts, and the other way round (Tim, 11 Dec 2026). Jérémie Aliadière's clips
  have only been on @juststartpodcastc, so all of them are available for Shorts.
  Also skip any clip posted to the same platform in the last 14 days, so the same moment never appears twice in a fortnight on one account.
- 25 to 90 seconds long, and clearly the guest speaking (read it with `opusclip_describe_clip`; skip clips that are mostly Tim asking a question).
- Prefer higher score, and clips Tim hearted (`favorited: true` in `opusclip_list_clips`). See "Using the whole library" below for the order to pick in.
- Mix the guests: never two clips from the same guest back to back on one account, at most 2 a day per guest (launch week excepted), and spread each guest across the week.
- **Signature question series:** any clip where the guest answers "What does that phrase just start mean to you?" (search clip transcripts
  for "just start mean") gets priority and the caption opens "What does Just Start mean to <guest first name>?". Log it in `clips-log.json` with `"series": "just-start-means"`.
- **Never post:** a clip that names a child, or gives a child's age, club or school; a clip whose hook is someone's injury, illness, death, abuse
  or a crime; a clip that only makes sense with context it doesn't include.

## Captions
- TikTok `title`: one hook line taken from what the guest actually says, then one short line of context, then 3–5 relevant hashtags including #juststartpodcast. Under 150 characters before the hashtags.
- YouTube Short `title`: a hook from the guest's words, ending " #shorts", under 100 characters. `description`: 1–2 sentences on who the guest is, "Full episode and transcript: juststartpodcast.com/guests/<slug>", then 3 hashtags.
- Instagram Reel caption: the hook, one sentence on who the guest is and the moment, "Full episode on YouTube, link in bio." (in launch week:
  "Full episode on YouTube now, link in bio."), then 5–7 hashtags including #juststartpodcast.
- @timchaseclips / @foundermotivation: same format as the @juststartpodcastc caption.
- Use only what the guest says. Never invent quotes or facts. British English, no hype words.

## Banger bank reposts (`banger-bank.json`)
The daily TikTok winner task (WINNERS.md step 5b) adds every @juststartpodcastc video with at least 2x typical views, posted at least 7 days ago.
- At most ONE banger-bank repost a day (and 3 a week), in the 17:00 TikTok slot, and only for an entry whose `posted` date is at least 90 days ago and whose `reposted` is empty.
- Re-edit before reposting: `opusclip_duplicate_clip`, then give it a new hook (`opusclip_edit_clip_auto_headline`, or a new opening line in the caption).
  The repost needs a different first line from the original.
- Set `reposted` to the date and the new clip_id in `banger-bank.json`.

## Guest clip packs (`clip-packs.json`)
When a guest in `guests.json` has a `release_date` inside the window, and `clip-packs.json` has no pack for them yet:
- Pick that episode's 5 best clips (same rules as above), export each with `opusclip_export_clip` (poll until ready) and write a ready-to-post caption for each.
- Add `{guest, date, clips: [{clip_id, export_url, caption}]}` to `clip-packs.json`.
- In the summary, give Tim the 5 download links and captions, and a short WhatsApp message in his voice he can forward to the guest.
  It should ask the guest to post a clip on release day, tag @juststartpodcastc and link juststartpodcast.com/guests/<slug>?utm_source=guest&utm_medium=referral&utm_campaign=episode.
  Tim sends it himself; never contact a guest directly.

## Using the whole library (Tim, 12 Dec 2026: "we have 200+ clips, make sure we use them as best we can")
The six episodes have ~245 clips. Audit on 12 Dec 2026: 44 had never been posted anywhere, 196 had never been on Instagram, 221 never on LinkedIn,
while TikTok and YouTube are nearly fully used or booked (a daily 14:00 post of one clip to @juststartpodcastc, @timchaseclips, @foundermotivation
and YouTube already runs to the end of April 2027). Counted per channel, there is still plenty: on 12 Dec 2026, usable clips (25s+) not yet posted
or booked were about 39 for @juststartpodcastc, 100 each for @timchaseclips and @foundermotivation, 85 for YouTube Shorts, 220 for @timchasetc, 213 for @just.startpod
and 221 for LinkedIn. Every clip should reach every channel it suits before anything is repeated (LinkedIn excepted: no clips go there at all, see LINKEDIN.md). For each slot, pick in this order:
1. **Never posted anywhere** (and passes every safety rule): these go first, best score first.
2. **Proven elsewhere, new to this account:** clips with `ratio` of 1.5 or more in `clip-performance.json` (TikTok views against typical), best ratio first.
   This is the main source for @just.startpod, the @timchasetc cross-post and YouTube Shorts.
3. **Untested, new to this account:** by OpusClip score.
4. **Recycle a proven clip** on an account it has already been on, only if: ratio 1.5+, last on that account 60+ days ago, re-edited with a new opening
   (`opusclip_duplicate_clip` + `opusclip_edit_clip_auto_headline`) and a caption whose first line differs. Log `"repost": true`. (Banger-bank 2x clips also follow the banger-bank rules above.)
5. **Never** reuse a clip with ratio under 0.7 (it was tested and didn't land) unless the account it goes to has never had it and it scores 95+.
If no clip qualifies for a slot, leave it empty rather than post a weak repeat, and say so.
- Never put the same clip on two TikTok accounts within 7 days of each other (TikTok treats it as duplicate content and the copies compete).
  The existing 14:00 batch does this; count those posts but don't add more like them.
- Clips under 25 seconds (16 of them) are not for the feed: list the best 3 in the summary as Instagram Story teasers Tim can post by hand.
- Summary line (always): "Clips not yet used per channel: @juststartpodcastc N, @timchaseclips N, @foundermotivation N, Shorts N, @timchasetc N, @just.startpod N."
  When any account will run out of fresh clips within 4 weeks at its current pace, name it and say so plainly (that account then moves to proven re-edits, step 4, or needs new episodes).

## Log and report
- Append every queued post to `clips-log.json`: `{date, publish_at, platform, project_id, clip_id, caption, series?, repost?}`. Commit "Clips: <date>" and push.
- Finish with a short summary for Tim's phone:
  1. ONE line first: "Tap to approve this week's N clips: <approval_url>".
  2. Then one line per day: the date, then each post's time, account, guest and hook, kept short.
  3. Any clip pack (links, captions, forward message).
  4. Anything skipped, and why.
If OpusClip can't be reached, queue nothing and say so.
