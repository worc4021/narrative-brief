# Writing narration for the ear

The listener cannot re-read a sentence and may be walking. They always hear the
audio, but they may glance away and back. Seven rules, each with a before and after.
The first and the last are taken from real briefs.

## 1. Replace your session's labels

After hours of work, your plan IDs, function names and coined abbreviations feel
like shared vocabulary. They are not. Each one makes the listener stop and recall
what it points to while the voice moves on.

> **Before:** "The chain runs from P1, through derivatives, to rendered Modelica
> embeddings, to builder sims, foil replays, and finally the boat. P1 is the first
> link." On screen: a flowchart of `P1 → T2 → E1 → E3 → E4 → B1`.
>
> **After:** "Phase three ends with the coupled foil inside a full boat simulation.
> Five steps get it there, and this one comes first: making the foil library a
> proper, installable module." On screen: the same flowchart, with each box saying
> what the step *is* ("library becomes a module", "derivatives for the simulator",
> "foil inside Modelica"…), and the first box highlighted.

If a term really is part of the listener's daily vocabulary (`FSI`, `CFD`), declare
it in the deck's `vocabulary`. The renderer flags every other abbreviation and
identifier it hears.

Never define a standard domain term. The listener knows what a Jacobian is; telling
them costs time and goodwill.

## 2. Round numbers aloud; put the exact ones on screen

A number heard once is gone. A number on screen stays while the voice explains it.

> **Eye only:** "p99 exceeds 800ms from 14:20 (see fig. 3), a >2x regression."
>
> **Ear:** "From twenty past two, the slowest one percent of requests take more than
> twice as long." On screen: `p99: 400 → 838 ms after 14:20`.

Symbols, units and operators are spoken the way you would say them aloud: `1e-8`
becomes "one times ten to the minus eight", and `>=` becomes "at least".

## 3. Never point at the screen

They may be looking at the road. Name the thing instead of gesturing at it.

> **Eye:** "As you can see in the plot above, the orange trace departs first."
>
> **Ear:** "The orange trace, which is the cache miss rate, climbs first."

## 4. Name the subject on every slide

A glance away of a few seconds is enough to lose the thread. A slide that opens by
pointing back ("It…", "This…", "They…") is lost with it.

> **Before (slide 4):** "This means the fix is configuration, not code."
>
> **After (slide 4):** "Both failures trace to the cache expiry setting, so the fix is
> configuration, not code."

## 5. Show on screen what the voice describes, never the same words

The audio always plays. A bullet list that restates the narration competes with the
voice and adds nothing.

> **Before:** narration "Today the FSI assembly only exists in a test build. Its
> sources sit under tests support, and its C header calls itself test-only…".
> On screen: "Built **only when tests are built** / Sources sit in
> `tests/support/ll_fsi` / Header says **test-only**".
>
> **After:** the same narration. Title: "The foil library only builds inside the
> test suite". On screen: a two-column diagram, *today* (test build → smoke check at
> one fixed point) against *needed* (installed module → called by a running
> simulation), with the missing arrow highlighted.

Text that does belong on screen is anchors: labels, exact numbers, and the names of
options being compared. Keep it to 20 words at most.

## 6. One idea per slide

A dense paragraph becomes three slides. Slide count is nearly free; only narration
length costs.

> **Eye, one slide:** "The overnight run completed with 40 of 42 checks passing. The
> two failures both hit the checkout endpoint above 800ms and both began after the
> cache change deployed, which suggests a configuration problem rather than a code
> defect, so the fix is likely the expiry policy rather than the handler."
>
> **Ear, three slides:**
>
> 1. *Forty of 42 checks passed overnight.* "Forty of the forty-two checks passed
>    overnight."
> 2. *Both failures started with the cache change.* "Both failures hit checkout, and
>    both started right after the cache change went out."
> 3. *The fix is configuration, not code.* "Both failures trace to the expiry policy,
>    not the handler. The fix is a setting, not a code change."

## 7. Start with the point, not an announcement of it

Every brief from 9 to 12 December opened with the same sentence. It named the
slide's role and said nothing about its content. Heard in every brief, it marks the
brief as a template.

> **Before (slide 1):** "Here is the bottom line. The FSI coupling code no longer
> lives inside the test suite. It is a module of the LL library now…"
>
> **After (slide 1):** "The FSI coupling code no longer lives inside the test suite.
> It is a module of the LL library now…"

Nothing is lost when the announcement goes; the outcome simply arrives two seconds
earlier.

The same goes for the last slide ("To hand over:", "To sum up:") and for any slide
that opens "Here is what…". Say the thing. A structure signal earns its place only
when it carries content: "Two things are untested: three-dimensional meshes and the
coarse time step" previews the slide; "Here is what I have not verified" does not.

## Length

About 20–45 seconds per slide. The whole brief takes ninety seconds to three minutes,
with a hard stop at four (six for a `concept` brief). If it will not fit, the brief is
trying to do two jobs: split it. The renderer warns on both limits, estimated at 150
words a minute.
