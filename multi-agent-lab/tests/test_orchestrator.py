from multi_lab.orchestrator import run


# Proves the result dict has exactly the keys "subtasks", "results", "answer".
def test_returns_expected_keys(scripted_llm):
    out = run(
        "Q",
        scripted_llm(["1. A"]),
        scripted_llm(["result A"]),
        scripted_llm(["final"]),
    )
    assert set(out) == {"subtasks", "results", "answer"}


# Proves the three stages are wired together: plan -> each worker -> combine.
def test_happy_path_end_to_end(scripted_llm):
    planner_llm = scripted_llm(["1. Capital of France\n2. Population of Paris"])
    worker_llm = scripted_llm(["Paris", " 2.1 million "])
    aggregator_llm = scripted_llm(["Paris has about 2.1 million people."])

    out = run("Tell me about France's capital", planner_llm, worker_llm, aggregator_llm)

    assert out["subtasks"] == ["Capital of France", "Population of Paris"]
    assert out["results"] == ["Paris", "2.1 million"]
    assert out["answer"] == "Paris has about 2.1 million people."
    assert len(planner_llm.prompts) == 1
    assert len(worker_llm.prompts) == 2
    assert len(aggregator_llm.prompts) == 1


# Proves a failing worker is recorded as "FAILED: <message>" and the run carries on.
def test_failed_worker_is_recorded_and_run_continues(scripted_llm):
    planner_llm = scripted_llm(["1. A\n2. B\n3. C"])
    worker_llm = scripted_llm(["result A", RuntimeError("timeout"), "result C"])
    aggregator_llm = scripted_llm(["combined answer"])

    out = run("Q", planner_llm, worker_llm, aggregator_llm)

    assert out["results"] == ["result A", "FAILED: timeout", "result C"]
    assert out["answer"] == "combined answer"


# Proves the aggregator still sees the failed result, so the answer can mention the gap.
def test_aggregator_sees_failed_result(scripted_llm):
    planner_llm = scripted_llm(["1. A\n2. B"])
    worker_llm = scripted_llm([ValueError("bad input"), "result B"])
    aggregator_llm = scripted_llm(["partial answer"])

    run("Q", planner_llm, worker_llm, aggregator_llm)

    assert "FAILED: bad input" in aggregator_llm.prompts[0]
    assert "result B" in aggregator_llm.prompts[0]
