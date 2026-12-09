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

## Worked example

```json
{
  "title": "Checkout latency regression after the cache change",
  "summary": "Checkout got twice as slow after the cache change. Three options, recommendation inside.",
  "kind": "decision",
  "slides": [
    {
      "title": "Checkout is twice as slow since the cache change",
      "visual": { "type": "markdown", "value": "**400 → 838 ms**, slowest 1 %\n\nSince the **14:20** deploy\n\nNeeded: **pick a fix to test**" },
      "narration": "Here is the bottom line. Since the cache change went out at twenty past two, the slowest one percent of checkout requests take about twice as long. I am fairly sure why, and I need you to pick which fix to test."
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
