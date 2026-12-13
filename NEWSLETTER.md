# The Fan Line: weekly newsletter procedure

A free weekly email from Tim Chase and Eleanor Hall, out every Friday.
Since 13 Dec 2026 (Tim's decision) it is about **just starting**: young founders and new launches, sports tech, and one practical lesson. It no longer covers online abuse of athletes; never include abuse stories.
Readers: founders, marketers, club and brand people, football fans. Tone: warm, direct, British English, no hype.

## 1. Research (last 7 days, Monday to Thursday of this week)
Search the web thoroughly (at least 8 searches, run separately per topic) for:
- **Just started:** young founders (adults, 18+) launching or raising, athletes and creators turning founder, and cool new product launches from startups and tech companies, especially UK and European. Pick 2 or 3 where you can say what other founders can learn from it.
- **Sports tech watch:** new sports tech platforms and apps (fan engagement, creator and player-channel platforms, performance and data, ticketing, streaming), funding rounds, accelerators and club or athlete partnerships with startups. Pick 2 or 3.
- Start with this week's newsdesk articles (`articles.json` entries with `"section": "news"` from the last 7 days) and include the strongest, linking to the juststartpodcast.com article as well as the source.
- If a week is thin on brand-new items, it's fine to include one item from the last month, and say so.

Rules:
- Only report what reputable sources or the company's official announcement say (BBC, Reuters, FT, Guardian, TechCrunch, Sifted, UKTN, Tech.eu, SportBusiness, SportsPro, The Drum, Campaign, and similar). Every item needs a working source link.
- Attribute every funding figure, valuation or user number ("the company said…"). No investment advice and no hype.
- Never name or describe anyone under 18. Never mention children.
- If an item is about a direct competitor to Striver, say Tim founded Striver. Never promote Striver in the news sections.
- Paraphrase. At most one short quote (under 15 words) per source.
- Stay politically neutral. No opinions on politicians.

## 2. Write the issue
Create `newsletter/issues/<friday-date>.json` following `newsletter/issues/2026-12-11.json` exactly:
- `number`: previous issue number + 1.
- `title`: a sharp headline linking the week's best launch and best sports tech story (under 80 characters).
- `subject`: `The Fan Line #<n>: <two or three hooks>` (under 90 characters). `preview`: one sentence, under 140 characters.
- `intro`: 1 or 2 short paragraphs in Tim's voice ("Eleanor and I"), referencing something real from this week. No filler.
- `sections`: "Just started" and "Sports tech watch". Every item has a `takeaway` (one sentence: the lesson for anyone starting something) and `"takeaway_label": "The lesson"`.
- `action`: "One thing to steal this week": one concrete, practical lesson drawn from this issue.
- `from_the_show`: a related Just Start article from `articles.json` (link `https://juststartpodcast.com/episodes/<slug>`) with one linking sentence. Rotate so the same article isn't used two weeks running.
- `linkedin`: a LinkedIn post in Tim's voice: strong first line, 4 to 7 short lines on the week's best item from each section, then "Read it and sign up free:" with the web issue link plus `?utm_source=linkedin&utm_medium=social&utm_campaign=newsletter`, then at most 3 hashtags.
Length target: 600 to 900 words of body copy.

## 3. Publish
Run `python3 tools/build_site.py` (it builds the web issue, the email version `newsletter/email/<date>.html`, the archive page and the sitemap). Commit "The Fan Line #<n>" and push to main.

## 4. LinkedIn
No clip and nothing queued in OpusClip (Tim, 12 Dec 2026: LinkedIn clips stopped). The issue's `linkedin` text is posted with the web issue link on the following Tuesday by the computer task "LinkedIn: share Just Start articles" (see LINKEDIN.md).

## 5. Email (needs Tim's approval)
The computer task "Fan Line: Kit draft" opens Kit in Tim's Chrome later on Friday morning, creates a broadcast draft from `https://juststartpodcast.com/newsletter/email/<date>.html` with the `subject` and `preview`, and leaves it unsent for Tim to review and send.

## 6. Log
Append `{date, number, title}` to `newsletter/log.json`, commit and push.
