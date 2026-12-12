---
name: brief
description: Produce a narrated visual briefing - slides plus voiceover, published as an Artifact for phone review. Use when the user asks to be briefed, walked through, or shown what happened rather than told in text ("brief me", "walk me through the results", "make me a video", "explain this visually"), and when an agent is blocked on a decision the user must make while away from their desk.
---

# Narrated visual briefings

Turn findings into a short narrated slide deck, published as an Artifact the user
opens on their phone.

## When to use this

Use it when the user asks to be shown rather than told, or when you are blocked on a
decision only they can make and they are away from the desk.

**Do not use it when a paragraph would do.** A brief costs ~40 seconds to render and a
minute of their attention. If the answer fits in three sentences, write three sentences.

## Who is listening

An expert in the domain who was **not here for this session**. They are listening,
always with the audio on, on a phone, between other things. They may look away for a
few seconds and look back. Two consequences drive everything below:

- **They know the field, not your session.** Never explain a standard domain term.
  Always replace the labels you picked up while working.
- **Speech is gone once heard.** The screen is where things persist, so it carries
  what they would otherwise have to hold in memory: structure, comparisons, exact
  numbers.

The evidence behind these rules is in `docs/research/briefing-evidence.md` at the
plugin root.

## The shape: main point first, actions last

Whatever the `kind`:

- **The first slide states the outcome.** In one sentence, followed by what it rests
  on and whether a decision is needed. Its first words *are* the outcome: never
  announce it ("Here is the bottom line", "In short"). The position and the title
  already tell the listener this is the main point.
- **The last slide closes the loop.** The outcome again, what happens next, and any
  "if this, then that" contingencies. For a `decision` brief, end with the question,
  phrased so it can be answered in a word. Do not label it ("To sum up", "To hand
  over"): say the next step.

Set `kind` to whichever fits; it governs the middle.

| `kind` | Middle |
|---|---|
| `recap` | What you changed -> what you verified and what you did not -> where you are stuck |
| `results` | What was run -> what it shows -> the anomaly -> what was not checked |
| `concept` | One concrete case -> how it works in general -> why it is built that way |
| `decision` | The situation -> the options with trade-offs -> your recommendation |

**Say what you did not verify.** A smooth narrated brief makes its listener more
confident whether or not it is right, so it must make checking cheap. Say what was
tested against what. Say what was *not* tested. Give one check they can run
themselves. Give uncertainty as counts ("twelve of twelve cases pass; three-D meshes
untested"), not hedges ("probably fine").

**Cut what does not change the conclusion.** The path you took, and the mistakes on
the way, earn a slide only if they change what the listener should do.

## Writing the narration

Narration is written **for the ear**, not the eye.

- **No labels from your session.** Plan-item IDs (P1, E3, D5), task and pull-request
  numbers, function and file names, and abbreviations you coined or read in a plan
  all force the listener to stop and recall what you mean while the audio runs on.
  Say what the thing *is*: "the packaging step", not "P1"; "the new outputs call",
  not "StepPP". This is the most common failure, and you will not notice it. After
  hours of work your own labels feel like shared vocabulary.
- **Declare real daily vocabulary in `vocabulary`.** The renderer flags every
  abbreviation and identifier in narration and titles. If the listener genuinely uses
  a term daily (`"FSI"`, `"CFD"`), list it in the deck's `vocabulary` and it is
  accepted. Otherwise, reword.
- **Round numbers aloud; put exact ones on screen.** "About twice as slow" in the
  voice, and `412 → 838 ms` on the slide. A number heard once is gone; a number on
  screen stays while the voice explains it.
- **Name the subject on every slide.** Never open a slide with "It", "This" or
  "They" pointing back to the previous slide, and never "as I said". Someone who
  glanced away must be able to pick up from this slide alone.
- **Open every slide with its content.** No sentence that announces what the slide
  is ("Here is what I have not verified", "To sum up"). Structure words help only
  when they carry content: "Two causes. The first is the pool…" helps; "Here is the
  next point" does not. No two slides should start with the same words. Phrasing
  repeated across briefs makes them sound like a template.
- **Confidence as what was checked, not as an adverb.** "Reproduced twice locally,
  not tried on production", not "I am fairly sure".
- Never "as you can see": name the thing instead ("the orange trace, the cache miss
  rate, climbs first").
- Short sentences, one idea each. Speak to them ("you'll want to check…").
- Spell out units and symbols the way you would say them aloud.
- **Length:** about 20–45 seconds per slide, roughly 50–110 words. The whole brief
  takes 90 seconds to 3 minutes, with a hard stop at 4 (6 for `concept`). If it will
  not fit, the brief is doing two jobs: split it.

See `references/narration-style.md` for worked before/after examples of each rule.

## Visuals

**The screen shows what the voice is describing. It never paraphrases it.** The
audio is always playing, so on-screen sentences compete with it: the listener reads
instead of listening. A bullet list that restates the narration adds nothing. Show
instead the diagram the voice walks through, the chart whose comparison it makes, or
the table of options it weighs. Put the exact numbers there too.

**Each slide title is a short claim, about ten words.** "The FSI code only builds
inside the test suite", not "Where the FSI code lives today". It is what a listener
who glances back reads first, so it should hand them the point.

One idea per slide. Slide *count* is nearly free (the fixed chrome is about 11 KB, and
each extra slide adds roughly 0.2 KB of markup); only narration *length* costs, at
roughly 8 KB of artifact per second. **Prefer more, shorter slides over fewer dense
ones** - it suits a phone better anyway.

- `markdown` for labels, exact numbers and short comparison lists. At most 20 words:
  fragments that anchor the narration, never sentences that repeat it.
- `mermaid` for flow, sequence and architecture. Rendered natively by the Artifact
  runtime - no library, no bytes.
- `svg` for charts you author from numbers you hold. Keep `font-size` at or above
  `0.022 x viewBox width` or it will be unreadable on a phone. One chart makes one
  comparison: put the values on a common axis (bars or dots, not pies or areas),
  label the series directly instead of using a legend, colour the series that
  matters and grey the rest, and show at most about four series.
- `image` for captured figures.

### Capturing figures

Whatever plotting tool produced it, **enlarge the figure's fonts before you export it**,
then write it straight to disk and reference that path in the deck.

Default axis and tick label sizes are chosen for a monitor. On a phone they become
unreadable, and no amount of downscaling afterwards recovers them - the renderer scales
the image to about 1000 px wide, so whatever was 8 pt in the original is smaller still by
the time it reaches the screen. Setting the font size at export time is the one variable
that decides whether the figure is worth including.

Export at roughly 150 DPI and at least 1000 px wide. Prefer writing to a file and passing
the path over routing a large image back through the conversation.

Crop a figure to the region that carries the argument. If a detail matters, say it in
the narration rather than expecting them to find it.

## Producing the brief

1. Write `deck.json` into the scratchpad, using its absolute path. See
   `references/deck-schema.md` for the fields and a worked example.
2. Render it with **one** command. The renderer imports as a package
   (`tools.render_brief`), so it must run with the plugin root as its working directory
   and `-m`, not by pointing `python` at the `.py` file directly. The plugin root is two
   levels above this skill's base directory (`skills/brief/`), which is given to you when
   this skill loads (a line of the form "Base directory for this skill: `<path>`").
   Substitute the real absolute paths below - do not pass the placeholders literally:

```bash
uv run --directory "<plugin-root>" --with edge-tts --with pillow python -m tools.render_brief "<absolute path to deck.json>" -o "<absolute path to brief.html>"
```

   (`${CLAUDE_PLUGIN_ROOT}` may also resolve to the plugin root where the harness expands
   it, but the skill's own base directory is the one guaranteed to be available here.)

   This must stay a single command: every extra distinct command you run is another
   chance to trip a permission prompt, and in a remote session nobody may be there to
   answer it.

   Add `--no-audio` to iterate on visuals without waiting for narration - it skips TTS
   entirely and produces a read-only brief: no audio player, and the page opens in read
   mode with every slide on one scrollable page and its transcript shown.

3. Publish `brief.html` with the `Artifact` tool. Give it a favicon and a one-sentence
   description.
4. If the brief is a `decision` and the user is away, call `PushNotification` with the
   decision needed - not "brief ready".

Read any warnings the renderer prints. They name the slide and the measured value.
The listener-load warnings flag session labels, narration over budget, slides that
open by pointing back or by announcing themselves, slides that open the same way,
confidence adverbs, long titles and wordy text. They are produced before any
speech is synthesised, so iterate with `--no-audio` until they are gone, or until
each one that is left is a deliberate choice.
