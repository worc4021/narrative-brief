# What makes a brief land: evidence review and audit

*Prepared 2026-12-09. Inputs: two papers from the user's Mendeley library, an
external literature review, and an audit of eleven briefs produced with this
plugin between 26 Nov and 9 Dec 2026.*

## 1. The problem, measured

The complaint: the slides do not carry much information on their own, and the
narration uses abbreviations the listener has to decode. An audit of the eleven most
recent `deck.json` files left in session scratchpads confirms both, and finds a
third problem.

| Deck | Spoken length | Bullet words also in narration | Session-local IDs used |
|---|---:|---:|---|
| FSI Phase 3, P1 | 3 min 56 s | 67 % | P1 ×6, E1 ×5, T2, E3, E4 ×3, B1, A2 ×2 |
| T1 for dummies | 4 min 40 s | 83 % | T1 ×6, D5 ×4, L10, M40, Q200, M440… |
| PBI 9741 smoke package | 3 min 12 s | 64 % | (CI ×5, `ll_emit`, `ci_smoke`…) |
| Hull water proxy models | 3 min 46 s | 66 % | AC50 ×4, L0–L5 |
| Tools.Newton after phase 4 | 5 min 8 s | 74 % | G4 ×4, G5, KLU ×6 |
| How the Moth lap is designed | 6 min 18 s | 71 % | — |
| Why the shipped foil left its oracle | 4 min 5 s | 58 % | — |
| L10 Task 9 | 4 min 5 s | 69 % | Task 9, Task 10, L9 |
| FSI L10 end to end | 5 min 56 s | 68 % | L9, L10, PBI 9632 |
| Laser lap since Friday | 5 min 27 s | 72 % | SR1 ×4, MA57, MC19 |
| Foiling dinghy model data | 6 min 11 s | 80 % | V1, V3, WASZP ×6 |

(Length estimated at 150 spoken words per minute.)

**Finding 1 — the jargon is mostly session-local, not domain jargon.** The listener
is an expert; "Jacobian", "CFD" and "Dymola" cost them nothing. What costs them is
the agent's private vocabulary: plan-item IDs (P1, T2, E1, D5, G4), branch and task
numbers, function names (`ll_emit`, `StepPP`), and abbreviations the agent coined
or absorbed from a plan document during hours of work ("ABI 4", "R and J at p, x").
Each one is a pointer the listener must dereference from memory, mid-sentence, with
no way to pause the audio and look it up. The worst deck used 25 such tokens in
four minutes; its opening slide is a flowchart of six bare IDs.

**Finding 2 — the slides are a lossy copy of the narration.** Between 58 % and 83 %
of the content words in on-screen bullets also appear in that slide's narration. The
bullet list is the narration compressed. Because the audio is always playing, the
listener hears the point and reads a shorter copy of it at the same time, and the two
compete for the same verbal channel. This is the "slides are not informative"
complaint in numbers: the slide adds nothing the voice did not already say. It should
show what the voice is describing (the structure, the comparison, the number) rather
than repeat it.

**Finding 3 — the briefs are too long for their own rules.** The skill says "target
90 seconds to 3 minutes, hard stop at 4". Eight of eleven decks exceed four minutes;
the longest runs past six. Slide titles are mostly topic labels: only about one in
four states a claim.

## 2. What the two library papers say, and where they transfer

### Jordan et al. 2020, *Optimizing Lectures From a Cognitive Load Perspective*

AEM Education and Training 4:306–312, doi:10.1002/aet2.10389.

A commentary that frames lecture design in cognitive load theory: working memory is
small, and the load on it splits into **intrinsic** (the difficulty of the material
for this learner), **extraneous** (cost added by the presentation) and **germane**
(effort spent building lasting schemas). Its Table 1 gives twelve tips. The ones that
transfer to a narrated brief:

| Tip | What it means for a brief |
|---|---|
| Focus content only on the objectives | Cut "what went wrong on the way" slides unless the listener must act on them |
| Visual aids that emphasise imagery over text | Diagrams and charts over bullet lists |
| Activate prior knowledge | Open from where the listener last was ("On Monday you approved X") |
| Limit the amount of material | A hard budget on ideas per brief, not only on minutes |
| Align content to learner level | The listener is expert in the domain and novice in this session; see §3 |
| Simple to complex | Establish the one mental model before the details that hang off it |
| Use schema / chunk meaningfully | Name the 3–4 chunks up front and stick to them |
| Worked examples | Show one concrete case end to end before the general rule |

Two cautions. The paper leans on Miller's "seven plus or minus two"; its own
reference list includes Cowan (2001, 2010), whose estimate of about **four chunks**
is the current one. And its arguments are for a live lecture in a room, where the
speaker can see confusion and repeat; a brief has no such loop, which raises the bar
on everything above.

The most directly useful line: listeners can comprehend about 400 words a minute
while speakers produce about 125, and the spare capacity goes to distraction unless
the material occupies it. For a listener on a train, that spare capacity is already
spoken for.

### Gottlieb et al. 2024, *Educator's blueprint: A how-to guide for creating high-quality slides*

AEM Education and Training 8:e11022, doi:10.1002/aet2.11022.

Ten practical strategies from experienced speakers. Expert guidance rather than
experiment, but grounded in Mayer and Paivio. The ones that transfer:

- **Avoid the "slideument".** Do not duplicate the spoken words on the slide; text
  and speech compete for the same verbal channel, and people read rather than
  listen. This is Finding 2 above.
- **One idea per slide; minimal text.** The skill already says this.
- **Present data effectively.** Do not paste a figure made for a paper; rebuild it
  around the one point, split it across slides or grey out what is not yet being
  discussed, and turn numbers into visual quantities.
- **Images must earn their place.** An image is there to link the words to a
  concrete case, not to fill space.
- **Consistency.** One colour meaning, one layout, throughout.

"Three to five words per line, phrases not sentences" transfers directly: the
narration plays the speaker's part. The audit's problem is not that the bullets are
too long but that they say the *same* thing as the voice. Gottlieb's fix is the one
that applies: rebuild the visual around what the speaker is pointing at, so the
screen shows a diagram, chart or comparison and the words on it are labels.

## 3. Wider literature

**Framing caveat.** Most of this evidence comes from short lab studies of novices
learning causal explanations. Our listener differs in five ways:

- an expert in the domain;
- new to this session;
- on a phone;
- able to pause;
- often half-attending.

Each finding below is filtered through that gap. **[v]** marks a source checked
against its abstract or full text during this review. **[m]** marks a standard
citation that was not re-fetched.

### 3.1 Multimedia learning: what goes on screen vs in the voice

**Independent pooled estimate.** Noetel et al. (2022, *Rev. Educ. Res.* 92:413,
doi:10.3102/00346543211052329) [v] pooled 29 meta-analyses covering 1,189 studies.

- Design principles average g = 0.38.
- They matter far more for **complex** material (g = 0.70) than simple (0.20).
- They matter more when the **system sets the pace** (g = 0.41) than when the
  learner does (g = 0.27).

A narrated brief is complex and system-paced, so it sits at the high end.

**Modality and redundancy.** These decide the split between screen and voice.

- Explaining in speech rather than on-screen text helps: modality, Ginns 2005,
  d = 0.72 [m].
- Verbatim on-screen text that duplicates the narration mildly hurts: Mayer median
  d = 0.10 against it.
- **Short keyword labels added to narration help.** Adesope & Nesbit 2012 found
  g = +0.29 for adding text to audio [m]. Mayer & Johnson 2008 found the same for
  2–3-word labels that echo the narration [v].

So the screen should carry *anchors*, not sentences. Our current bullets are
sentence fragments that paraphrase the narration (Finding 2): the worst of both.

**Transient information effect.** Long spoken passages overload working memory
because speech cannot be re-read. For long or technical content, the modality
advantage can reverse (Leahy & Sweller 2011, 2016) [v]. Mayer himself notes that
printed words help "when the verbal material contains technical terms".

> **This partly overturns a core rule of the current skill.** The skill says "the
> voice carries precision, which frees the visual to carry only shape." The evidence
> says the opposite for exact values. Speech is transient, so a number heard once at
> 150 words a minute is gone. **Say the rounded number aloud ("about forty percent")
> and put the exact figure on screen**, where it persists. The skill's instinct to
> *say* the number is right; leaving it *only* in the voice is what fails.

**Pre-training.** Name the key parts and their properties before explaining how they
interact: d = 0.78, supported in 10 of 10 tests (Mayer 2021) [v]. There is no
independent meta-analysis, so treat it as consistent but lab-specific. It is the
direct remedy for Finding 1.

**Coherence.** Cut seductive details: d = 0.86 (Mayer). Removing them gives g = 0.33
(Sundararajan & Adesope 2020) [m].

**Contiguity.** Speak about what is on screen at that moment, and label charts
directly: d ≈ 0.72–0.78 (Ginns 2006) [m].

**Segmenting.** Short learner-controllable chunks: g ≈ 0.32–0.36 (Rey et al.
2019) [m]. The plugin already does this.

**Voice.** The old "human beats synthetic voice" finding does not hold for modern
neural text-to-speech, which matched a recorded human on learning and credibility
(Craig & Schroeder 2017) [v]. The edge-tts voices are fine.

### 3.2 Expertise reversal: expert in the domain, novice in the session

Help that benefits novices becomes redundant, or even harmful, for experts
(Kalyuga et al. 2003 [m]; Kalyuga 2007 [v]). The first meta-analysis (Tetzlaff et
al. 2025, *Learning & Instruction* 98:102142) [v] found the effect **asymmetric**:

- withholding support from novices hurts more (d ≈ 0.51);
- giving support to experts costs less.

Expertise is specific to the knowledge in question. You have schemas for Newton
methods and lifting lines. You have none for what the agent named things in this
session, which option is "B", or what was tried and abandoned.

So the rule splits in two:

- **never define standard domain terms;**
- **always introduce session-coined ones**, and when unsure, explain.

### 3.3 Listening, speech rate and abbreviations

**Listening vs reading.** Comprehension is about equal overall: g = 0.07, not
significant (Clinton-Lisell 2022) [v].

**Speech rate.**

- Recognition is best around 170–190 words a minute for news, and lower for denser
  content (Rodero 2016) [v].
- Lecture video tolerates 1.5–2× playback (Murphy et al. 2022) [v], but the authors
  caution against generalising to highly technical material.
- Target about 150 wpm for dense content and keep a speed control.

**Abbreviations.** No peer-reviewed experiment tests acronyms in *listening*
specifically; this is a genuine gap.

- **Bullock et al. 2019** (*Public Underst. Sci.* 28:845, n = 650, randomised
  controlled trial) [v] is the closest evidence. Jargon lowered processing fluency,
  and **providing definitions did not restore it**. Comprehension itself was not
  measured.
- An unreviewed n = 98 study found unexplained abbreviations raise perceived
  difficulty and exclusion, and that a single expansion only partly helps (Hales et
  al. 2017) [v, weak].
- Taken together: **replacing a coined term with plain words beats defining it.**

### 3.4 Attention, interruption and tune-out

**Fragmented mobile attention.** On the move, attention comes in bursts of about
4–8 s (Oulasvirta et al. 2005) [m].

**Interruptions cost more than their length.** In Altmann et al. 2014 [v]:

- 2.8 s interruptions **doubled** sequence errors;
- 4.4 s interruptions **tripled** them.

Suspended goals decay and need cues to resume (Altmann & Trafton 2002) [m]. A slide
whose meaning depends on the previous one is lost after a glance away.

**Interpolated testing.** Quick tests between segments of a 21-minute lecture
(Szpunar et al. 2013, *PNAS*) [v]:

- mind-wandering fell from 41 % to 19 %;
- final test scores were 90 % vs 68 %.

The testing effect itself is about g = 0.50 (Rowland 2014) [v, via a secondary
source].

**Folklore to ignore.** The "10-minute attention span" and "8-second goldfish"
claims have no real basis (Bradbury 2016) [v]. Engagement with MOOC videos does
drop past about 6 minutes (Guo et al. 2014) [m].

### 3.5 Decision communication and handover

**BLUF, Minto and military briefing formats** are expert guidance; no controlled
trials were found.

**Clinical handover has the strongest real-world evidence.** I-PASS (Starmer et al.
2014, *NEJM* 371:1803) [v] ran across nine hospitals and 10,740 admissions:

- medical errors fell 23 %;
- preventable adverse events fell 30 %;
- handover time did not increase.

It is a pre/post bundle that included training, not a randomised trial. Its
structure:

| I-PASS element | What it covers |
|---|---|
| Illness severity | How serious the situation is |
| Patient summary | The case in brief |
| Action list | What to do next |
| Situation awareness and contingency planning | "If X, then Y" |
| Synthesis by receiver | The listener restates what they heard |

That last element has no equivalent in our briefs today.

**SBAR** (Situation, Background, Assessment, Recommendation) shows moderate,
heterogeneous evidence of benefit, strongest for telephone handover (Müller et al.
2018) [v]. Telephone handover is the closest analogue to audio on a phone.

**Assertion-evidence slides** put a full-sentence claim in the headline and visual
evidence, not bullets, in the body.

- Sentence headlines improved recall of the main claim (Alley et al. 2006) [v].
- With 110 engineering students, they improved comprehension and reduced
  misconceptions (Garner & Alley 2013) [v].
- **Critique:** Farkas (2010) [v] calls the control slides straw men and the effects
  modest, and argues the speaker should carry the claim.
- That objection applies here: the narration always plays and carries the claim. A
  short claim title is still useful, for a different reason. A distracted listener
  who looks back at the phone mid-slide needs to recover the point in one glance,
  and the title is the text they read first (Borkin 2016). Keep it short, about ten
  words, so it works as a signal that echoes the narration rather than a second text
  to read (Mayer & Johnson 2008).

**Chart titles.** Viewers fixate on the title first, and recall follows its framing
(Borkin et al. 2016; Kong et al. 2018) [v].

### 3.6 Explaining complex things

**Worked examples.** One concrete case before the general rule: g = 0.48 (Barbieri
et al. 2023) [v]. Case comparison: d ≈ 0.50 (Alfieri et al. 2013) [m].

**The curse of knowledge**, and why mechanical checks are needed:

- Experts systematically underestimate novice difficulty.
- **Telling them to "consider the audience" does not fix it** (Hinds 1999) [v].
- This is the agent's exact position after a long session.
- So the remedy must be a mechanical check (a lint), not an exhortation in the skill.

### 3.7 Charts for quick comprehension

**Perceptual ranking.** Position on a common axis beats length, then angle, then
area, then colour (Cleveland & McGill 1984; Heer & Bostock 2010) [m].

**Gist vs comparison.** Gist is fast; comparing subsets is slow and serial, so each
chart should make the *one* comparison it is there for (Franconeri et al. 2021,
*PSPI*) [v].

**Design rules that follow:**

- direct labels, not a legend;
- colour the series that matters and grey the rest;
- about four series at most.

**Do not over-strip.** Tufte-style ink minimalism is not well supported; embellished
charts were no worse for comprehension and better for recall (Bateman et al.
2010) [m].

### 3.8 Supervising automated systems and AI agents

**Situation awareness** has three levels (Endsley 1995):

1. the state now;
2. what it means relative to the goal;
3. what happens next.

The more reliable the automation, the further out of the loop the human (Endsley
2017) [v]. That describes you after a long autonomous session.

**Agent transparency.** Showing the agent's state, reasoning and projected outcome
improves performance and calibrates trust without extra workload (Mercado et al.
2016; van de Merwe et al. 2024 review) [v].

**The warning that matters most for a persuasive narrated brief:**

- **AI explanations raised acceptance of AI recommendations whether or not they were
  right** (Bansal et al. 2021) [v].
- Explanations reduce over-reliance only when they make verification cheap
  (Vasconcelos et al. 2023) [v].
- A redesigned agent-trace interface **raised confidence without improving
  accuracy** (Grunde-McLaughlin et al. 2026, preprint) [v].

A smooth brief can make you *more* confident and *less* correct. The countermeasure
is to show what was verified, what was not, and one cheap check you can run
yourself.

**Uncertainty.** Uncertainty stated as a numeric range barely dents trust; verbal
hedges dent it more (van der Bles et al. 2020, *PNAS*, n = 5,780) [v].

### 3.9 Weak, contested or outdated

- **Learning styles:** debunked (Pashler et al. 2008) [m].
- **"Seven plus or minus two":** superseded by Cowan's ~4 chunks [m].
- **Redundancy:** verbatim text mildly hurts; keyword labels help.
- **Pre-training:** rests on one research group's tests.
- **Assertion-evidence:** the studies are small and come from the method's
  originators.
- **BLUF / Minto:** no trials found.
- **Microlearning:** a low-quality evidence base.
- **Data-ink minimalism:** contradicted by Bateman et al.

## 4. Rules for the brief

Ranked by strength of evidence × expected impact for this use case. Each rule has a
check an automated lint or a reviewer could apply.

| # | Rule | Check | Evidence |
|---|---|---|---|
| 1 | **No session-coined labels in narration or titles.** Plan IDs (P1, E3, D5), task and PR numbers, function and file names, abbreviations not in daily use. Replace them with what the thing *is* ("the library packaging step", not "P1"). Define one only if it recurs and has no short plain name, and then *before* first use | Abbreviation/identifier count in narration = 0 outside an allowlist | Bullock 2019 RCT; Hinds 1999; pre-training d = 0.78; audit Finding 1 |
| 2 | **The screen shows what the voice describes, never a paraphrase of it.** Because the audio always plays, on-screen sentences compete with it. Use a diagram, chart or comparison table; text on screen ≤ ~15 words, as labels and exact numbers | Bullet-to-narration vocabulary overlap well below today's 58–83 %; words ≤ 15 | Modality d = 0.72; redundancy; keyword labels g = +0.29; Mayer & Johnson 2008; Gottlieb 2024; audit Finding 2 |
| 3 | **Each slide title is a short claim (about ten words), with its number** if it has one. "FSI code only builds inside the test suite", not "Where the FSI code lives today". It re-orients a listener who glances back | Title contains a verb; ≤ ~10 words | Borkin 2016; Alley 2006; Garner & Alley 2013; signalling g ≈ 0.3–0.7 (contested: Farkas 2010) |
| 4 | **Exact numbers on screen, rounded numbers in the voice.** Amends the current "voice carries precision" rule | Every number spoken also appears on the slide | Transient information effect (Leahy & Sweller) |
| 5 | **Slide 1 is the bottom line**: outcome in a sentence, confidence, whether a decision is needed. **Last slide is a recap**: bottom line again, action list, "if X then Y" contingencies, the decision as a one-word answer | Structural check on slides 1 and N | I-PASS (−23 % errors); SBAR; BLUF guidance |
| 6 | **Show verification and gaps.** What was tested against what, what was *not* checked, and one cheap check you can run yourself. Uncertainty as numbers ("12 of 12 cases pass; 3-D meshes untested"), not hedges | At least one "not verified" statement per `results`/`recap`/`decision` brief | Bansal 2021; Vasconcelos 2023; van der Bles 2020 |
| 7 | **Every slide survives a glance away.** The narration names its subject explicitly: no "as I said", no pronoun whose referent is on the previous slide. A look back at the screen re-orients the listener through the title and visual | No narration opens with "It"/"This"/"That" + verb | Altmann 2014; Oulasvirta 2005 |
| 8 | **Never explain standard domain terms; always introduce session terms.** Spend the explanation budget on what is new: the path taken, surprises, what was ruled out | Reviewer check | Expertise reversal (Tetzlaff 2025; Kalyuga 2007) |
| 9 | **Hold the length budget.** About 20–45 s per slide; ≤ 4 min total (≤ 6 for `concept`). The renderer should warn, not just the prose | Narration words ÷ 150 wpm; renderer warning | Segmenting; transient information; Guo 2014; audit Finding 3 |
| 10 | **Cut what does not change the conclusion.** The agent's journey ("mistakes on the way") gets a slide only if it changes what you should do | Reviewer check | Coherence d = 0.86 |
| 11 | **Charts make one comparison**: position on a common axis, direct labels, hero series in colour, the rest grey, ≤ 4 series, message in the title | `svg` visual review | Cleveland & McGill; Franconeri 2021 |
| 12 | **One concrete case before the aggregate** | Reviewer check | Worked examples g = 0.48 |
| 13 | **Conversational second person**, about 150 wpm, with a speed control | — | Personalisation g = 0.30–0.54; Rodero 2016 |
| 14 | *Optional:* one prediction question before the key result ("Would you expect the coarse mesh to be the bottleneck?") | — | Szpunar 2013; Carpenter & Toftness 2017 (modest) |

## 5. Addendum (2026-12-12): hollow phrases and repeated openers

### 5.1 The problem, measured

The complaint: every brief opens with the same sentence, "Here is the bottom line."
An audit of the 30 `deck.json` files in session scratchpads shows that the 0.2.0
release on 9 Dec caused it.

| Decks | Slide 1 opens "Here is the bottom line." | Last slide opens "To hand over" / "To sum up" |
|---|---:|---:|
| Before 9 Dec (14 with slides) | 0 | 0 |
| From 9 Dec (12) | **12** | 6 |

The source is a single sentence. The worked example in `references/deck-schema.md`
is the only complete deck the agent sees, and its first narration begins "Here is the
bottom line." SKILL.md's heading "bottom line first" and the rule "the last slide is
the handover" reinforce it. Language models copy the surface form of their
demonstrations, not only their structure. The style of a demonstration carries over
even without an instruction to imitate it (see the in-context-learning survey work,
e.g. arXiv 2404.07546). One example therefore produces one opener, every time.

Other role announcements follow the same pattern: "Here is what I have not
verified.", "Here is what the branch adds to CI time…", "Here is the order I would
propose.", "To hand over:".

### 5.2 What the evidence says

**Signals help only when they carry content.** The distinction that matters is not
"signposting or none" but what the signal says.

- Spoken signals that expose the *structure of the content* (preview summaries,
  "the second cause is…", headings) improved problem-solving transfer in all three of
  Mautone & Mayer's experiments, including spoken-only and narrated-animation
  versions (2001, *J. Educ. Psychol.* 93:377) [v].
- In lectures, **macro-markers** (explicit statements of how the information is
  organised and where the major transitions are) improved recall. Low-level
  **micro-markers** ("well", "so", "now") did not (Chaudron & Richards 1986,
  *Applied Linguistics* 7:113) [v]. A later study of an authentic lecture found that
  naturally occurring micro-markers did help L2 listeners (Flowerdew & Tauroza
  1995) [m], so the effect is not settled.
- "Here is the bottom line" is neither. It names the *slide's role*, not its
  content. Its position (slide 1) and the claim title already say that it is the
  main point, so it repeats what the listener already knows and costs about two
  seconds of audio each time. A content-bearing version names the content: "Two
  things changed since Friday", "The fix is a setting, not code".

**Classic style: present the subject, not the act of presenting.** Pinker (*The
Sense of Style*, 2014) [m] and Hyland's work on metadiscourse [m] separate discourse
that guides the reader through the content from discourse about the text itself
("In this section I will…"). Writing guides treat the second as filler. It is
expert guidance, not experiment.

**Fewer words get more response.** Rogers & Lasky-Fink sent 7,002 school-district
leaders a survey request. Cutting five sentences from a 127-word email raised the
response rate from 2.7 % to 4.8 %. Readers also judged the shorter request as less
effort (*Writing for Busy Readers*, 2023; reported by the authors) [v, secondary].
It is one field experiment on one population, but it is the rare field test of
concision.

**Needless verbal complexity lowers how competent the author seems.** Oppenheimer
(2006, *Appl. Cogn. Psychol.* 20:139) [v] found this, mediated by processing fluency.
The finding is about long words, not stock phrases. The mechanism (text that is
harder to process is judged more harshly) is the relevant link.

**Formulaic phrasing reads as machine-written, and that perception costs trust.**
Readers cannot reliably tell LLM text from human text. Their *belief* that a text is
LLM-written still lowers their ratings of its quality and trustworthiness (arXiv
2601.15556, 2026) [v, preprint]. No controlled study isolates stock phrases as the
cause. A phrase the listener hears at the start of every brief is the cue most
likely to trigger that belief: repetition across briefs is exactly what makes a
phrase recognisable as a template.

**Verbal confidence words are read inconsistently.** Kent's CIA memo found readers
spread "serious possibility" from 20 % to 80 % (1964) [v]. Readers of IPCC
probability terms deviated from the intended ranges even with the guidelines in
front of them (Budescu et al. 2009) [v]. This extends §3.8: "I am fairly sure why",
from the same worked example, is a hedge. "Reproduced twice locally; not tried on
production" is the countable version.

**BLUF is about order, not wording.** AR 25-50 puts it as "state purpose and main
point up front" [v, via course material]. The regulation asks for the bottom line in
the first sentence. It does not ask for those words.

### 5.3 Rules that follow

| # | Rule | Check |
|---|---|---|
| 15 | **The first sentence of a slide is content, never an announcement of what the slide is.** No "Here is the bottom line / what / where", "To sum up", "To hand over", "Let me walk you through", "The key takeaway is". Slide 1 starts with the outcome itself | Renderer flags narration that opens with a stock announcer |
| 16 | **Structure signals must name content.** "Two causes. The first is the pool…" is a macro-marker and helps. "Here is the next point" is not | Reviewer check |
| 17 | **Vary the worked examples.** Any example deck must open each slide differently and never with an announcer. Give two or more examples of different `kind`s, so no single surface form is copied | Review of `deck-schema.md` and `narration-style.md` |
| 18 | **No two slides in a deck open with the same three words** | Renderer flags repeated three-word openers |
| 19 | **Confidence as counts or conditions, not adverbs.** "Fairly sure", "pretty confident", "likely" become what was checked and what was not | Renderer flags confidence adverbs in narration |

Rules 15, 18 and 19 are mechanical, which matters for the reason given in §3.6:
telling the agent to avoid a phrase works less well than flagging it. Rule 17 fixes
the cause. Rules 15 and 18 catch the next phrase that takes its place.
