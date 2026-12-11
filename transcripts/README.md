# Full-episode transcripts

`transcripts/<guest-slug>.json` holds the OpusClip transcript of a full episode, trimmed to
`{"project_id": ..., "paragraphs": [[start_ms, speaker, text], ...]}`. speaker_0 is Tim Chase, speaker_1 the guest.
`tools/build_guests.py` shows it on `guests/<slug>.html` once that guest has a `youtube_id` in `guests.json`.

## Adding an episode (do this on release day, never before the episode is public)
1. Call `opusclip_get_transcript` for the episode's project and convert it (see the one-off script in the commit that added this file, or: keep start_ms, speaker, text; drop `__silence`/`__missing` markers and empty paragraphs).
2. Fix obvious mishearings of names (e.g. "Just Talk Podcast" → "Just Start Podcast", guest and club names).
3. Child safety, same rule as the articles: replace any child's name with `[name removed]` and any child's age, club or school with `[age removed]` / `[club removed]`. Search for: my son/daughter/kids/boys, N-year-old, under-N, mascot, school, and first names next to them. An adult talking about their own childhood is fine.
4. Add `"youtube_id"` to the guest in `guests.json`, run `python3 tools/build_site.py`, check the page, commit `Episode page: <guest>` and push.
