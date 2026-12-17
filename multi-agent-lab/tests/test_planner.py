import pytest

from multi_lab.planner import MAX_SUBTASKS, plan


# Proves numbered lines become sub-tasks, without the "1. " prefix, in order.
def test_numbered_lines_become_subtasks(scripted_llm):
    llm = scripted_llm(["1. Find the capital of France\n2. Find its population"])
    assert plan("Tell me about France's capital", llm) == [
        "Find the capital of France",
        "Find its population",
    ]


# Proves the prompt sent to the llm contains the user's question.
def test_prompt_contains_question(scripted_llm):
    llm = scripted_llm(["1. Step one"])
    plan("How do tides work?", llm)
    assert "How do tides work?" in llm.prompts[0]


# Proves chatty lines without a number are ignored.
def test_non_numbered_lines_are_ignored(scripted_llm):
    llm = scripted_llm(["Here is my plan:\n1. Alpha\nsome note\n2. Beta\nDone."])
    assert plan("Q", llm) == ["Alpha", "Beta"]


# Proves the plan is capped at MAX_SUBTASKS (5) sub-tasks.
def test_at_most_five_subtasks(scripted_llm):
    reply = "\n".join(f"{i}. Task {i}" for i in range(1, 9))
    llm = scripted_llm([reply])
    result = plan("Big question", llm)
    assert MAX_SUBTASKS == 5
    assert result == ["Task 1", "Task 2", "Task 3", "Task 4", "Task 5"]


# Proves a reply with no numbered lines falls back to the question itself.
def test_no_numbered_lines_returns_question(scripted_llm):
    llm = scripted_llm(["I think this is simple enough to answer directly."])
    assert plan("What is 2 + 2?", llm) == ["What is 2 + 2?"]


# Proves an empty or blank question is rejected before any llm call.
@pytest.mark.parametrize("question", ["", "   "])
def test_empty_question_raises_value_error(scripted_llm, question):
    llm = scripted_llm([])
    with pytest.raises(ValueError):
        plan(question, llm)
    assert llm.prompts == []
