# Daily Just Start article: how it works

One SEO article is published every day, built from an OpusClip clip of a Just Start Podcast episode.
The site is static HTML. Netlify publishes whatever is on `main` within about a minute of a push.
Live site: https://juststartpodcast.com

## Source projects (OpusClip)

Only use these podcast projects. Ignore every other OpusClip project (Striver, TalkSport, Sky, IMG_*.MOV, GOAL bts, etc.).

| Project ID | Episode | Guest (use this spelling) |
|---|---|---|
| P3091609OaIp | "Full podcast .mov" | Jérémie Aliadière, former Arsenal striker |
| P3091617KPhp | EP1 | Daniel Gainsford, founder of The Way of The Vikings |
| P3091617J3A8 | EP2 | Ryan from LevelledUp |
| P3091617IRZg | EP3 | Samu Mura, official FIFA agent |
| P3091617Cx3a | EP4 | Sam Thomas |
| P3091617Bt0O | EP5 | Talia Lazarus |

If a new project titled "Just Start Podcast ..." appears in `opusclip_list_projects`, include it too and add a row here.
The host is Tim Chase (speaker who asks the questions).

## Steps for each run

1. **Pick the clip.** Read `articles.json`. Call `opusclip_list_clips` for every source project. Choose the highest-scoring clip whose `clip_id` is not in `articles.json` and whose topic is not already covered by an existing article (compare against each entry's `topics`). Skip clips under 25 seconds and clips that only repeat a covered story. Rotate guests: don't use the same guest more than 2 days in a row if another guest has an unused clip scoring 85+.
2. **Get the material.** `opusclip_describe_clip` gives the clip transcript. Then call `opusclip_get_transcript` for the project (the result is large and is saved to a file) and run
   `python3 tools/clip_context.py <saved file> "<first 15 or so words of the clip transcript>"`
   to read about 3 minutes either side of the clip. Use only what the guest actually says. Never invent quotes, events, dates or opinions.
3. **Check facts.** For any background you state about the guest (clubs, dates, companies), confirm it with a web search. If you can't confirm it, leave it out. Never mention or describe children or other private family members beyond what the guest says about their own relationship, and never name a child's club or school.
4. **Write the article** as `episodes/<guest-first-last>-<topic>.html`, lowercase, hyphens, ASCII only. Copy the structure of `episodes/jeremie-aliadiere-arsene-wenger.html` exactly (head tags, JSON-LD, header, layout, footer). Change:
   - `<title>`: headline with the guest's full name first, ending ` | Just Start Podcast` (under 70 characters before the bar where possible)
   - meta description: 140–160 characters, guest name and main topic included
   - canonical URL, og tags, `article:published_time` and JSON-LD `datePublished` (today's date)
   - the date in `.meta`
5. **Writing style.**
   - 500–800 words. British English. Short paragraphs, plain words, active voice.
   - `h1`: the guest's strongest line in quotes, or a clear headline with their name.
   - A one-paragraph standfirst that says who they are and what they reveal.
   - 4–6 `h2` sections. One should answer a question people search, for example "Who is ...?" or "Why did ...?".
   - 2–4 short `blockquote` quotes from the transcript, lightly tidied (remove ums, false starts and repeated words) without changing meaning.
   - Link to one or two related articles already on the site, and end with the "Watch and listen" section linking to TikTok @juststartpodcastc.
   - No em dashes, no hype words ("insane", "shocking"), no clickbait that the transcript doesn't support.
6. **Add it to the feed.** In `index.html`, insert a new `<article class="post clip" data-type="clip">` block directly after `<!-- NEW POSTS GO HERE -->`, in the same format as the post below it (date, linked title, one-sentence summary, 3 topic chips, "Read the article" and "Watch on TikTok" buttons).
7. **Update the log and sitemap.** Append an entry to `articles.json` (date, slug, title, guest, project_id, clip_id, 3–5 topics). Run `python3 tools/build_sitemap.py`.
8. **Check and publish.** Make sure the new page's HTML is complete and every link in it points to a file that exists. Then commit with the message `Article: <title>` and push to `main`.

If OpusClip or GitHub is unavailable, or every remaining clip is a repeat, publish nothing that day and say why in the run summary.
