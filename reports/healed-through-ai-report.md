# Healed through A.I. (The Age of A.I., S1 E2) – report

- **Video:** "Healed through A.I. | The Age of A.I.", YouTube Originals, host Robert Downey Jr., 39:55 – https://www.youtube.com/watch?v=V5aZjsWM2wo
- **Released:** December 2019 (per Engadget/Tubefilter coverage, see Go deeper)
- **Report date:** 2026-11-07
- Summary and analysis in my own words. Source: auto-generated English captions (names fixed by hand). Transcript not saved.

## In one paragraph
AI can give people back functions the body has lost, and the same techniques scale healthcare where doctors are scarce. Two stories carry it: Google's Project Euphonia trying to understand (and then re-voice) ex-NFL player Tim Shaw, who has ALS; and a Google/Verily eye-scan model screening diabetic patients for retinopathy in rural India. It ends on the hope that AI becomes "the world's greatest diagnostician" and, far off, preventive medicine.

## Content by chapter
- **Fixing Death [0:00–2:53]** Life expectancy rose from ~45 to ~80 in a century; framing: AI to predict illness, not just react.
- **Tim's Story [2:53–6:48]** Tim Shaw's NFL career, ALS diagnosis, and what losing speech costs his family. [5:03] His phone didn't recognise "Dad", so he renamed his father "Yo-yo".
- **Communication development [6:48–10:43]** Euphonia has two goals: better recognition of impaired speech, and recreating a person's old voice. Standard models work for ~90% of speakers; they fail for people like researcher Dimitri Kanevsky. A one-person model works but doesn't scale.
- **Developing ALS voice software [10:43–14:29]** The ALS ice bucket challenge funded ALS TDI, whose voice-sample database attracted Google [11:35].
- **Machine learning [14:29–16:14]** Tim recorded ~2,000 phrases; researchers tune the recognizer and test it on new sentences. Dimitri recorded ~15,000, too many to ask of anyone [14:07].
- **Preventing blindness [16:14–27:31]** Diabetic retinopathy is symptomless early but treatable; India has ~11 eye doctors per million vs ~74 in the US [17:21]. Over 100,000 scans graded 1–5 trained the model [19:30]; in Aravind clinics results come back in seconds with a referral, so a patient can get same-day laser treatment [22:01]. Pedro Domingos: AI makes intelligence cheap [23:49]. Teasers: heart-risk signals in eye images, cancer DNA in blood, mental health via voice/face markers [25:56].
- **Voice synthesis [27:31–37:11]** DeepMind builds a model of Tim's pre-ALS voice from old interviews. The home demo [30:57–32:30]: personal and pooled models get several phrases right and some badly wrong ("help me take a shower"); no way yet to correct errors. Tim hears his voice read his 2019 letter [34:15].
- **Just the beginnings [37:11–end]** Researchers want to extend to stroke, MS, other languages. Tim's family closes on living in today.

## Analysis
1. **ML can personalise recognition for atypical speech.** *Mainstream.* Google's own research confirms a two-step approach (general model, then fine-tune on a person's speech) with large gains, and a corpus now past 1 million utterances. The film shows the early, rough state; later work widened to more languages.
2. **Voice recreation from archived audio.** *Mainstream as a proof of concept; product reach unclear.* Google and DeepMind both published it as a six-month proof of concept using WaveNet-family models on Tim's interviews. Not shown: whether it generalises to people with no archive of clear recordings (Tim was a public figure with years of radio/TV).
3. **AI screening for diabetic retinopathy can match specialists.** *Mainstream for accuracy in studies; contested for real-world benefit.* The 2016 JAMA paper reports specialist-level detection on ~118k images. But the CHI 2020 field study in Thai clinics found problems the film doesn't show: image quality, workflow friction, and patients worried about false positives and extra travel. The film shows the optimistic case in one clinic.
4. **"No healthcare because nobody needs it" / AI immune system [37:11].** *Speculative.* Stated as a distant goal, no evidence offered.
5. **Mental-health markers in voice and phone use [25:56].** *Contested/early.* Asserted, not evidenced in the film.

**Not said:** how well the Euphonia demo actually scored (only anecdotes); who owns the voice data; costs and who pays; regulatory approval; false-negative rates. **Self-interest:** a Google-affiliated production with Google and Verily staff as the experts, so it is also a brand film. The ending is emotional by design, which can make early prototypes feel more finished than they are.

## Go deeper
**Primary (Google / DeepMind)**
- How Tim Shaw regained his voice – https://blog.google/company-news/outreach-and-initiatives/accessibility/how-tim-shaw-regained-his-voice/ – Google's own account. `checked`
- Using WaveNet technology to reunite speech-impaired users with their original voices – https://deepmind.google/blog/using-wavenet-technology-to-reunite-speech-impaired-users-with-their-original-voices/ – technical side of the voice recreation. `checked`
- Project Euphonia's personalized speech recognition for non-standard speech – https://research.google/blog/project-euphonias-personalized-speech-recognition-for-non-standard-speech/ – the method and results. `checked`

**Papers**
- Disordered speech data collection: lessons at 1 million utterances (Interspeech 2021) – https://research.google/pubs/disordered-speech-data-collection-lessons-learned-at-1-million-utterances-from-project-euphonia/ – how the data was gathered. `checked`
- Project Euphonia: expanded data collection and evaluation (Frontiers in Language Sciences, 2025) – https://www.frontiersin.org/journals/language-sciences/articles/10.3389/flang.2025.1569448/full – where the project went since the film. `checked`
- Gulshan et al., JAMA 2016, doi:10.1001/jama.2016.17216 – the retinopathy model paper. Found by search with citation details only; I did not open the article. `checked` (citation only)
- Beede et al., CHI 2020: human-centered evaluation in Thai clinics – https://dl.acm.org/doi/fullHtml/10.1145/3313831.3376718 – what happened outside the demo; best counterweight to the film. `checked`
- Reproduction study of the retinopathy paper using public data (PLOS ONE) – https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0217541 – notes the original code is not available. `checked`

**Coverage and context**
- Engadget on the series release – https://www.engadget.com/2019-12-18-youtube-age-of-ai-now-available.html – release date. `checked`
- ALS TDI press release on the series – https://www.pr.com/press-release/801927 – the partner's view. `checked` (a press release, so not independent)
- Tim Shaw, Wikipedia – https://en.wikipedia.org/wiki/Tim_Shaw_(American_football) – background. `checked`

Sources agree on the facts of the voice project. The date of Tim's decline differs by source (the film says 2012 for first symptoms; one source says his voice deteriorated in 2014), which is likely symptoms versus speech loss, not a conflict.

## Open questions / what to try
1. Read the Beede CHI paper next to the film's clinic scene: what was left out?
2. Would voice cloning work for someone with no recording archive? Search for follow-up papers after 2019.
3. Compare the personalised-model approach with what the same people say in the 2025 Euphonia paper about accuracy today.
4. For Marc's UX angle: the demo error "help me take a shower" and the missing correction feature are a good case study of recognition errors with real stakes.
