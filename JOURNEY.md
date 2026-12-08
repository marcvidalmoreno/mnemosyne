# Journey log – from idea to realization

Raw material for publishing the story one day (blog series, talk, case study).
Newest entry at the bottom. Each entry: date, what happened, what I decided and why, what surprised me,
one screenshot or link if there is one. Short and honest – failures count too.

---

## 2026-10-29 – The idea

I want all the knowledge in the videos I love – Doggerland, Atlantis theories, the Minoan collapse, the
apes and hominins who explored the world, the sapiens journey, the other humans, robots, cyborgs and
androids – compiled with AI into something that remembers for me, teaches me, keeps learning and
challenges the field's preconceptions.

- **Decided:** start as its own project with a vision (`VISION.md`), a step list (`TASKS.md`) and this log.
- **First expert to build:** Human Evolution.
- **Open question:** how much of it goes public, and in what form.

## 2026-10-29 – First transcripts on disk (N1)

Ran stages 1–2 on one public playlist ("Indigenous", 5 videos): listed it with `yt-dlp`, fetched timed
transcripts with `youtube-transcript-api`, saved one JSON per video in `data/transcripts/` (private, gitignored).

- **Result:** 5 of 5 videos found, 5 transcripts saved, 0 failures. No API key, no login.
- **Decided:** two small libraries instead of the YouTube Data API – the simplest route that needs no account.
- **Surprised us:** 4 of 5 captions are auto-generated, and the playlist mixes English, French and Brazilian
  Portuguese. I first took the Portuguese one for a language-detection error; it is a Portuguese documentary
  (English title came from the translated title YouTube showed). Language and "auto or manual" are stored per video.
- **Not tested yet:** large playlists, private playlists, videos with no captions.

## 2026-10-29 – First wall: YouTube blocks bulk fetching

Scale test on a 70-video playlist ("AI Artificial Intelligence"): 21 transcripts saved, then YouTube blocked
my home IP (44 videos), plus 2 with captions disabled and 3 unavailable.

- **Decided:** keep the no-key route; make the script gentler (4 s pause), stop at the first block and resume later.
- **Surprised us:** the block came after only ~24 videos. The "runs fine at home" assumption holds for small batches only.
- **Open:** if blocks keep coming, options are slower scheduled runs (the N5 job fits), or cookies from a logged-in browser.

## 2026-11-04 – A one-video route, and Karpathy says the same thing

Took one video outside the playlist pipeline: Karpathy's Sequoia AI Ascent 2026 talk. Fetched its captions through
the built-in browser (the `youtube-transcript` skill), saved the transcript, and wrote a report with analysis and
resources (`reports/karpathy-vibe-coding-to-agentic-engineering-report.md`). The skill now writes such reports by itself.

- **Decided:** a second, manual route for single videos, next to the bulk script. Karpathy's ideas went into
  `VISION.md` (mapped to stages), two new steps in `TASKS.md` (N7, N8).
- **Surprised us:** his "LLM wiki" (raw sources, an LLM-kept wiki, a schema file; ingest, query, lint) is almost
  our pipeline, and it spread fast in April 2026. Our edge is not the idea but the topics, the timestamps and the
  challenge-the-field job. Also: the transcript was not covered by `.gitignore`; fixed.
- **Open:** does a wiki beat embeddings for the chatbot at our size? Note that the talk's claims are his own opinion;
  the report labels what is mainstream and what is speculative.

## 2026-11-07 – Two "Age of A.I." episodes, reports only
- **What happened:** fetched transcripts of "Healed through A.I." and "How Far is Too Far?" (YouTube Originals, 2019)
  and wrote a report for each in `reports/`; transcripts not saved.
- **Decision + why:** reports only, no transcript files; Marc asked for reports and the text stays private anyway.
- **Surprised us:** the film shows the best case; a 2020 CHI field study in Thai clinics found the retinopathy model
  struggled with image quality and workflow. Also: an ad in the player blocks caption capture until it ends.

## 2026-11-08 – Team Human with Cameron Berg, and a title that inflates
- **What happened:** wrote `reports/team-human-cameron-berg-report.md` for a Rushkoff × Berg episode (alignment,
  "alien minds", self-other overlap, AI consciousness). The transcript was already in `data/transcripts/` from the bulk run,
  so I read it there; the browser was used for metadata only.
- **Decision + why:** reuse bulk-run transcripts before opening YouTube – cheaper, and no caption capture needed.
- **Surprised us:** the episode title says 96% "let the human die"; in Anthropic's study 96% is the *blackmail* rate
  (lethal action ran from ~0% to 94% by model). A headline-vs-transcript check could become a pipeline step.
  Also: the open YouTube page autoplays the video in the browser pane – close the tab right after reading metadata.

## 2026-11-12 – What a "/watch" plugin taught us
- **What happened:** read a post about a Claude Code plugin that downloads a video, cuts it into frames and audio,
  and lets Claude read the transcript while looking at the frames. Compared it with our pipeline; added the ideas to
  `VISION.md` and a spike, N9, to `TASKS.md`. The plugin itself was not installed.
- **Decision + why:** frames only on demand, transcripts for everything. Frames are costly in usage, and only some
  videos (maps, skulls, timelines) gain from them. Whisper covers videos with no captions.
- **Surprised us:** we already had most of the plugin's pipeline; what was missing was the *eyes*. Our videos are
  visual documentaries, and the transcript misses exactly the maps and timelines the showcase site needs.

## 2026-11-16 – Hinton's Ewan Lecture, and a talk that grows a year at a time
- **What happened:** wrote `reports/hinton-living-with-alien-beings-report.md` for Hinton's 2026 Ewan Lecture (how LLMs
  understand, mortal vs digital computation, maternal AI, chatbots and subjective experience). No saved transcript
  existed, so the captions came from the browser pane; 7 web searches for sources.
- **Decision + why:** compared the talk with his 2024 Romanes Lecture instead of treating it as new. Most of the
  argument is the same; what's new is maternal AI (since Ai4, Aug 2025) and the subjective-experience ending.
- **Surprised us:** Hinton cites John Dean as proof that memory is unreliable, but Neisser's study also found Dean
  got the gist right. That matters for Mnemosyne: a second memory should keep the gist plus a link to the source.
- **Later the same day:** Marc pasted the paywalled Chomsky essay. Hinton misquotes it: its test sentence is "John is
  too stubborn to talk to", not "easy / eager to please". Lesson: when a speaker quotes a critic, check the primary text.

## 2026-11-17 – A "why I cancelled Claude Code" video, and a faster transcript route
- **What happened:** pulled the transcript of Jordan Urbs' "Why I Cancelled My Claude Code Subscription" (15 min) and
  saved it to `data/transcripts/yFvl2x8_9gI.json`. The browser pane got stuck on an unskippable ad (the pane was
  hidden, so the ad never played), so the transcript came from the project's own fetch script instead.
- **Decision + why:** use the project venv (`scripts/fetch_playlist.py` functions) for single videos too. One command,
  no ad, no consent dialog, and the file lands in the corpus in the bulk-run format.
- **Surprised us:** the video's own numbers disagree (two days "over $50,000" vs "around $2,000" vs "$1,800"), and the
  speaker works for the provider he switches to. A second memory should keep who is talking next to what they claim.

## 2026-12-08 – Scott Jenson's desktop "working memory" talk
- **What happened:** fetched the transcript of Jenson's KDE Akademy 2026 talk ("Are we really going to use the same
  Desktop UX forever?", 41 min) with the fetch script on the first try, then wrote
  `reports/scott-jenson-desktop-ux-forever-report.md` (6 searches, 2 pages opened, all 12 links checked).
- **Decision + why:** framed the report around the history he cites (Lifestreams, WinFS, Nepomuk) and the insider
  reasons those failed, because he says only "the hardware let them down" and doesn't explain why his version
  would do better.
- **Surprised us:** his "associative" prototype is close to Mnemosyne's own idea: clips that remember where and
  when they came from. And someone has already built his spatial prototype as a real Linux desktop (Scottland).
