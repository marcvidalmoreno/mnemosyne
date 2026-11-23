# Mnemosyne – a second memory built from the videos I love

> Working name (Mnemosyne, the Greek goddess of memory). Rename freely.
> Captured 2026-10-29 from Marc's own words; this file holds the dream, `TASKS.md` holds the steps.

## The dream

All the knowledge in the YouTube videos I watch and save, compiled and processed with AI, so it becomes
an embedded "expert" on the things I love. Once built, it should:

- **remember for me** – what I watched, what it claimed, where (video + timestamp);
- **teach me** – explain, connect, quiz me so it sticks;
- **keep learning** – take in new videos as I save them;
- **challenge the field's preconceptions** – show where sources disagree, what's mainstream vs speculative,
  what nobody has answered yet.

And one day: **publish the journey from idea to realization** (see `JOURNEY.md`).

## Topics (seed list, will grow)

- **Human evolution** – the exploration of the world by apes and hominins, the sapiens journey, the other humans
- **Civilizations and collapse** – Doggerland, Atlantis theories, the collapse of the Minoan civilization
- **History, biology, ecology**
- **Humanity and its future** – robots, cyborgs, androids, AI
- **UX** and **cycling**

## The pipeline

| Stage | What it does |
|---|---|
| 1. Connect | Reads my YouTube playlists |
| 2. Collect | Downloads every video's transcript (with timestamps) and metadata |
| 3. Organise | Categorises everything into a topic tree; pulls out claims, people, places, dates |
| 4. Showcase | A calm, beautiful site to explore it: topic map, deep-time timeline, world map |
| 5. Ask | A chatbot per domain (first: Human Evolution) that answers with links to the exact video moment |
| 6. Challenge | A recurring job that finds contradictions, open questions and counter-sources, and quizzes me |

## Feasibility notes (tested 2026-10-29 for stages 1–2; the rest still inferred)

- **Playlists – tested, works with no key and no login.** `yt-dlp --flat-playlist` lists any *public*
  playlist (the short `list=PLMUfN8cI8wI8` id resolved fine) and gives title, channel, date and duration per
  video. Still untested: private playlists and "Watch Later" (need login/OAuth; the API cannot read Watch Later).
- **Transcripts – tested, works from the laptop.** `youtube-transcript-api` returned timed segments for 5 of 5
  videos, and says whether captions are manual or auto-generated and in which language. `yt-dlp` could do the
  same via subtitle files, but the library is simpler. Route chosen: yt-dlp for list and metadata,
  youtube-transcript-api for transcripts. Trial result: 4 of 5 auto-generated, 1 manual. Gotcha: the playlist mixes
  languages (English, French, Brazilian Portuguese), so caption language is stored per video. Checked: the
  Portuguese captions are correct (the video is a Portuguese-language documentary), not a detection error.
  **Scale test (70-video playlist): YouTube blocked this home connection after ~24 videos** (`IpBlocked`), at
  ~2 s per video. Of 70: 21 saved, 44 blocked (retry later), 2 captions disabled, 3 unavailable/download errors.
  So big playlists need slow, resumable runs (script now stops on a block, waits 4 s per video, and resumes).
  Videos without captions would need speech-to-text.
  **Second route, tested 2026-11-04 on 1 video:** the `youtube-transcript` skill reads the captions through the
  built-in browser (about 33k characters in a few steps, no block). Fine for single videos and as a fallback when
  the IP is blocked; too slow and costly for whole playlists. A rejected cookie dialog was the only obstacle.
- **"Self-learning"** = scheduled re-ingest plus reflection reports, not retraining a model.
  Honest and cheap; the model stays the same, the knowledge base grows.
- **Search for the chatbot:** start simple (Claude over per-video summaries); add embeddings only when the
  library is too big. Anthropic has no embedding model of its own. *From memory – check in the `claude-api` skill.*
- **Copyright:** transcripts are the creators' work. They stay local and private; the public site shows
  my own summaries, quotes kept short, and links to the original videos.
- **Fringe topics** (e.g. Atlantis) are labelled as speculation next to the evidence, never mixed in as fact.

## Ideas borrowed from Karpathy (added 2026-11-04)

From his Sequoia AI Ascent 2026 talk and his LLM-wiki gist; details and sources in
[the report](reports/karpathy-vibe-coding-to-agentic-engineering-report.md). Each idea is mapped to a stage here.
Status of each: his claims are his own, mostly untested by us.

- **LLM wiki pattern (stage 3, 5).** Three layers: raw sources (our transcripts, never edited), an LLM-maintained
  wiki (summaries, claims, people, places), and a schema file (the rules, like `CLAUDE.md`). Three operations:
  *ingest*, *query*, *lint*. Our "Organise" stage is basically this. Open question: does a wiki replace embeddings
  for the chatbot at our scale (a few hundred videos)? *Inferred, to test.*
- **Lint = Challenge (stage 6).** A "lint" pass over the wiki (contradictions, stale claims, orphan topics) is the
  same job as our Challenge stage; build them as one.
- **Verifiability (stage 6).** Claims we can check against a source or a date are easy to challenge; fringe topics
  (Atlantis) are not. Label each claim *checkable / not checkable* next to mainstream vs speculative.
- **"Outsource thinking, not understanding" (teach me).** The quiz and "explain it back to me" features are the
  product's heart, not an extra: the wiki is there to build Marc's understanding, not replace it.
- **Jagged models (stage 5).** Answers will be strong on some topics and weak on others. The chatbot needs
  an evaluation set per domain and visible confidence.
- **Agent-first interface (later).** Writing the pipeline's instructions as text an agent follows (skills)
  instead of rigid scripts. Already in use: the `youtube-transcript` skill.

## Ideas borrowed from the "/watch" plugin (added 2026-11-12)

From a LinkedIn post (Frank Andrade) about the `claude-video` plugin: yt-dlp downloads the video, FFmpeg turns it
into frames and audio, captions become the transcript (Whisper when there are none), and Claude reads the transcript
while looking at the frames. The plugin itself is unchecked (third-party, not installed); these are the ideas only.

- **Frames on demand (stages 3–4).** Documentaries show maps, skulls and timelines that the transcript only hints at
  ("as you can see here"). Pick a few frames per video by scene change or chapter mark, to feed the world map,
  the timeline and claims ("the map at 12:30"). Transcripts for every video; frames only for videos Marc picks.
  *Cost guessed:* about 50–70k tokens for one frame a minute over 45 minutes, too much for the whole library.
- **Whisper fallback (stage 2).** A local speech-to-text model (e.g. faster-whisper) for videos with captions
  disabled (2 of 70 in the scale test); costs no Claude usage. *Inferred, untested on this laptop.*
- **One-command ingest (agent-first).** A `/ingest <link>` skill that fetches, tags and files one video,
  the "keep learning" loop for single videos.
- **Visual anchors for answers (stage 5).** The chatbot points to the exact moment and, when frames exist, what was
  on screen then.
- **Copyright.** Downloading a whole video is a bigger step than reading captions: keep it local and temporary
  (extract frames, then delete the video). Frames are the creators' work and stay private, like transcripts.

## Why it matters beyond me

- A real portfolio piece for the AI × UX profile: RAG with evaluation (task P3.2), a human-centred chatbot
  (like P2.5 "Ask my CV"), and the UX of trust in AI answers (sources, confidence, disagreement).
- The journey itself is a story worth telling: a UX designer building his own AI memory.
