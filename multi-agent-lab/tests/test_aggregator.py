from multi_lab.aggregator import NO_RESULTS, combine


# Proves the final answer is the aggregator llm's reply.
def test_returns_llm_reply(scripted_llm):
    llm = scripted_llm(["Paris, about 2.1 million people."])
    answer = combine("Capital and population?", ["Paris", "2.1 million"], llm)
    assert answer == "Paris, about 2.1 million people."


# Proves the prompt contains the original question.
def test_prompt_contains_question(scripted_llm):
    llm = scripted_llm(["ok"])
    combine("Capital and population?", ["Paris"], llm)
    assert "Capital and population?" in llm.prompts[0]


# Proves every result appears in the prompt, numbered in order.
def test_prompt_contains_every_result_numbered(scripted_llm):
    llm = scripted_llm(["ok"])
    combine("Q", ["first result", "second result", "third result"], llm)
    prompt = llm.prompts[0]
    assert "1. first result" in prompt
    assert "2. second result" in prompt
    assert "3. third result" in prompt


# Proves an empty results list returns "no results" and never calls the llm.
def test_empty_results_skip_llm(scripted_llm):
    llm = scripted_llm([])
    assert combine("Q", [], llm) == NO_RESULTS == "no results"
    assert llm.prompts == []
