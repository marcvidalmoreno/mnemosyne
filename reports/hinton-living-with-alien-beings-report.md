# Living with Alien Beings (2026 Ewan Lecture, Geoffrey Hinton) – report

- **Speaker:** Geoffrey Hinton (Nobel Prize in Physics 2024, Turing Award; Univ. of Toronto, emeritus)
- **Host:** Arthur B. McDonald Canadian Astroparticle Physics Research Institute, Queen's University, Kingston (YouTube channel "McDonald Institute")
- **Delivered:** 29 Jan 2026 · **Published:** 4 Feb 2026 · **Length:** 61:13 · **URL:** https://www.youtube.com/watch?v=M8RogoEDsQQ
- **Report date:** 16 Nov 2026 · summary and analysis in my own words; source = auto-generated captions (names fixed: Chomsky, Saussure, von Neumann, Turing, Bengio, Neisser, Ewan)
- The talk starts at 10:36 (before that: introductions). The captions end with the talk; the Q&A is not in them.

## In one paragraph

Hinton gives a public-audience account of how neural language models work and why they matter. Three claims carry the talk. (1) LLMs *understand* language in much the same way we do: words become flexible feature vectors that deform until they fit each other, and that fitted structure is the meaning. (2) Digital intelligence is a *better* kind of intelligence than ours: identical copies can pool what they learn billions of times faster than humans sharing words, at the price of high energy use. (3) Superintelligence is likely within 20 years; it will seek control as a sub-goal, can't be switched off, and our best hope is to build AI that cares about us more than itself, like a mother with a baby. He closes with a deliberately provocative claim: multimodal chatbots already have subjective experience.

## Content by timestamp

- **[10:36] Two paradigms, two theories of meaning.** Logic-based AI vs brain-like neural nets. Meaning as relations between words (Saussure) vs meaning as a bag of features (psychology). His 1985 tiny language model unified them: learn features per word, predict the next word's features, backpropagate the error.
- **[15:53] From tiny model to ChatGPT.** Bengio scaled it to real text (~10 years later), linguists accepted "embeddings" (~10 more), Google invented transformers (~10 more). No sentences are stored: only connection strengths, from which text is regenerated.
- **[18:01] The Lego analogy.** Words are like Lego blocks with thousands of dimensions and a deformable default shape, plus "hands" and "gloves" (≈ queries and keys). Understanding = deforming all words until hands fit gloves. Explains one-shot learning of a nonsense verb ("she scrummed him with the frying pan").
- **[24:18] Against Chomsky.** Calls him a "cult leader" for holding that language isn't learned; says Chomsky had no theory of meaning and misunderstood statistics. Recalls Chomsky's 2023 NYT essay and says it used the "John is easy / eager to please" test, which chatbots pass. (The essay's actual example is "John is too stubborn to talk to"; see Analysis.)
- **[27:26] Protein-folding comparison; not like normal software.** Knowledge lives in a trillion learned weights, not in lines of code anyone wrote.
- **[28:27] Confabulation is human too.** John Dean's Watergate testimony vs the tapes: wrong meetings, wrong speakers, yet sincere. Recall is reconstruction from weights, for us and for nets.
- **[30:33] Mortal vs immortal computation.** Digital weights run on any identical hardware, so a model can be "resurrected". Analog brains are far more energy-efficient but their weights die with them. Humans share knowledge through sentences of ~100 bits; distillation between models passes whole probability distributions (BMW vs garbage truck vs carrot). Clones trained in parallel average their weight changes, which is how GPT-5 "knows thousands of times more" than any person.
- **[43:09] Why it's dangerous.** AIs will set sub-goals such as staying alive and gaining control. Cites the blackmail experiment. A kill switch fails because a persuasive AI can talk its guards out of using it (his example: 6 January 2021). Analogy: a cute tiger cub.
- **[48:25] Where cooperation is possible.** No cooperation on cyberattacks, autonomous weapons or election manipulation; real cooperation on preventing AI takeover, as the US and USSR cooperated on avoiding nuclear war. Proposes an international network of AI safety institutes; benevolence research may be separable from capability research.
- **[50:32] Maternal AI.** The only case of a much less intelligent being controlling a more intelligent one: a baby and its mother. Rejects the "super-smart executive assistant" picture held by tech leaders. Admits the idea is "not very good", but urgent.
- **[53:40] Subjective experience.** Attacks the "inner theatre" view of the mind (Dennett's line). "I see pink elephants" = "my perceptual system is misleading me; if it weren't, there would be pink elephants out there". A chatbot fooled by a prism that says "I had the subjective experience it was there" uses the term exactly as we do.

## Analysis (evidence first)

| Idea | Label | Evidence and caveats |
|---|---|---|
| Memory is reconstruction; sincere people confabulate | **mainstream** | Neisser (1981) compared Dean's testimony with the tapes: episodes often wrong, gist of the cover-up right ("repisodic" memory). Hinton leaves out the second half, that the gist was accurate. |
| Copies of one model share learning far faster than humans | **mainstream** (mechanism) | Data-parallel training with averaged gradients is standard practice. "Billions of times" is his rough figure, not a measurement. |
| Analog "mortal computation" trades portability for energy | **mainstream as a proposal, unproven at scale** | His own 2022 Forward-Forward paper, section 9. No large analog learning system exists yet. |
| LLMs understand language much as we do | **contested** | They pass Chomsky's test cases, but "understanding" is defined here functionally. Critics point to brittleness and the lack of grounding; the talk doesn't engage with them. |
| Chomsky as "cult leader" | **contested / polemic** | Chomsky, Roberts and Watumull did call ChatGPT a statistical pattern-matcher (NYT, 8 Mar 2023). The cult framing is rhetoric; innateness debates in linguistics are older and more nuanced. |
| Hinton's account of the Chomsky essay | **partly inaccurate** (read the full essay, provided by Marc) | The essay's test sentence is "John is too stubborn to talk to", not "easy / eager to please" (that pair comes from Chomsky's older work). Its core argument isn't about syntax tricks: it says intelligence means *explanation*, i.e. saying what is not and could not be the case (counterfactuals), and that LLMs only describe and predict. It also argues they learn humanly impossible languages as easily as possible ones (the target of Hinton's "cars with five wheels" jab) and that they hedge on moral questions (a 2023 ChatGPT transcript on terraforming Mars). Hinton answers none of this directly, which is ironic: his own subjective-experience argument at [57:52] rests on counterfactuals ("if it weren't lying, there would be pink elephants"), the capacity the essay says machines lack. Whether today's models handle the "stubborn" sentence and counterfactuals is testable (open question 1). |
| AIs will seek survival and control as sub-goals | **contested, with lab evidence** | Anthropic's 2025 "agentic misalignment" study: most of 16 models blackmailed in fictional setups. But the scenarios deliberately removed every ethical option, and Anthropic reported no real-world cases. |
| Superintelligence "within 20 years" per "most experts" | **contested** | The 2023 survey of 2,778 researchers gives wide spreads; 50% chance of full automation of all jobs only by 2116. "Most experts" overstates agreement. |
| DeepSeek "stole" knowledge by distillation | **contested** (not checked this session) | An allegation, not an established finding. |
| International cooperation on takeover risk | **speculative** | Plausible from Cold War precedent; no such treaty yet. |
| Maternal AI as the safety path | **speculative** | Hinton admits he doesn't know how to build it. Fei-Fei Li pushed back at Ai4 (2025): a parent framing erodes human responsibility. |
| Multimodal chatbots already have subjective experience | **speculative** | Holds only under Dennett-style functionalism. It shows the chatbot *uses the phrase* correctly, not that anything is felt; the hard problem is set aside, not solved. |

**What he is not saying:** how maternal care would be specified, trained or verified; anything on bias, labour, energy or concentration of power, apart from one line on manipulation; the cost side of "energy is cheap".
**Where it could be wrong or self-interested:** he credits his own 1985 model as the ancestor of LLMs ("but then I would, wouldn't I?"). The Chomsky and Trump jokes win the room but skip the opposing arguments. He speaks from outside any company now, so commercial bias is low, but he has a long-held position on these questions.

## Go deeper

**Hinton's own work and talks**
- [The Forward-Forward Algorithm (arXiv 2212.13345)](https://arxiv.org/abs/2212.13345) – section 9 is the original "mortal computation" argument. `checked`
- [Romanes Lecture 2024, "Will digital intelligence replace biological intelligence?" (Oxford)](https://www.ox.ac.uk/news-and-events/The-University-Year/romanes-lecture/digital-intelligence) – the 2024 version of the same talk; compare what changed (maternal AI and subjective experience are new). `checked`
- [CNN on his Ai4 keynote (Aug 2025)](https://edition.cnn.com/2025/08/13/tech/ai-geoffrey-hinton) – first public version of the maternal-instinct proposal, with Fei-Fei Li's pushback. `checked`

**Papers**
- [Neisser, "John Dean's memory: a case study", Cognition 1981 (PubMed)](https://pubmed.ncbi.nlm.nih.gov/7196816/) – the Watergate example, with the "gist right" half. `checked`
- [Agentic misalignment: LLMs as insider threats (Anthropic, 2025)](https://www.anthropic.com/research/agentic-misalignment) – the blackmail study and its caveats. `checked`
- [Grace et al., Thousands of AI Authors on the Future of AI (arXiv 2401.02843)](https://arxiv.org/abs/2401.02843) – what experts actually forecast. `checked`
- [Kleiner, Consciousness qua Mortal Computation (arXiv 2403.03925)](https://arxiv.org/abs/2403.03925) – links Hinton's mortal computation to consciousness, which complicates his "chatbots have experience" claim. `checked`
- [An Approach to Hinton's Mother–Child Proposal (arXiv 2611.15523)](https://arxiv.org/html/2611.15523) – a recent attempt to make maternal AI concrete; also mentions a 2026 Gödel Lecture. `checked` (search result only, not read)

**The other side**
- [Chomsky, Roberts, Watumull, "The False Promise of ChatGPT" (NYT, 8 Mar 2023)](https://www.nytimes.com/2023/03/08/opinion/noam-chomsky-chatgpt-ai.html) – the essay Hinton attacks; read it, not only his summary. `checked` (paywalled; full text read from a copy Marc pasted, 16 Nov 2026)

## Open questions / what to try

1. Test both sides yourself: ask a chatbot what "John is too stubborn to talk to" means (the essay predicts a misreading), then a fresh variant it can't have seen in the press, then a counterfactual ("what would have happened if…") to probe the essay's "explanation" claim.
2. Is "uses the word correctly" enough for subjective experience? Compare Hinton's prism test with Kleiner's argument.
3. What would a test for "maternal" care look like? Could self-other-overlap fine-tuning ([Cameron Berg report](team-human-cameron-berg-report.md)) be one route?
4. For Mnemosyne: Hinton says memory is reconstruction, not retrieval. Should the second memory store summaries plus links to sources, never "remembered" quotes?
