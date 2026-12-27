# Weekly clip engine: how it works

Goal (growth playbook, Dec 2026; volumes updated 18 Dec 2026): more clips, every day, on the Just Start TikTok and YouTube clips accounts, plus banger-bank reposts and guest clip packs.
Runs every Sunday evening as the cloud task "Weekly clip engine" (Europe/London). Each run fills the WINDOW: every day from tomorrow up to and including
the first Sunday that is at least 6 days after tomorrow. A Sunday run therefore fills Monday to Sunday; an extra run on another day also covers the days before that.

Accounts (from `opusclip_list_social_accounts`):
- TikTok @juststartpodcastc: `6aaa7b1996d07d13229a97b4`
- TikTok @timchaseclips: `6aaa78a9a8b96806f6b583c3`
- TikTok @foundermotivation: `6aaa61da168b51ac2aa6b360`
- TikTok @brightonentrepren (Brighton Entrepreneurs, added 18 Dec 2026): `6b22dbd960e3df115edbc352`
- YouTube Tim Chase channel (Shorts): `6aaaced07b127417ad6b5713`, mediaType `short`, privacy `public`
- YouTube Just Start Pod (the podcast's clips channel, added 18 Dec 2026): `6b254e040d3b262745788efc`, mediaType `short`, privacy `public`
Never post to @timchasestriver or StriveAid (@striveaid.official) from this task, and never post clips to LinkedIn
(Tim, 12 Dec 2026: LinkedIn gets articles only, see LINKEDIN.md).
**Instagram is no longer filled by this task (Tim, 18 Dec 2026).** Both Instagram accounts (@timchasetc, @just.startpod) get one Reel a day:
the best-performing TikTok from the day before, queued by the daily winner task (WINNERS.md step 4). Don't add Instagram posts here; leave any already booked.

Tim chose automatic posting, approved once a week. The OpusClip connector can't post without the app's confirmation, so every post in the window
goes in ONE `opusclip_publish_or_schedule_multiple_posts` call (up to 100 posts). Tim confirms the whole week with one tap.
Only if the window needs more than 100 new posts, split it into two calls (first half of the window, then the rest) and give both links.
If OpusClip refuses a multi-clip call (some workspaces allow one clip per call), queue nothing further and say so in the summary.

## Target for each day in the window (Tim, 18 Dec 2026)
- 3 TikToks a day on EACH of the four TikTok accounts (12 a day), at these UK times:
  - @juststartpodcastc: 12:00, 17:00, 20:00
  - @timchaseclips: 10:00, 15:30, 19:30
  - @foundermotivation: 08:00, 16:00, 21:30 (founder and mindset clips suit it best)
  - @brightonentrepren: 07:30, 12:30, 18:30 (founder, business and mindset clips suit it best)
- 2 YouTube Shorts a day on EACH YouTube channel (4 a day):
  - Tim Chase channel: 16:30, 19:00 (Tim, 27 Dec 2026: was 13:00, 19:00. Shorts posted 16:00 to 19:00 had a median of about 920 views against about 270 around midday, 1-24 Dec.
    Never fill a midday slot here. A pre-booked 14:00 Short that has not been moved to 16:30 still counts as one of the 2: then add only the 19:00.)
  - Just Start Pod: 11:00, 18:00
- Posts already scheduled count towards the target, including the pre-booked daily 14:00 batch (one clip to @juststartpodcastc, @timchaseclips,
  @foundermotivation and YouTube, booked to the end of April 2027). Check `opusclip_list_scheduled_posts` for the whole window (startAt/endAt)
  and only add enough to reach 3 a day per TikTok account and 2 a day per YouTube channel; drop the planned slot nearest to an existing post.
  Keep 2 hours between any two posts on one account; move a slot if it clashes. Count per account with `post_account_id` in
  `opusclip_list_scheduled_posts` (every page), never per platform: the two YouTube channels are separate targets of 2 a day each. In the
  week of 21 Dec 2026 Just Start Pod got 3 to 4 a day and Tim Chase 0 to 1. Only if that field is missing, count from `clips-log.json` (field `account`).
- **Different clips per account:** each account's posts are its OWN clips. Never put the same clip on two TikTok accounts within 7 days of each other,
  and never on both YouTube channels within 7 days (the copies compete and can be treated as duplicate content).
- **Aliadière launch week (17–24 Dec 2026):** at least 2 of the 3 TikToks on @juststartpodcastc and 1 of the 2 Shorts on each channel come from the
  Aliadière project (P3091609OaIp). Each caption ends with "Full episode on YouTube now". From 17 Dec, Shorts descriptions also link juststartpodcast.com/guests/jeremie-aliadiere.
- **@juststartpodcastc stall check (Tim, 27 Dec 2026), each week before planning:** in `tiktok-videos.json`, take this account's videos posted in the 10 days
  before the latest `checked` date, leaving out those under 3 days old at that check. If there are at least 8 and half or more have under 300 views, plan 2 a day for this
  account only (17:00 and 20:00) instead of 3, and say so in the summary with the count. Otherwise keep 3. If the data is older than 7 days or there are too few videos,
  keep 3 and say the check could not be done. Never cancel posts already booked. The other three TikTok accounts stay at 3.
- Review: Tim will review this posting strategy around 18 Jan 2027 (a scheduled review task compares views per post per account).

## Picking clips
Use only the podcast projects listed in ARTICLES.md. For each slot, choose the best unused clip:
- Not posted to that platform before. Check `opusclip_list_scheduled_posts` with each projectId and compare clip_id per platform.
  A clip that has only been on TikTok can still go on YouTube Shorts, and the other way round (Tim, 11 Dec 2026). Jérémie Aliadière's clips
  have only been on @juststartpodcastc, so all of them are available for Shorts.
  Also skip any clip posted to the same platform in the last 14 days, so the same moment never appears twice in a fortnight on one account.
- 25 to 90 seconds long, and clearly the guest speaking (read it with `opusclip_describe_clip`; skip clips that are mostly Tim asking a question).
- **Strong opening (Tim, 27 Dec 2026):** read the first line of the clip's transcript. Between clips of similar rank, choose the one that opens on a surprising claim, a tension,
  a number or a clear stake; pass over clips that open on small talk, filler or a slow set-up. Start the caption with the strongest line the guest actually says in the clip.
- Prefer higher score, and clips Tim hearted (`favorited: true` in `opusclip_list_clips`). See "Using the whole library" below for the order to pick in.
- Mix the guests: never two clips from the same guest back to back on one account, at most 2 a day per guest (launch week excepted), and spread each guest across the week.
- **Signature question series:** any clip where the guest answers "What does that phrase just start mean to you?" (search clip transcripts
  for "just start mean") gets priority and the caption opens "What does Just Start mean to <guest first name>?". Log it in `clips-log.json` with `"series": "just-start-means"`.
- **Never post:** a clip that names a child, or gives a child's age, club or school; a clip whose hook is someone's injury, illness, death, abuse
  or a crime; a clip that only makes sense with context it doesn't include.

## Hook and edit test, 28 Dec 2026 to 17 Jan 2027 (Tim, 27 Dec 2026)
Tim wants the 18 Jan 2027 review to show which hooks and which edits work. So every new TikTok and Short queued in this period is tagged in its `clips-log.json` entry.
Tag what is really in the clip (`opusclip_describe_clip` transcript and length, `opusclip_get_clip_tracks`); never guess. Leave a field out if it can't be read.
- `"opening_line"`: the first sentence actually spoken in the clip.
- `"hook_type"`: ONE of `bold-claim`, `personal-story`, `confession`, `question`, `number`, `conflict`, `advice`, `famous-name`, `slow-start` (filler or small talk first). Judge the first 3 seconds or so.
- `"caption_hook_type"`: the same list, for the first line of the caption or title.
- `"topic"`: ONE of `starting-up`, `failure`, `money`, `football-career`, `fatherhood`, `mental-health`, `mindset`, `other`.
- `"length_sec"`: whole seconds.
- `"screen_text"`: true if `opusclip_get_clip_tracks` lists `TextOverlayTrack`, otherwise false.
**The edit test is on-screen text only (one change at a time).** On each TikTok account aim for about half the week's new clips with on-screen text and half without, spread evenly
over guests, topics and time slots. Get there first by choosing clips that already have it or not. If an account is still short of clips with text, add it to at most 2 clips per account
per week (8 in total): `opusclip_duplicate_clip`, then `opusclip_edit_clip_auto_headline` on the copy, never on the original. Log the copy with `"original_clip_id"` and `"edit_test": true`.
Wait for the render, and check the text only uses the guest's meaning and passes every safety rule. If an edit fails, or needs extra credits or an upgrade, use the original clip and say so.
Don't change caption style, emojis or layout in this period. Everything else in this file still applies: quality and safety come before balance.
Add one line to the summary: clips queued with and without on-screen text per account, and the hook types used.

**Playbook:** from 18 Jan 2027, if `PLAYBOOK.md` exists in the repo root, read it and follow it when choosing clips, openings and edits. It never overrides the safety rules, daily numbers or times.
**Sunday 17 Jan 2027 run:** check `list_triggers` for an enabled scheduled task called "Clips for 19-24 Jan (after review)". Only if it exists, queue Monday 18 Jan and nothing later,
because that task fills 19 to 24 Jan using the playbook. If it doesn't exist, queue the normal full window.
**18 Jan review:** make the same check before telling Tim about that evening's clip task. If it doesn't exist, say instead that the clips for 19 to 24 Jan were queued on Sunday, before the playbook,
and that he can reply in chat to have them swapped.

## Captions
- TikTok `title`: one hook line taken from what the guest actually says, then one short line of context, then 3–5 relevant hashtags including #juststartpodcast. Under 150 characters before the hashtags.
- YouTube Short `title`: a hook from the guest's words, ending " #shorts", under 100 characters. `description`: 1–2 sentences on who the guest is, "Full episode and transcript: juststartpodcast.com/guests/<slug>", then 3 hashtags.
- @timchaseclips / @foundermotivation / @brightonentrepren: same format as the @juststartpodcastc caption, with a different first line
  if the clip has been on another account.
- Use only what the guest says. Never invent quotes or facts. British English, no hype words.

## Banger bank reposts (`banger-bank.json`)
The daily TikTok winner task (WINNERS.md step 3) adds every video on the four TikTok clip accounts with at least 2x typical views, posted at least 7 days ago.
- At most ONE banger-bank repost a day (and 3 a week), in a TikTok slot on the account it first did well on, and only for an entry whose `posted` date is at least 90 days ago and whose `reposted` is empty.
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
   This is the main source for the YouTube Shorts and the smaller TikTok accounts.
3. **Untested, new to this account:** by OpusClip score.
4. **Recycle a proven clip** on an account it has already been on, only if: ratio 1.5+, last on that account 60+ days ago, re-edited with a new opening
   (`opusclip_duplicate_clip` + `opusclip_edit_clip_auto_headline`) and a caption whose first line differs. Log `"repost": true`. (Banger-bank 2x clips also follow the banger-bank rules above.)
5. **Never** reuse a clip with ratio under 0.7 (it was tested and didn't land) unless the account it goes to has never had it and it scores 95+.
If no clip qualifies for a slot, leave it empty rather than post a weak repeat, and say so.
- Never put the same clip on two TikTok accounts within 7 days of each other (TikTok treats it as duplicate content and the copies compete).
  The existing 14:00 batch does this; count those posts but don't add more like them.
- Clips under 25 seconds (16 of them) are not for the feed: list the best 3 in the summary as Instagram Story teasers Tim can post by hand.
- Summary line (always): "Clips not yet used per channel: @juststartpodcastc N, @timchaseclips N, @foundermotivation N, @brightonentrepren N, Shorts (Tim Chase) N, Shorts (Just Start Pod) N."
  When any account will run out of fresh clips within 4 weeks at its current pace, name it and say so plainly (that account then moves to proven re-edits, step 4, or needs new episodes).

## Log and report
- Append every queued post to `clips-log.json`: `{date, publish_at, platform, account, project_id, clip_id, caption, series?, repost?}`. Commit "Clips: <date>" and push.
- Finish with a short summary for Tim's phone:
  1. ONE line first: "Tap to approve this week's N clips: <approval_url>".
  2. Then one line per day: the date, then each post's time, account, guest and hook, kept short.
  3. Any clip pack (links, captions, forward message).
  4. Anything skipped, and why.
If OpusClip can't be reached, queue nothing and say so.
