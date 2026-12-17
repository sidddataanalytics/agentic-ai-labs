"""Tests for validate.py. A fake tool entry built by hand, no network."""

from tool_lab.validate import validate_arguments

# A fake registry entry: only "params" matters for validation.
FAKE_TOOL = {
    "name": "repeat",
    "description": "Repeat a word a number of times.",
    "params": {"word": "string", "times": "number"},
    "func": lambda word, times: word * int(times),
}


# Proves: correct arguments give an empty problem list (empty means valid).
def test_valid_arguments_give_no_problems():
    assert validate_arguments(FAKE_TOOL, {"word": "hi", "times": 3}) == []


# Proves: a float is accepted where a "number" is expected.
def test_float_counts_as_number():
    assert validate_arguments(FAKE_TOOL, {"word": "hi", "times": 2.5}) == []


# Proves: a missing argument is reported and the message names it.
def test_missing_argument_reported():
    problems = validate_arguments(FAKE_TOOL, {"word": "hi"})
    assert len(problems) == 1
    assert "times" in problems[0]


# Proves: an argument the tool does not declare is reported by name.
def test_unknown_argument_reported():
    problems = validate_arguments(FAKE_TOOL, {"word": "hi", "times": 1, "colour": "red"})
    assert len(problems) == 1
    assert "colour" in problems[0]


# Proves: a value of the wrong type is reported by name.
def test_wrong_type_reported():
    problems = validate_arguments(FAKE_TOOL, {"word": 42, "times": 1})
    assert len(problems) == 1
    assert "word" in problems[0]


# Proves: a number sent as text ("3") is not silently accepted as a number.
def test_number_as_text_is_wrong_type():
    problems = validate_arguments(FAKE_TOOL, {"word": "hi", "times": "3"})
    assert len(problems) == 1
    assert "times" in problems[0]


# Proves: all problems are collected in one pass, not just the first one.
def test_several_problems_all_reported():
    problems = validate_arguments(FAKE_TOOL, {"word": 7, "extra": True})
    assert len(problems) == 3
