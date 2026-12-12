"""Listener-load checks on a validated deck, run before any speech synthesis.

Each check enforces a rule from docs/research/briefing-evidence.md that an agent
cannot be trusted to apply by judgement alone. After a long session the agent's own
vocabulary feels shared (the curse of knowledge), and telling an expert to "consider
the audience" does not fix that (Hinds 1999). So these checks are mechanical.

They only warn. Every warning names the slide and the measured value, so the agent
can fix the deck or knowingly leave it.
"""

from __future__ import annotations

import re
from collections import Counter

from tools.deck import Deck

WORDS_PER_MINUTE = 150  # conservative for neural TTS on dense content
MAX_SLIDE_SECONDS = 45
MAX_DECK_SECONDS = {"concept": 360}  # every other kind: DEFAULT_DECK_SECONDS
DEFAULT_DECK_SECONDS = 240
MAX_TITLE_WORDS = 12
MAX_MARKDOWN_WORDS = 20

# Tokens a listener has to look up rather than hear. Order matters: the longer,
# more specific shapes come first so `ll::fsi` is not also reported as `ll`.
_LABEL = re.compile(
    r"\b\w+(?:::\w+)+"            # C++ scope: ll::fsi
    r"|\b\w+_\w+\b"               # snake_case: ll_emit, a26_004
    r"|\b[A-Z]{1,2}\d{1,3}[a-z]?\b"  # plan / item IDs: P1, L10, D5, SR1
    r"|\b[A-Za-z]*[a-z][A-Z]\w*\b"   # mixed case: CppAD, StepPP
    r"|\b[A-Z]{2,}s?\b"           # acronyms: FSI, CI, FMUs
)
_BACK_REFERENCE = re.compile(r"^(It|This|That|They|These|Those)\b")
_LIST_MARKER = re.compile(r"^\s*(?:[-*]|\d+\.)\s+", re.M)

# A sentence that announces what the slide is instead of saying it. Position and the
# claim title already mark the main point, so the announcement adds only seconds
# (evidence review, section 5). Every shape here was found in real briefs.
_ANNOUNCER = re.compile(
    r"^(here is|here's|to sum up|to hand over|in summary|in short)\b",
    re.I,
)
_BOTTOM_LINE = re.compile(r"\bbottom line\b", re.I)

# Confidence as an adverb rather than as what was checked (evidence review, 3.8, 5.2).
_HEDGE = re.compile(
    r"\b(?:(?:fairly|pretty|quite|reasonably|very) (?:sure|confident|certain)"
    r"|probably|should be fine|I think|I believe)\b",
    re.I,
)
_OPENER_WORDS = 3


def _opener(text: str) -> str:
    return " ".join(re.sub(r"[^\w\s']", " ", text).lower().split()[:_OPENER_WORDS])


def _repeated_openers(deck: Deck) -> list[str]:
    slides_by_opener: dict[str, list[int]] = {}
    for i, slide in enumerate(deck.slides, start=1):
        slides_by_opener.setdefault(_opener(slide.narration), []).append(i)
    return [
        f"slides {', '.join(map(str, numbers))}: narration opens the same way "
        f"('{opener}…'); a repeated opener reads as a template, so start each "
        f"slide with its own content"
        for opener, numbers in slides_by_opener.items()
        if len(numbers) > 1
    ]


def _seconds(text: str) -> int:
    return round(len(text.split()) / WORDS_PER_MINUTE * 60)


def _clock(seconds: int) -> str:
    minutes, rest = divmod(seconds, 60)
    return f"{minutes} min {rest} s" if minutes else f"{rest} s"


def _declared(token: str, vocabulary: frozenset[str]) -> bool:
    return token in vocabulary or (token.endswith("s") and token[:-1] in vocabulary)


def _session_labels(deck: Deck) -> list[str]:
    vocabulary = frozenset(deck.vocabulary)
    counts: Counter[str] = Counter()
    first: dict[str, int] = {}
    for i, slide in enumerate(deck.slides, start=1):
        for token in _LABEL.findall(f"{slide.title}\n{slide.narration}"):
            if _declared(token, vocabulary):
                continue
            counts[token] += 1
            first.setdefault(token, i)
    return [
        f"slide {first[token]}: '{token}' is heard {n} time{'s' if n > 1 else ''} "
        f"(narration or title). If it is a label from this session, say what the "
        f"thing is instead; if the listener uses it daily, add it to `vocabulary`"
        for token, n in sorted(counts.items(), key=lambda kv: first[kv[0]])
    ]


def lint_deck(deck: Deck) -> tuple[str, ...]:
    """Return warnings about load the deck puts on a listener."""
    warnings = _session_labels(deck)

    for i, slide in enumerate(deck.slides, start=1):
        seconds = _seconds(slide.narration)
        if seconds > MAX_SLIDE_SECONDS:
            warnings.append(
                f"slide {i}: narration runs about {seconds} s (over "
                f"{MAX_SLIDE_SECONDS} s); split it into slides of one idea each"
            )

        opener = _BACK_REFERENCE.match(slide.narration)
        if i > 1 and opener:
            warnings.append(
                f"slide {i}: narration opens with '{opener.group(1)}', which points "
                f"back to the previous slide; name the subject so the slide "
                f"survives a glance away"
            )

        announcer = _ANNOUNCER.match(slide.narration)
        if announcer:
            warnings.append(
                f"slide {i}: narration opens with '{announcer.group(1)}', which "
                f"announces the slide instead of saying its point; start with the "
                f"content itself"
            )
        elif _BOTTOM_LINE.search(slide.narration):
            warnings.append(
                f"slide {i}: narration says 'bottom line'; put the point first "
                f"rather than naming it"
            )

        hedges = sorted({m.group(0).lower() for m in _HEDGE.finditer(slide.narration)})
        if hedges:
            warnings.append(
                f"slide {i}: confidence given as {', '.join(repr(h) for h in hedges)}; "
                f"say what was checked and what was not instead"
            )

        title_words = len(slide.title.split())
        if title_words > MAX_TITLE_WORDS:
            warnings.append(
                f"slide {i}: title is {title_words} words (over {MAX_TITLE_WORDS}); "
                f"keep it a short claim the listener can take in at a glance"
            )

        if slide.visual.type == "markdown":
            shown = len(_LIST_MARKER.sub("", slide.visual.value).split())
            if shown > MAX_MARKDOWN_WORDS:
                warnings.append(
                    f"slide {i}: {shown} words of text on screen (over "
                    f"{MAX_MARKDOWN_WORDS}); show labels and exact numbers, and "
                    f"leave the sentences to the voice"
                )

    warnings.extend(_repeated_openers(deck))

    total = sum(_seconds(s.narration) for s in deck.slides)
    budget = MAX_DECK_SECONDS.get(deck.kind, DEFAULT_DECK_SECONDS)
    if total > budget:
        warnings.append(
            f"narration totals about {_clock(total)} (over {_clock(budget)} for a "
            f"{deck.kind} brief); cut what does not change the conclusion, or split "
            f"the brief"
        )

    return tuple(warnings)
