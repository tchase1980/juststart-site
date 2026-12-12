# The Fan Line: weekly newsletter procedure

A free weekly email from Tim Chase and Eleanor Hall, out every Friday.
Three parts: fan engagement campaigns that worked, the online abuse athletes face, and one practical lesson.
Readers: founders, marketers, club and brand people, football fans. Tone: warm, direct, British English, no hype.

## 1. Research (last 7 days, Monday to Thursday of this week)
Search the web thoroughly (at least 8 searches, run separately per topic) for:
- **What worked with fans:** fan engagement campaigns, activations, content series, community or membership ideas from clubs, leagues, athletes and sports brands. Prefer football, then other sport. Pick 2 or 3 that are genuinely new this week and where you can say *why* it worked.
- **The other side of the feed:** online abuse of athletes, coaches and officials: new cases where the athlete has spoken publicly, arrests, charges, sentences, platform or regulator action (Ofcom, UK Football Policing Unit, FIFA/UEFA protection services), new research or data (Kick It Out, PFA, Signify). Pick 2 to 4.
- If a week is thin on brand-new items, it's fine to include one item from the last month, and say so.

Rules:
- Only report what reputable sources say (clubs, leagues, police, CPS, regulators, BBC/Sky/Guardian/AP/Reuters/PA, trade press like The Drum, Campaign, SportBusiness). Every item needs a working source link.
- Never quote or reproduce the abusive messages. Describe them ("racist messages", "threats") without repeating them.
- Name athletes only if they spoke publicly or were named by police/club/court. Never name or speculate about anonymous abusers who haven't been charged. Never mention children.
- Don't lead with injury, illness, death or self-harm stories. If abuse relates to mental health, keep it factual and short.
- Paraphrase. At most one short quote (under 15 words) per source.
- Stay politically neutral. No opinions on politicians.

## 2. Write the issue
Create `newsletter/issues/<friday-date>.json` following `newsletter/issues/2026-12-11.json` exactly:
- `number`: previous issue number + 1.
- `title`: a sharp headline linking the week's two sides (under 80 characters).
- `subject`: `The Fan Line #<n>: <two or three hooks>` (under 90 characters). `preview`: one sentence, under 140 characters.
- `intro`: 1 or 2 short paragraphs in Tim's voice ("Eleanor and I"), referencing something real from this week. No filler.
- `sections`: "What worked with fans" (each item with a `takeaway`) and "The other side of the feed" (no takeaway).
- `action`: "One thing to steal this week": one concrete, practical lesson drawn from this issue.
- `from_the_show`: a related Just Start article from `articles.json` (link `https://juststartpodcast.com/episodes/<slug>`) with one linking sentence. Rotate so the same article isn't used two weeks running.
- `linkedin`: a LinkedIn post in Tim's voice: strong first line, 4 to 7 short lines on the week's best item from each side, then "Read it and sign up free:" with the web issue link plus `?utm_source=linkedin&utm_medium=social&utm_campaign=newsletter`, then at most 3 hashtags.
Length target: 600 to 900 words of body copy.

## 3. Publish
Run `python3 tools/build_site.py` (it builds the web issue, the email version `newsletter/email/<date>.html`, the archive page and the sitemap). Commit "The Fan Line #<n>" and push to main.

## 4. LinkedIn (needs Tim's approval)
Tim's LinkedIn rule (12 Dec 2026): posts go out only Tuesday to Thursday, one a day, and only clips that performed really well. The newsletter's post takes the following Tuesday. Pick a Just Start clip that fits this week's theme from the OpusClip projects listed in ARTICLES.md, with TikTok views at least 2x typical (`ratio` 2.0+ in `clip-performance.json` or listed in `banger-bank.json`), never one already on LinkedIn (check `opusclip_list_scheduled_posts`). If none fits, skip the LinkedIn post and say so. Queue it with `opusclip_schedule_publish`, publishAt next Tuesday 08:30 UK (if Tuesday already has a LinkedIn post, skip), on Tim's personal LinkedIn (account `6b16955117be56e6fa403d0c`, sub-account `urn:li:person:XylIkxZzas`), with a short `title` and the `linkedin` text as `description`. Never post to the Striver, TruChallenge or Equip pages. Never approve anything yourself.

## 5. Email (needs Tim's approval)
The computer task "Fan Line: Kit draft" opens Kit in Tim's Chrome later on Friday morning, creates a broadcast draft from `https://juststartpodcast.com/newsletter/email/<date>.html` with the `subject` and `preview`, and leaves it unsent for Tim to review and send.

## 6. Log
Append `{date, number, title, linkedin_approval_url}` to `newsletter/log.json`, commit and push.
