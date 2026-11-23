# Report: Karpathy – From Vibe Coding to Agentic Engineering

- **Video:** Andrej Karpathy with Stephanie Zhan, Sequoia AI Ascent 2026, 29:49 – https://www.youtube.com/watch?v=96jN2OCOfLs
- **Report date:** 2026-11-04. Summary and analysis in my own words; transcript stays local ([transcript](../data/transcripts-md/karpathy-vibe-coding-to-agentic-engineering-transcript.md)).
- **Link marks:** `opened` = I fetched the page; `search` = returned by a web search this session, not opened; `unchecked` = not seen this session (none used).

## In one paragraph

Karpathy says coding agents crossed a reliability line in December 2025, so programming is now mostly steering
agents ("Software 3.0": prompts and context are the code). He argues models are *jagged* because they get
good where results can be verified and where labs chose to train. He separates vibe coding (anyone can build)
from agentic engineering (keep professional quality, go faster). Humans still own taste, specs and
understanding.

## Content by timestamp

- **[0:41] Feeling behind:** from December the agent's code stopped needing fixes; he started trusting it.
- **[2:25] Software 3.0:** 1.0 = code, 2.0 = trained weights, 3.0 = prompting an LLM "interpreter".
- **[3:52] Agent as installer:** OpenClaw installs by pasting text to your agent, not by running a script.
- **[5:16] MenuGen:** his own app is made redundant by one multimodal prompt (photo in, annotated photo out).
- **[6:33] New things, not faster old things:** e.g. LLM-built knowledge wikis, which had no code equivalent.
- **[8:16] Neural computers:** a future where the net is the host and CPUs are the co-processor.
- **[9:36] Verifiability:** classic software automates what you can specify, LLMs what you can verify.
- **[11:14] Jaggedness:** a model refactors huge codebases yet says "walk" to a car wash 50 m away.
- **[12:35] Labs' data choices:** the chess jump GPT-3.5 to GPT-4 came from data added, not general progress.
- **[13:36] Founder advice:** verifiable settings let you fine-tune yourself; "everything is automatable".
- **[15:52] Vibe coding vs agentic engineering:** raise the floor vs keep the quality bar; ceiling far above 10x.
- **[17:51] Hiring:** replace puzzles with a big project, then have agents attack it.
- **[19:29] What stays human:** taste, judgment, spec, oversight (Stripe/Google email-matching bug as example).
- **[23:21] Ghosts, not animals:** statistical circuits, no intrinsic motivation; he calls the framing "philosophizing".
- **[25:16] Agent-native world:** docs written for agents; sensors and actuators; agents representing people.
- **[27:42] Education:** "outsource your thinking, not your understanding"; wikis as understanding tools.

## Analysis

| Idea | Status | Evidence and caveats |
|---|---|---|
| Agents became far more reliable around Dec 2025 | Mainstream among practitioners, personal report | Karpathy's own experience; Simon Willison independently says he now rarely reviews every line. Anecdote, not a measured benchmark. |
| Software 3.0 framing | Mainstream framing, his own coinage | Descriptive, not testable. Developed in his 2025 YC talk. |
| "LLMs automate what you can verify" | Contested-to-plausible | Matches how reinforcement learning with verifiable rewards works, and the spiky benchmark pattern. O'Reilly argues verification may prove harder than training. It is an explanation, not a proven law. |
| Labs' data choices shape jaggedness | Plausible, partly public | The chess example is from memory of "public information" by his own words; not sourced in the talk. |
| Vibe coding vs agentic engineering | Terminology, being debated | Willison (May 2026) says the line is blurring even for him. |
| Models as "ghosts" | Metaphor | He himself doubts it has "real power". Useful as a mindset only. |
| Neural computers, "everything is automatable" | Speculative | No evidence offered; he says the path is "TBD". |
| "10x" far exceeded by skilled agent users | Contested | Self-reported; no study cited. |

**What he is not saying:** nothing on cost, security incidents, or maintenance of agent-written code over years.
He admits the code is "bloated" and "brittle", which sits oddly next to "ceiling above 10x".

**Possible bias:** the audience is investors in AI startups, and Karpathy runs Eureka Labs (AI education).
Optimistic framing fits the room; weigh it accordingly.

**Relevant to Mnemosyne:** his LLM-wiki idea (raw sources, an LLM-maintained wiki, a schema file, ingest/query/lint)
is close to this project's pipeline in [VISION.md](../VISION.md). Worth a direct comparison.

## Go deeper

**Karpathy's own writing**
- [Sequoia Ascent 2026 summary](https://karpathy.bearblog.dev/sequoia-ascent-2026/) – his recap with cleaned transcript, dated 30 Apr 2026. `opened`
- [Animals vs. Ghosts](https://karpathy.bearblog.dev/animals-vs-ghosts/) – the ghost metaphor in full. `search` (linked from his page)
- [Verifiability](https://karpathy.bearblog.dev/verifiability/) – the verifiability thesis. `search` (linked from his page)
- [Verifiability thread on X, Nov 2025](https://x.com/karpathy/status/1990116666194456651) – the original short form, ties to Software 2.0. `search`
- [2025 LLM Year in Review](https://karpathy.bearblog.dev/year-in-review-2025/) – jaggedness and RL with verifiable rewards. `search`
- [Vibe coding MenuGen](https://karpathy.bearblog.dev/vibe-coding-menugen/) – the app he calls spurious. `search` (linked from his page)
- [LLM Wiki gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) – the knowledge-base pattern. `search`. Sources disagree on its date (4 Apr 2026 vs Feb 2026).

**Talks and videos**
- [Software Is Changing (Again), YC AI Startup School 2025](https://youtu.be/LCEmiRjPEtQ) – the Software 3.0 keynote; [annotated notes and transcript on Latent Space](https://latent.space/p/s3/). `search`
- [Karpathy on Dwarkesh Podcast, "AGI is still a decade away"](https://simonwillison.net/2025/Oct/18/agi-is-still-a-decade-away/) – Simon Willison's notes on the 2h25 interview (agents, RL, ghosts). `search`

**Commentary and critique**
- [Vibe coding and agentic engineering are getting closer than I'd like – Simon Willison](https://simonwillison.net/2026/May/6/vibe-coding-and-agentic-engineering/) – the strongest practitioner counterpoint on the vibe/agentic line. `search`
- [Willison's agentic-engineering tag page](https://simonwillison.net/tags/agentic-engineering/) – his patterns collection. `search`
- [Software 2.0 Means Verifiable AI – O'Reilly](https://www.oreilly.com/radar/software-2-0-means-verifiable-ai/) – argues verification is the hard part. `search`
- [On Dwarkesh Patel's podcast with Karpathy – Zvi Mowshowitz](https://thezvi.substack.com/p/on-dwarkesh-patels-podcast-with-andrej) – a critical read of the interview. `search`

**Tools and repos**
- [OpenClaw](https://github.com/openclaw/openclaw) – the agent he uses as the "installer" example. `search` (linked from his page)
- [awesome-llm-wiki](https://github.com/gavischneider/awesome-llm-wiki) – curated list of LLM-wiki implementations. `search`

**Not found:** no peer-reviewed paper on his verifiability claim came up. For the underlying method, search "reinforcement learning with verifiable rewards" (RLVR) next.

## Open questions and things to try

1. How does his LLM-wiki structure compare with Mnemosyne's pipeline? What would a "lint" step look like here?
2. Which of Marc's own tasks sit inside verifiable circuits (tests, lint, schema checks) and which don't?
3. Where would agent-first docs help: could a project CLAUDE file act as the "text to paste to the agent"?
4. Check the 10x claim: is there any measured study of agent-assisted productivity and defect rates?
5. Watch the 2025 YC keynote next; it is the origin of Software 3.0.
