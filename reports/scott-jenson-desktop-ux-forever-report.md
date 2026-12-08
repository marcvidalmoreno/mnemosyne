# Are we really going to use the same Desktop UX forever? – report

- **Speaker:** Scott Jenson (first member of Apple's Human Interface group, later Symbian and Google; now UX for Mastodon and Home Assistant)
- **Event:** KDE Akademy 2026, Graz (video uploaded 19 Sep 2026 by The KDE Community)
- **Length:** 41 min
- **URL:** https://www.youtube.com/watch?v=V7AfAcQwLW0
- **Report date:** 8 Dec 2026. This is a summary and analysis in my own words. The transcript (private, gitignored) is at `data/transcripts-md/scott-jenson-desktop-ux-forever-transcript.md`.

## In one paragraph

Desktop UX stopped evolving about 20 years ago. Linux desktops copied Apple and Microsoft, and both have stopped taking risks: Apple focuses on its ecosystem, Microsoft on ads, nags and Recall. So open source has to lead. Jenson's angle is **working memory**. Direct manipulation is fast but keeps no state: the clipboard forgets, windows don't remember context, and nobody can reconstruct what they did yesterday. He shows three prototypes, one per kind of memory: spatial, associative and episodic. He asks distros to build them as small, optional experiments done in the open. He calls this talk part 2 of his Ubuntu Summit 25.10 talk, which reached more than half a million views.

## Content by timestamp

- **[0:09]** Background. Two old Apple Finder details he pushed for still matter: the ellipsis in the middle of long file names, and dragging from a window in the background. A KDE developer built the drag after his last talk.
- **[4:36]** Linux has relied on Apple and Microsoft to do the research, the testing *and* the mistakes. Now neither does much. He uses Alan Kay's line that perspective is worth 80 IQ points.
- **[9:49]** Three pushbacks he hears, and his answers:
  - "Mobile won": it won consumers, not productivity.
  - "It's a standard": so were CD-ROMs and BlackBerry.
  - "Don't touch my setup": then change things gently and as options.
- **[11:37]** UX has layers: style, structure, strategy, and "stuff" (old conventions nobody questions; this layer is from his book *The Simplicity Shift*). He blames "UI/UX" for shrinking UX down to pixels.
- **[16:02]** Android study: none of 10 users could delete one extra space. Mobile editing is a bad copy of the desktop, because a single tap has to do everything. Overlapping windows come from the original Mac's 342-pixel-high screen.
- **[18:38]** Alan Kay's steps: know the present, know the past, get the questions clear. Present: AI comes in *above* the UX (Google's AI pointer) or *below* it (OS scripting, on-screen awareness). Almost nothing works in between.
- **[21:18]** Claude Code worked because it got context from the file system, not because it generates text. He has ethical concerns about frontier models and praises small, local, openly trained models (Apertus).
- **[23:54]** The desktop's building blocks (windows, files, clipboard) all move data. But direct manipulation keeps no state: he calls this the "curse of direct manipulation". People feel it, which is why there are dozens of window managers and clipboard managers, each fixing one part.
- **[25:39]** The past: Lifestreams, WinFS and Nepomuk were good ideas that the hardware of their time let down. Spotlight and Baloo are tiny leftovers of them.
- **[27:25]** His questions:
  - What if we designed only for very large monitors?
  - How do we join the clipboard, files and windows into one idea?
  - How do we capture what the user intends over time?
- **[29:09]** **Spatial prototype:** a window manager for wide screens. The centre is for focus and the sides are periphery. Windows shrink as you drag them to the side and stay usable; a music player turns into a play/pause button. Shaking a window sends the others to the sides. He says Wayland can do this today.
- **[32:40]** **Associative prototype:** each document has its own store of clips, files and web snippets, kept between sessions. A local AI can then organise it (sort hotels, make a map).
- **[33:32]** **Episodic prototype:** browser history built only from attention signals: time on a page, scrolling, whether a copy or paste happened, never the content. Simple maths, no AI, turns 50 pages into 7 that matter. The same data can show where each clip came from.
- **[37:05]** He points to Ink & Switch's model: a small team, a quick prototype, open-sourced. In the Q&A someone asks about Recall. His answer: collect signals, not content, and protect them properly.

## Analysis

1. **The desktop has stagnated since about 2006.** *Mainstream / partly contested.* Most of what we use (windows, menus, file manager, clipboard) is older than 20 years. But he leaves out real progress: global search and Spotlight-style launchers, tiling and scrolling window managers (LWN commenters mention niri and PaperWM), and virtual desktops, which he waves away. "Nothing changed" is truer for mainstream consumer desktops than for what power users run.
2. **Apple and Microsoft no longer innovate on the desktop.** *Contested.* His evidence is selective (the 2017 iPad ad, Liquid Glass, Recall, ads in Windows). Note that he interviewed to lead Windows UX and says it was a poor match, so he isn't neutral, though he says so openly.
3. **"Working memory" is the missing layer.** *Speculative but with history behind it.* Lifestreams (Freeman and Gelernter, 1996) already proposed a time-ordered stream of documents instead of the desktop metaphor. WinFS was shelved in 2006 and Nepomuk was replaced by Baloo in KDE 4.13. Jenson says the hardware let these down; insiders also blame the design (one big central store, RDF made things harder). **He doesn't say what would stop his version failing the same way.**
4. **Value from AI comes from context, not generation.** *Mainstream among practitioners.* It matches how coding agents work. It's an argument by analogy, though, not measured.
5. **Collecting attention signals keeps it private.** *Contested.* Collecting signals instead of content does shrink what an attacker could steal, but attention timelines still reveal a lot about behaviour. He admits it's still "the world's greatest honeypot" and puts off encryption until after the prototype. His comparison ("people already keep bank details on their computer") skips that this would be a new, always-on log.
6. **Design for wide screens only.** *Speculative, and deliberately so.* It's a useful constraint for exploring ideas, but most users are on laptops. In your terms: the centre-and-periphery layout fits how foveal and peripheral attention work, but shrunken windows on the sides might pull attention away while you focus. That's worth testing.

**What he leaves out:** any user research behind the prototypes (they come from his own judgement). There are no metrics, no accessibility discussion (keyboard and screen-reader use of shrunken windows), and no plan for how people would move gradually from today's desktops.

## Go deeper

**Speaker's own work**
- [Scott Jenson on social.coop (Mastodon)](https://social.coop/@scottjenson): where he posts talks and follow-ups. `checked`
- [Are we stuck with the same Desktop UX forever? – Ubuntu Summit 25.10 session page](https://discourse.ubuntu.com/t/are-we-stuck-with-the-same-desktop-ux-forever/67253): part 1, the talk that went viral (video: https://www.youtube.com/watch?v=1fZTOjd_bOQ). `checked`
- [InfoQ podcast: Scott Jenson on evolving desktop OS, local-first and agentic UX](https://www.infoq.com/podcasts/evolving-desktop-agentic-ux/): a longer version of the working-memory argument, about Sep 2026. `checked`
- [Upwelling (Ink & Switch)](https://www.inkandswitch.com/upwelling/): the research project he names as the model for small open experiments; he was on the team. `checked`

**Papers and history**
- [Lifestreams: a storage model for personal data – Freeman and Gelernter, SIGMOD Record 1996](https://dl.acm.org/doi/10.1145/381854.381893): the paper he calls "seminal". `checked`
- [Lifestreams: an alternative to the desktop metaphor – CHI '96 (PDF)](https://people.cs.vt.edu/north/infoviz/lifestreams.pdf): the short version, 2 pages. `checked`
- [KDE and the semantic desktop – LWN](https://lwn.net/Articles/637195/): why Nepomuk failed, from inside KDE; the counterpoint to "hardware let it down". `checked`
- [Tracker 3.0: how did we get here? – Sam Thursfield](https://samthursfield.wordpress.com/2020/10/27/tracker-3-0-how-did-we-get-here/): the GNOME side, with WinFS and Spotlight context. `checked`

**Commentary**
- [Ideas on modernizing the open-source desktop – LWN, 23 Sep 2026](https://lwn.net/Articles/1095425/): a write-up of this talk; the comments show the pushback. `checked`
- [UX pioneer Scott Jenson on unsticking desktop design – The New Stack](https://thenewstack.io/ux-pioneer-scott-jenson-on-unsticking-computer-desktop-design/): coverage of part 1. `checked`

**Tools and models**
- [Scottland – GitHub](https://github.com/clickety-clacks/scottland): an independent Wayfire desktop that builds the spatial prototype. Jenson has endorsed it; it's young and its packages cover only Omarchy. `checked`
- [Apertus – ETH Zurich press release](https://ethz.ch/en/news-and-events/eth-news/news/2025/09/press-release-apertus-a-fully-open-transparent-multilingual-language-model.html): the openly trained Swiss model he praises (8B and 70B; version 1.5 in July 2026). `checked`

**Not found:** the slides from this talk (he told LWN they would come "at some point"), and the Local-First Conference talk video (it shows up only on aggregators).

## Open questions / what to try

1. Does the shrinking-sidebar layout help peripheral awareness, or does it distract? A quick test is to run Scottland on a wide monitor for a week.
2. The associative store looks a lot like a per-document Obsidian vault. Could Mnemosyne's own corpus use that idea (clips linked to the source and time they came from)?
3. What is the smallest set of attention signals that still rebuilds a useful work history? And who else, apart from the user, could get value from them?
4. How would keyboard and screen-reader users use windows that turn into widgets? He doesn't cover it.
5. Watch part 1 (Ubuntu Summit) for his full argument against "UI/UX". It's useful when explaining your role to your team.
