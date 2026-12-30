# Founder guides: one practical guide a day

Since 13 Dec 2026 (Tim's decision) juststartpodcast.com is meant to be **the place people go if they are thinking about
starting a business, or want advice on one they have already started**. The scheduled task "Daily founder guide" publishes
one new guide a day. Football, fatherhood and the older abuse news stay on the site but out of the spotlight.

Readers: first-time founders in the UK, athletes and creators starting a business, sports and fan-tech founders, and anyone
with a side hustle. Tone: Tim's warm, direct, British English. Plain words, no hype, no jargon without explaining it.

## How the hub fits together
- `guides.json` lists every guide (newest first is worked out by the build). `guides/<slug>.html` is the page.
- `tools/build_start.py` (run by `tools/build_site.py`) builds `start/` (the six stage pages), `guides/index.html`,
  `stories.html` (episode articles grouped by their `lesson`), the homepage stage tiles and latest guides, and the
  "Free tools / From the podcast / Where next" block at the end of every guide (`<!-- GUIDE:NEXT -->`).
- The six stages (slugs): `idea`, `validate`, `set-up`, `first-customers`, `funding`, `grow`.
- Free tools live in `toolkit/` (hand-written pages): `idea-scorecard`, `break-even`, `one-page-plan`, `launch-checklist`.
- `ask.html` sends Ask Tim questions to Tim's email (Web3Forms). Tim pastes the ones he wants answered into the Google Doc
  "Just Start – Ask Tim queue" (Drive file id 1TbDyvVw-uCVGbIOhBTlOUUyC2HgqQ6b0O6_WFw0puxw). Questions are private: never copy
  the queue into this public repo.
- Episode articles in `articles.json` can carry `stages` (list of stage slugs) and `lesson` (one of: "Starting before you're
  ready", "Failure, rejection and bouncing back", "Backing your own judgement", "Learning in the deep end"). Set both when a
  new episode article has a genuine founder lesson, so it appears on the stage pages and in Founder stories.

## 1. Pick today's guide
1. Read the Ask Tim queue doc with the Google Drive connector. If a QUESTION has no "ANSWERED:" line under it, answer the
   oldest one today. The guide's title can be the question in plain words. Never name the person or their business unless its
   NAME OK line says yes, and then only the first name and business written there. After publishing, add
   "ANSWERED: https://juststartpodcast.com/guides/<slug>" under that question in the doc. If the doc can't be read, skip this step.
2. Otherwise pick from the backlog below: choose the stage with the fewest guides in `guides.json`, then the first topic in
   that stage not already covered (check titles and slugs). Topics can be reworded to match what people actually search for.
3. One guide per run. Never publish a guide that repeats one already in `guides.json`.

## 2. Research
- Search the web for the current position. Any rule, rate, threshold, fee, deadline or scheme detail must come from an
  official source checked today: GOV.UK, HMRC, Companies House, the British Business Bank, the ICO, Acas, The Pensions
  Regulator, the FCA, Innovate UK. Use trusted secondary sources (ICAEW, LITRG, major banks' or accountants' guides) only for
  context. If official sources disagree or you can't confirm a figure, leave it out.
- UK tax year changes on 6 April: say which tax year a figure applies to ("for 2026/27").
- Pull genuine lessons from the podcast: read `articles.json`, the episode articles and `transcripts/`. Quote a guest only
  with words that appear in a published article or transcript, and link that article. Never suggest a guest gave advice on
  the guide's topic if they didn't; frame it as "On Just Start, X described...". At most 3 guest references per guide, and only
  where they genuinely fit. It is fine to have none.

## 3. Write it (900 to 1,400 words of body)
Create `guides/<slug>.html` by copying `guides/sole-trader-or-limited-company-uk.html` exactly (head, JSON-LD, markers,
hero, story-end, `<!-- GUIDE:NEXT -->`), then change:
- `slug`: keyword-led, what people search, no dates (e.g. `how-to-pay-yourself-from-a-limited-company`).
- `<title>`: the search-friendly title + " | Just Start". Keep the title itself to 60 characters or fewer so Google shows it in full (the build drops the suffix if the total is over 60). `h1` can be warmer.
- Meta description 140 to 160 characters. `og:title`, `og:description`, `article:*` times, keywords.
- Crumbs: Start here / Stage N: <stage name>. Byline stays "the Just Start team" (links to editorial standards).
- Structure: Key takeaways (4 or 5 bullets) → disclaimer paragraph (`<p class="disclaimer">`) if the guide touches tax, law,
  money, employment or regulation → body with clear `h2`s, short paragraphs, a table or checklist where it helps → "What to do
  next" pointing to the right free tool, the next stage page or a related guide → Frequently asked questions (3 or 4, each
  also in the FAQPage JSON-LD, word for word) → Sources (every official page used).
- Link 2 to 4 other guides or tools inside the body where natural (relative links like `other-guide.html`,
  `../toolkit/break-even.html`, `../start/funding.html`).
- JSON-LD: Article (headline, description, image `https://juststartpodcast.com/images/share/<slug>.png`, dates, wordCount,
  articleSection "Founder guides: <stage name>", `citation` with the source URLs), FAQPage, BreadcrumbList. Check it parses.

Rules:
- General information, never personal advice. Never tell readers to buy, borrow, invest or pick a specific provider. You can
  name official schemes and explain how they work. No affiliate links. Don't promote Striver; if Striver is genuinely the
  example, say Tim founded it.
- Never invent facts, figures, quotes or case studies. No made-up "Sarah from Leeds" examples presented as real; a clearly
  hypothetical worked example ("say you charge £40...") is fine.
- No children: never name or describe anyone under 18. Topics for young founders are for adults (18+).
- Mental health and wellbeing topics stay practical and general (rest, support, workload). Never cover self-harm or suicide.
- Paraphrase sources. At most one short quote (under 15 words) per outside source.

## 4. Register it
Append to `guides.json` → `guides`: `date` (today), `slug`, `stage`, `title` (the h1), `summary` (under 30 words), `read_minutes`,
`stories` (episode article slugs referenced, 0 to 3), `tools` (toolkit slugs that fit, 1 or 2), `sources` (URLs) and `checked`
(today) when there are official sources.

## 5. Publish
Run `python3 tools/build_site.py` (makes the share image, fills the end block, rebuilds the stage pages, homepage and sitemap).
Open the new page's HTML and check headings, links and the JSON-LD. Commit "Guide: <title>" and push to main.

## 6. Keep guides correct (Mondays)
On Mondays, before writing, check the oldest `checked` guide (and every guide in the first week after 6 April): re-verify
each figure against its sources. If anything changed, fix the text, the FAQ and the JSON-LD, set `updated` and `checked` to
today and `dateModified` in the page, and add a dated line at the end of the article: "Updated <date>: <what changed>."
Commit "Guide update: <title>". Still publish the day's new guide.

## 7. Report
Finish with: the guide title and URL `https://juststartpodcast.com/guides/<slug>`, its stage, whether it answered an Ask Tim
question, and a one-line LinkedIn post suggestion with the link tagged
`?utm_source=linkedin&utm_medium=social&utm_campaign=guide`. Don't queue social posts yourself.

## Backlog (pick in order within a stage)
**idea:** How to start a business while working full time · When to quit your job and go full time · How to find a business idea that suits you · Starting a business as an athlete or creator · Co-founders: how to choose one and split the shares · Starting a business with your partner
**validate:** How to run customer interviews that tell you the truth · How to build a landing page to test demand · How to price a new product or service · How to run a paid pilot · How big is my market? A simple way to size it
**set-up:** How to register a limited company, step by step · How to pay yourself from a limited company · Do I need to register for VAT? · What business insurance do I actually need? · How to protect your business name (trade marks in the UK) · Data protection basics for small businesses · Making Tax Digital for Income Tax explained · Terms and conditions: what to include
**first-customers:** How to use LinkedIn to win customers · Short-form video (TikTok, Reels, Shorts) for small businesses · How to write a sales message that gets replies · How to set up a referral scheme · Partnering with clubs, athletes and creators · How to start an email newsletter for your business · Building a community around your brand
**funding:** How to apply for a Start Up Loan · SEIS advance assurance explained · How to pitch to angel investors · Business grants in the UK: where to look · Crowdfunding in the UK: rewards vs equity · Cash flow forecasting for beginners · How sponsorship works for athlete and creator businesses
**grow:** How to raise your prices without losing customers · Freelancer or employee? Employment status and IR35 · Paying for your first contractor or freelancer · How to delegate when you've always done everything · Looking after yourself as a founder: workload and rest · Selling to clubs, leagues and governing bodies · Building a sports tech product people keep using

## Who it's for (audience pages)
`audiences.json` lists the six kinds of reader (first business, side hustle, footballers and athletes, creators, sports and fan
tech, already started). `tools/build_audiences.py` (run by `tools/build_site.py`) builds `for/` (a four-step path, guides, tools
and podcast stories for each) and the "Who are you?" tiles on the homepage and Start here (`<!-- AUDIENCES:TILES -->`).
When a new guide or episode suits one of these readers better than what is listed, add its slug to that audience's list.


Links: the build (tools/seo_finish.py) removes ".html" from internal links, so `guides/x` in a built page is the file `guides/x.html`.
