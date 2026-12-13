# Tim's LinkedIn: articles, not clips

Tim, 12 Dec 2026: the LinkedIn clips weren't doing well, so they stopped. Tim's personal LinkedIn now gets **link posts to Just Start
articles** on juststartpodcast.com (the share image built by `tools/build_site.py` becomes the preview card). No cloud task queues
anything to LinkedIn in OpusClip any more.

## Who posts
The computer task "LinkedIn: share Just Start articles" runs Tuesday, Wednesday and Thursday mornings in Claude in Chrome on Tim's
computer, where he's signed in, and posts directly on his personal profile (never the Striver, TruChallenge or Equip pages).

## Rules
- Tuesday to Thursday only, one post a day, so 3 a week at most (Tim's ceiling is 4).
- Tuesday: the latest Fan Line issue, if it hasn't been shared yet, using the `linkedin` text in `newsletter/issues/<date>.json`.
- Wednesday and Thursday (and Tuesday if there's no unshared issue): the best article from `articles.json` not yet on Tim's LinkedIn.
  Order: a newsdesk article (`"section": "news"`) published in the last 3 days on founders, launches or sports tech (never one of
  the older abuse news articles), then the newest founder guide from `guides.json` not yet shared
  (`https://juststartpodcast.com/guides/<slug>`, Tim 13 Dec 2026: guides bring founders to the site), then an article with
  `in_the_news` set in the last 7 days, then the newest `winner` article, then the newest article.
  Newsdesk articles use `utm_campaign=newsdesk`, guides use `utm_campaign=guide`.
- Never the same article twice: check Tim's recent LinkedIn posts for the slug first.
- Text in Tim's voice (host of Just Start, founder of Striver): a strong first line, 3 to 5 short lines on the lesson for founders
  and leaders, then the article URL with `?utm_source=linkedin&utm_medium=social&utm_campaign=article` (newsdesk: `newsdesk`, guides: `guide`; see TRACKING.md) on its own line,
  at most 3 hashtags. Only what the article says: no invented quotes or facts, never a child's name, age, club or school.
