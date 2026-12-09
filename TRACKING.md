# Link tracking (Google Analytics G-BXKBD9HYJM)

Every link to juststartpodcast.com that we post anywhere carries UTM tags, so
Analytics (Reports → Acquisition → Traffic acquisition, "Session source / medium"
and "Session campaign") shows where visitors came from.

## Bio links (short links, set up in `_redirects`)
| Where | Use this link |
|---|---|
| TikTok @juststartpodcastc | juststartpodcast.com/tiktok |
| TikTok @timchasestriver | juststartpodcast.com/tim-tiktok |
| TikTok @foundermotivation | juststartpodcast.com/founder |
| TikTok @timchaseclips | juststartpodcast.com/clips |
| TikTok @striveaid.official | juststartpodcast.com/striveaid |
| Instagram @timchasetc | juststartpodcast.com/instagram |
| Instagram @itseleanorhall | juststartpodcast.com/eleanor |
| LinkedIn (Tim) | juststartpodcast.com/linkedin |
| YouTube descriptions | juststartpodcast.com/youtube |
| Spotify show notes | juststartpodcast.com/spotify |
| Trailers and on-screen links (goes straight to the Spotify show, not the website) | juststartpodcast.com/listen |

## Article links in posts (automations must use these)
Add to the article URL, with the right source and campaign:
`?utm_source=<instagram|linkedin|tiktok|youtube|newsletter>&utm_medium=social&utm_campaign=<daily-article|winner|news|rewind>`

Example: `https://juststartpodcast.com/episodes/daniel-gainsford?utm_source=linkedin&utm_medium=social&utm_campaign=winner`

- Instagram Story link stickers: `utm_source=instagram&utm_medium=story`.
- Newsletter: `utm_source=newsletter&utm_medium=email&utm_campaign=<issue-date>`.
- Links sent to a guest to share: `utm_source=guest&utm_medium=referral&utm_campaign=<winner|daily-article>`.
- Never add UTM tags to links inside the website itself (internal links, sitemap, canonical tags).
- Share buttons on articles add `utm_medium=share&utm_source=<network>` automatically.
