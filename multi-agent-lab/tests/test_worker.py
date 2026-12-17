from multi_lab.worker import run_subtask


# Proves the worker returns the llm reply with surrounding whitespace removed.
def test_reply_is_stripped(scripted_llm):
    llm = scripted_llm(["  \n Paris is the capital.\n\n "])
    assert run_subtask("Find the capital of France", llm) == "Paris is the capital."


# Proves the worker calls the llm exactly once.
def test_llm_called_exactly_once(scripted_llm):
    llm = scripted_llm(["answer", "should never be used"])
    run_subtask("Any sub-task", llm)
    assert len(llm.prompts) == 1


# Proves the prompt sent to the llm contains the sub-task text.
def test_prompt_contains_subtask(scripted_llm):
    llm = scripted_llm(["answer"])
    run_subtask("Count the moons of Mars", llm)
    assert "Count the moons of Mars" in llm.prompts[0]
