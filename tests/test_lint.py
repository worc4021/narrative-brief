import pytest

from tools.deck import DeckError, load_deck
from tools.lint import lint_deck
from tools.render_brief import build


def deck(*slides, kind="results", vocabulary=None):
    data = {"title": "T", "summary": "S", "kind": kind, "slides": list(slides)}
    if vocabulary is not None:
        data["vocabulary"] = vocabulary
    return load_deck(data)


def slide(narration="The solver converged.", title="The solver converged", visual=None):
    s = {"title": title, "narration": narration}
    if visual is not None:
        s["visual"] = visual
    return s


def words(n):
    return " ".join(["word"] * n)


# --- session labels --------------------------------------------------------

@pytest.mark.parametrize("label", ["P1", "E3", "D5", "L10", "G4"])
def test_plan_item_ids_in_narration_are_flagged(label):
    out = lint_deck(deck(slide(f"Next comes {label}, which unblocks the rest.")))
    assert any(label in w and "slide 1" in w for w in out)


@pytest.mark.parametrize("token", ["ll_emit", "ll::fsi", "StepPP", "CppAD"])
def test_code_identifiers_in_narration_are_flagged(token):
    out = lint_deck(deck(slide(f"The change is in {token} now.")))
    assert any(token in w for w in out)


def test_acronyms_are_flagged_until_declared():
    narr = "The FSI module now builds in CI."
    flagged = lint_deck(deck(slide(narr)))
    assert any("FSI" in w for w in flagged) and any("CI" in w for w in flagged)
    clean = lint_deck(deck(slide(narr), vocabulary=["FSI", "CI"]))
    assert not any("FSI" in w or " CI" in w for w in clean)


def test_labels_in_titles_are_flagged_too():
    out = lint_deck(deck(slide(title="D5 is what T1 answers")))
    assert any("D5" in w for w in out) and any("T1" in w for w in out)


def test_each_label_is_reported_once_with_count_and_first_slide():
    out = lint_deck(deck(slide("P1 first."), slide("Then P1 again, and P1.")))
    p1 = [w for w in out if "P1" in w]
    assert len(p1) == 1
    assert "slide 1" in p1[0] and "3" in p1[0]


def test_plain_english_and_numbers_are_not_flagged():
    out = lint_deck(deck(slide(
        "Forty of the 42 checks passed, and the Newton solver took 3 steps in March."
    )))
    assert out == ()


def test_sentence_initial_capitals_and_I_are_not_acronyms():
    out = lint_deck(deck(slide("I moved it. A second run agreed.")))
    assert out == ()


# --- length ------------------------------------------------------------------

def test_long_slide_narration_warns_with_seconds():
    out = lint_deck(deck(slide(words(150))))  # 60 s at 150 wpm
    assert any("slide 1" in w and "60 s" in w for w in out)


def test_slide_within_budget_is_silent():
    assert lint_deck(deck(slide(words(100)))) == ()  # 40 s


def test_long_deck_warns_with_total():
    out = lint_deck(deck(*[slide(words(100)) for _ in range(7)]))  # 280 s
    assert any("4 min 40 s" in w for w in out)


def test_concept_briefs_get_a_longer_budget():
    out = lint_deck(deck(*[slide(words(100)) for _ in range(7)], kind="concept"))
    assert not any("total" in w for w in out)


# --- glance-away and screen -----------------------------------------------

@pytest.mark.parametrize("opener", ["It", "This", "That", "They", "These"])
def test_later_slide_opening_on_a_back_reference_warns(opener):
    out = lint_deck(deck(slide(), slide(f"{opener} means the cache is cold.")))
    assert any("slide 2" in w and opener in w for w in out)


def test_first_slide_back_reference_is_not_flagged():
    assert lint_deck(deck(slide("This brief covers the solver."))) == ()


def test_long_title_warns():
    out = lint_deck(deck(slide(title=words(14))))
    assert any("title" in w and "14 words" in w for w in out)


def test_wordy_markdown_visual_warns_below_the_general_cap():
    out = lint_deck(deck(slide(visual={"type": "markdown", "value": words(26)})))
    assert any("26 words" in w for w in out)


# --- hollow phrasing -------------------------------------------------------

@pytest.mark.parametrize("narration", [
    "Here is the bottom line. The solver converged.",
    "Here's what the branch adds to CI time.",
    "To sum up: the solver converged.",
    "To hand over. The solver converged.",
    "In summary, the solver converged.",
])
def test_announcer_openers_are_flagged_on_any_slide(narration):
    out = lint_deck(deck(slide(narration)))
    assert any("slide 1" in w and "announces" in w for w in out)


def test_bottom_line_is_flagged_mid_narration():
    out = lint_deck(deck(slide("The solver converged, and that is the bottom line.")))
    assert any("bottom line" in w for w in out)


def test_announcer_mid_sentence_is_not_flagged():
    out = lint_deck(deck(slide("The fix is here: the expiry setting.")))
    assert out == ()


def test_repeated_three_word_opener_names_the_slides():
    out = lint_deck(deck(
        slide("The solver converged on the coarse mesh."),
        slide("The mesh was refined twice."),
        slide("The solver converged on the fine mesh too."),
    ))
    repeated = [w for w in out if "opens the same way" in w]
    assert len(repeated) == 1 and "slides 1, 3" in repeated[0]


def test_distinct_openers_are_silent():
    out = lint_deck(deck(
        slide("Lift settles on the medium mesh."),
        slide("Drag is still falling."),
    ))
    assert out == ()


@pytest.mark.parametrize("hedge", ["fairly sure", "pretty confident", "probably", "I think"])
def test_confidence_adverbs_are_flagged(hedge):
    out = lint_deck(deck(slide(f"The cause is {hedge} the cache expiry.")))
    assert any("confidence" in w and hedge.lower() in w for w in out)


def test_worked_examples_in_the_schema_reference_are_lint_clean():
    import json
    import pathlib
    import re

    text = (pathlib.Path(__file__).parents[1] / "skills/brief/references/deck-schema.md").read_text(encoding="utf-8")
    examples = re.findall(r"```json\n(.*?)\n```", text, re.S)
    assert len(examples) >= 2
    for example in examples:
        assert lint_deck(load_deck(json.loads(example))) == ()


# --- schema and wiring ----------------------------------------------------

def test_vocabulary_must_be_a_list_of_strings():
    with pytest.raises(DeckError, match="vocabulary"):
        deck(slide(), vocabulary="FSI")


def test_build_surfaces_lint_warnings():
    out = build(deck(slide("P1 is done.")), synth=None)
    assert any("P1" in w for w in out.warnings)
