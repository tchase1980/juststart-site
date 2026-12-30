# Just Start podcast articles: how they work

Podcast articles are built from OpusClip clips of Just Start Podcast episodes. Since 18 Dec 2026 (Tim's decision) there are three a week:
every Monday the week's three best-performing TikTok clips each get one (WINNERS.md step 5), following steps 2 to 8 below. (Step 1's "highest-scoring clip" rule is only a fallback if TikTok can't be read.)
Newsletter sign-ups go to Kit (see NEWSLETTER.md).
The site is static HTML. GitHub Pages publishes whatever is on `main` within a few minutes of a push (free, no deploy limits). Forms go through Web3Forms to tchlchase@gmail.com. Short bio links are folders with a redirect index.html (`tiktok/`, `eleanor/` …), listed in `_redirects` for reference.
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

If a new project titled "Just Start Podcast ..." appears in `opusclip_list_projects`, include it too and add a row here. Also add the episode to `episode-guide.html` and the guest to the homepage guest row.
The host is Tim Chase (speaker who asks the questions).

## Steps for each run

1. **Pick the clip.** Read `articles.json`. Call `opusclip_list_clips` for every source project. Choose the highest-scoring clip whose `clip_id` is not in `articles.json` and whose topic is not already covered by an existing article (compare against each entry's `topics`). Skip clips under 25 seconds and clips that only repeat a covered story. Mix the guests as WINNERS.md step 5 describes, and never a story an existing article already tells.
2. **Get the material.** `opusclip_describe_clip` gives the clip transcript. Then call `opusclip_get_transcript` for the project (the result is large and is saved to a file) and run
   `python3 tools/clip_context.py <saved file> "<first 15 or so words of the clip transcript>"`
   to read 5 minutes either side of the clip (add a third argument, e.g. `10`, to widen it). Read enough of the surrounding conversation to tell the full story, not just the clip. Use only what the guest actually says. Never invent quotes, events, dates or opinions.
3. **Check facts.** For any background you state about the guest (clubs, dates, companies), confirm it with a web search. If you can't confirm it, leave it out. Never mention or describe children or other private family members beyond what the guest says about their own relationship, and never name a child's club or school.
4. **Write the article** as `episodes/<guest-first-last>-<topic>.html`, lowercase, hyphens, ASCII only. Copy the structure of `episodes/jeremie-aliadiere-arsene-wenger.html` exactly, keeping its `<!-- SITE:HEADER -->`, `<!-- SITE:SHARE -->` (two places), `<!-- SITE:SHARESCRIPT -->` and `<!-- SITE:FOOTER -->` markers (the build fills them in with the header, share buttons and footer). It loads `styles.css` then `article.css`, uses `<body class="read">`, and has these parts in this order:
   - navy hero: breadcrumb (Just Start / topic / guest), `h1`, a 2–3 sentence dek, byline (By Tim Chase · date · N min read, at about 200 words a minute), "Watch the clip on TikTok" button
   - "Key takeaways" box with 3–4 bullets
   - the article body (see style below), then a "Frequently asked questions" section with 3 questions in `<details>` blocks
   - end section: the "Watch the moment" card, then an empty `<!-- SITE:RELATED -->` `<!-- /SITE:RELATED -->` pair. Don't write the related links yourself: the build fills them in (see "Internal links" below).
   - JSON-LD `@graph` with an `Article` (headline, description, image, datePublished, dateModified, author, publisher with logo, mainEntityOfPage, about) and a `FAQPage` whose answers match the FAQ text exactly
   Change: `<title>` (guest's full name first, 60 characters or fewer; the build adjusts the ` | Just Start Podcast` ending to fit), meta description (140–160 characters, guest name and topic), keywords, canonical URL, og tags, `article:published_time`, all dates and the read time.
5. **Writing style.** The site should read like a quality sports and business magazine, not a blog.
   - 1,000–1,400 words of body text. Only go long when the transcript supports it: depth comes from the surrounding conversation (stories, examples, details the guest gives), never from padding or repetition.
   - British English. Varied sentence length, plain words, active voice, a calm and confident tone.
   - `h1`: the guest's strongest line in quotes, with their name first. The dek sets up the story and the tension.
   - 6–8 `h2` sections that tell the story in order, starting with "Who is <guest>?" and ending with a short section on what it means beyond football or for founders.
   - 5–8 `blockquote` quotes from the transcript, each followed by `<cite><guest name></cite>`, lightly tidied (remove ums, false starts and repeated words) without changing meaning. Mix in shorter quoted phrases within paragraphs.
   - No em dashes, no hype words ("insane", "shocking"), no clickbait the transcript doesn't support, no invented scene-setting.
   - Never mention a child's club, school, age or name, even if it comes up in the conversation.
6. **Log it.** Append an entry to `articles.json` with: `date`, `slug`, `title` (the h1), `guest`, `category` (one of Football, Founders, Mental fitness, Fatherhood), `summary` (one sentence, under 30 words), `read_minutes`, `project_id`, `clip_id`, and `topics` (every story the article covers, including side stories, so later runs skip clips that article already tells).
6b. **Guest.** If the guest isn't in `guests.json` yet, add them (slug, name exactly as in `articles.json`, role, a 2-sentence bio using only what they say on the podcast or what a web search confirms, episode link, `episode-guide.html` anchor, project ID).
6c. **Clip media.** Call `opusclip_export_clip` for the article's clip and add `{"slug": "<slug>", "url": "<export_url>"}` to the `queue` list in `media/queue.json`, in the same commit as the article. A GitHub Action (`.github/workflows/clip-media.yml`) downloads it, makes `media/<slug>/clip.mp4`, a poster and two stills, and commits them a few minutes later; the next build places the video under "Key takeaways", the stills in the body, and adds the video data for Google. If the article has no clip (an episode overview, say), set `"youtube_id"` (and `"youtube_start"` in seconds if useful) in its `articles.json` entry instead.
7. **Build.** Run `python3 tools/build_site.py`. It makes the article's share image (`images/share/<slug>.png`, the preview shown on WhatsApp, LinkedIn and Facebook), adds the shared header, share buttons and footer to the new page, puts the article on the homepage and the Articles page, and rebuilds the sitemap. Never edit the homepage article list, header or footer by hand: they are generated.
8. **Check and publish.** Open `images/share/<slug>.png` to check the headline fits and reads well. Make sure the new page's HTML is complete and every link in it points to a file that exists (the build removes ".html" from internal links, so `episodes/x` is the file `episodes/x.html`). Then commit with the message `Article: <title>` and push to `main`.

If OpusClip or GitHub is unavailable, or every remaining clip is a repeat, publish nothing that day and say why in the run summary.


## Internal links

Every article must be linked to and from the rest of the site, so no page is left on its own.

- **Automatic (the build does this):** the end of every episode article lists all the guest's other articles, a link to the guest page (`guests/<slug>.html`, which lists every story with that guest plus the full episode), and two articles from other guests. Older articles pick up links to new ones every time the site is built. Guest pages are in the sitemap and the footer.
- **By hand, in the body text (do this for every new article):**
  - When a passage touches a story another article tells in full, link it there with a short, descriptive phrase about that story (for example `how Arsenal signed him at 15`), never "click here" or the bare title. 1 to 3 such links per article, only where they help the reader.
  - Then open the guest's older articles and add one link back to the new article inside a relevant sentence, with a descriptive phrase (the "Who is <guest>?" section is often the natural place). Change nothing else in those articles, and add `"updated"` only if the article itself changed meaningfully.
  - Use a different anchor phrase for each article, matching the search it should rank for (for example "Arsène Wenger's deep-end approach" for one, "how Arsenal signed him" for the other), so two articles about one guest don't compete for the same search.
- **Titles:** each article's `<title>` and meta description must target a different search from the guest's other articles.

## Links from other sites

Links from other websites count far more with Google than links within the site. For every new article, the run summary includes a ready-to-forward message for Tim to send the guest, asking them to share the article or link to it (see WINNERS.md step 6). Never contact anyone directly.

## Links in posts
Whenever an article link goes into a social post, caption or newsletter, tag it as described in TRACKING.md (`utm_campaign=daily-article`). Links inside the site stay untagged.
