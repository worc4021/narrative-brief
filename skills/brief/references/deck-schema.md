# Deck schema

Top level — all required except `voice` and `vocabulary`:

| Field | Type | Notes |
|---|---|---|
| `title` | string | Non-empty. Shown in the top bar and as the artifact title |
| `summary` | string | Non-empty. One line, shown above the first slide |
| `kind` | string | `recap` \| `results` \| `concept` \| `decision` |
| `voice` | string | Optional. Defaults to `en-GB-RyanNeural` |
| `vocabulary` | array of strings | Optional. Abbreviations the listener uses daily (`"FSI"`, `"CFD"`). Every other abbreviation or identifier in narration and titles draws a renderer warning |
| `slides` | array | At least one |

Each slide — `visual` is optional and defaults to `{"type":"none"}`:

| Field | Type | Notes |
|---|---|---|
| `title` | string | Non-empty. A short claim, about ten words: what this slide shows, not its topic |
| `narration` | string | Non-empty. This is spoken AND shown as the transcript |
| `visual` | object | `{"type": ..., "value": ...}` |

Visual types — `value` must be non-empty for every type except `none`:

| `type` | `value` holds |
|---|---|
| `markdown` | `- ` bullets, `**bold**`, `` `code` ``, plain paragraphs. Nothing else |
| `mermaid` | Mermaid source. Rendered natively by the Artifact runtime |
| `svg` | A complete `<svg>` element with a `viewBox` |
| `image` | Path to a PNG on disk. Transcoded to WebP, deduplicated by content |
| `none` | Ignored. A narration-only beat |

Validation errors name the JSON path, e.g. `slides[2].visual.type must be one of ...`.

## Worked examples

Two decks of different `kind`s. Read them for structure, not wording: no two slides
open the same way, and no slide opens by announcing its role ("Here is the bottom
line", "To sum up"). The first sentence of each slide is already its content.

### A `decision` brief

```json
{
  "title": "Checkout latency regression after the cache change",
  "summary": "Checkout got twice as slow after the cache change. Three options, recommendation inside.",
  "kind": "decision",
  "slides": [
    {
      "title": "Checkout is twice as slow since the cache change",
      "visual": { "type": "markdown", "value": "**400 → 838 ms**, slowest 1 %\n\nSince the **14:20** deploy\n\nNeeded: **pick a fix to test**" },
      "narration": "Since the cache change went out at twenty past two, the slowest one percent of checkout requests take about twice as long. The cause reproduces on a local load test, and I need you to pick which fix to test."
    },
    {
      "title": "The slowdown starts within two minutes of the deploy",
      "visual": { "type": "image", "value": "scratch/latency.png" },
      "narration": "The overnight load test tracked the old build closely until twenty past two. Within about two minutes of the deploy, the slowest requests went from around four hundred milliseconds to over eight hundred."
    },
    {
      "title": "Expiring entries feed a loop that slows refills",
      "visual": { "type": "mermaid", "value": "flowchart LR\n  A[cache entry expires] --> B[request misses]\n  B --> C[connection pool fills up]\n  C --> D[refill is slower]\n  D --> A" },
      "narration": "The cause is a feedback loop. An expiring entry causes a miss, the miss fills up the connection pool, and a full pool makes the refill slower still. So the next expiry lands on an already slowed system."
    },
    {
      "title": "Reproduced locally, not yet tried on production traffic",
      "visual": { "type": "markdown", "value": "✓ Reproduced on a local load test\n✓ Gone with the cache change reverted\n✗ Not tried with production traffic" },
      "narration": "I reproduced the slowdown on a local load test, and it disappears when the cache change is reverted. I have not run it against production traffic, so the size of the effect there is unknown."
    },
    {
      "title": "Three fixes, each with a different cost",
      "visual": { "type": "markdown", "value": "- **Stagger expiry**: one line, load test\n- **Pool of 60**: free, database load\n- **Expire after 30 s**: more misses" },
      "narration": "Staggering the expiry with a random offset is a one line change, but it needs a load test to confirm. Raising the connection pool to sixty is free, but moves the pressure onto the database. Expiring entries sooner only makes the misses more frequent."
    },
    {
      "title": "I recommend staggering the expiry. Go ahead?",
      "visual": { "type": "markdown", "value": "**Recommended:** stagger expiry, load test this week\n\nIf the test fails: raise the pool to **60**" },
      "narration": "I recommend staggering the expiry and re-running the load test this week. If the test still shows the slowdown, the fallback is raising the pool to sixty. Shall I go ahead with the staggered expiry?"
    }
  ]
}
```

### A `results` brief

```json
{
  "title": "Mesh convergence for the foil at four degrees",
  "summary": "Lift settles on the medium mesh; drag has not converged on any mesh.",
  "kind": "results",
  "slides": [
    {
      "title": "The medium mesh is fine enough for lift",
      "visual": { "type": "markdown", "value": "Lift, medium vs fine: **0.5 %**\n\nRun time: **6 h** vs **31 h**\n\nNo decision needed" },
      "narration": "Lift on the medium mesh lands within about half a percent of the fine mesh, at a fifth of the run time. The sweep can use the medium mesh, and nothing here needs a decision from you."
    },
    {
      "title": "Three meshes, each with four times the cells",
      "visual": { "type": "markdown", "value": "- Coarse: **0.8 M** cells\n- Medium: **3.1 M** cells\n- Fine: **12.4 M** cells\n\nSame foil, **4°**, **12 kn**" },
      "narration": "Three meshes ran on the same foil, at four degrees and twelve knots. Each mesh has about four times the cells of the one before."
    },
    {
      "title": "Lift stops changing after the medium mesh",
      "visual": { "type": "svg", "value": "<svg viewBox=\"0 0 600 300\" xmlns=\"http://www.w3.org/2000/svg\" font-family=\"sans-serif\" font-size=\"18\"><g fill=\"#888\"><text x=\"110\" y=\"86\" text-anchor=\"end\">Coarse</text><text x=\"110\" y=\"156\" text-anchor=\"end\">Medium</text><text x=\"110\" y=\"226\" text-anchor=\"end\">Fine</text></g><line x1=\"120\" y1=\"260\" x2=\"560\" y2=\"260\" stroke=\"#888\"/><text x=\"120\" y=\"288\" fill=\"#888\" text-anchor=\"middle\">0.60</text><text x=\"560\" y=\"288\" fill=\"#888\" text-anchor=\"middle\">0.65</text><circle cx=\"226\" cy=\"80\" r=\"9\" fill=\"#888\"/><text x=\"242\" y=\"86\" fill=\"#888\">0.612</text><circle cx=\"481\" cy=\"150\" r=\"9\" fill=\"#d9480f\"/><text x=\"412\" y=\"156\" fill=\"#d9480f\">0.641</text><circle cx=\"507\" cy=\"220\" r=\"9\" fill=\"#888\"/><text x=\"438\" y=\"226\" fill=\"#888\">0.644</text></svg>" },
      "narration": "Lift rises by almost five percent from the coarse mesh to the medium one, then by under half a percent to the fine one. Most of the mesh effect on lift is gone by the medium mesh."
    },
    {
      "title": "Drag is still falling on the fine mesh",
      "visual": { "type": "markdown", "value": "Drag, coarse → medium: **−6 %**\n\nMedium → fine: **−4 %**" },
      "narration": "Drag behaves differently. It still falls by four percent between the medium and fine meshes, so none of these meshes gives a drag number worth quoting."
    },
    {
      "title": "Checked at one speed and one angle only",
      "visual": { "type": "markdown", "value": "✓ **12 kn**, **4°**\n✗ High incidence, cavitation\n\nNext: lift sweep, medium mesh\n\nIf drag matters: refine the wake" },
      "narration": "Only one speed and one angle were run, so convergence at high incidence or near cavitation is unchecked. The lift sweep goes ahead on the medium mesh. If you need drag from it, the next step is refining the mesh in the wake."
    }
  ]
}
```
