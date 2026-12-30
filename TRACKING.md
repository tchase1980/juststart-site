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

## Results tracked in Analytics (added 30 Dec 2026)
The script in `partials/analytics.html` sends these events from every page (Reports → Engagement → Events). Like visits, they
are only fully counted for people who accept cookies. Nothing typed into a form is ever sent.

| Event | When | Detail sent |
|---|---|---|
| `newsletter_signup` | newsletter form submitted | page |
| `ask_tim_question` | Ask Tim form submitted | page |
| `partner_enquiry` | partner form submitted (partner and partners pages) | page |
| `listen_click` | link to Spotify, YouTube, Audible or Apple clicked | `platform`, page |
| `social_click` | link to TikTok, Instagram or LinkedIn clicked | `platform`, page |
| `share_article` | share button used | `method`, page |

To make the first three count as results, star them as key events: Analytics → Admin → Events (each appears after it has happened once).
