# Mnemosyne tasks

<!-- Project task file, listed in the hub's registry (C:\Users\mvidalmoreno\Claude\TASKS.md, task P12).
     Codes: N1, N2… Format: `- [ ] **CODE - title** [High|Med|Low|?] - one line`. -->

## Active
- [ ] **N2 - Topic tree and tagging** [?] - Claude tags each video into the seed topics, extracts claims, people, places, dates.
- [ ] **N3 - Human Evolution expert (chatbot v1)** [?] - answers only from my videos, with links to the exact moment; says when sources disagree.
- [ ] **N4 - Showcase site** [?] - topic map, deep-time timeline, world map; public shows summaries and links, never full transcripts.
- [ ] **N5 - Challenge and memory job** [?] - recurring: ingest new videos, report contradictions and open questions, quiz me.
- [ ] **N6 - Publish the journey** [?] - turn `JOURNEY.md` into a blog series, talk or case study.

- [ ] **N7 - Compare our design with Karpathy's LLM-wiki pattern** [?] - before building N2: read his gist, decide raw / wiki / schema layers and an ingest-query-lint loop for this project; test wiki-vs-embeddings for N3. See `VISION.md` ("Ideas borrowed from Karpathy").
- [ ] **N8 - Decide where per-video files live** [?] - transcripts (private), per-video reports (own summaries, can go public) and the wiki need separate folders and gitignore rules; first step done 2026-11-04: reports in `reports/`, markdown transcripts in `data/transcripts-md/`.
- [ ] **N9 - Frames and Whisper on demand** [?] - spike on one visual documentary: yt-dlp + FFmpeg scene-change frames (video deleted after), measure token cost per video; add faster-whisper for videos without captions; maybe wrap as an `/ingest <link>` skill. See `VISION.md` ("Ideas borrowed from the /watch plugin").

## Waiting On

## Someday

## Done
- [x] **N1 - Spike: playlists + transcripts for one playlist** [?] - prove stages 1–2 on one small playlist (e.g. Human Evolution): list videos, fetch transcripts with timestamps, save one JSON per video locally. Answers the feasibility notes in `VISION.md`. Done 2026-10-29: 5/5 videos, 0 failures; `scripts/fetch_playlist.py`.
