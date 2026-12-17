"""Orchestrator: run planner -> workers -> aggregator end to end.

AS400 analogy: the CL program that calls each step in order and keeps
going when one batch job ends abnormally, noting it in the job log.
Alteryx analogy: the whole workflow canvas, from input to output tool.
"""

FAILED_PREFIX = "FAILED: "


# run(question, planner_llm, worker_llm, aggregator_llm) -> dict
#
# What it must do (checked in tests/test_orchestrator.py):
#   - Use planner.plan with planner_llm to get the sub-tasks.
#   - Use worker.run_subtask with worker_llm on each sub-task, in order.
#   - If one worker call raises an exception, record
#     FAILED_PREFIX + the exception's message as that result and carry on
#     with the next sub-task.
#   - Use aggregator.combine with aggregator_llm on all the results
#     (failed ones included) to produce the answer.
#   - Return {"subtasks": [...], "results": [...], "answer": "..."}.
def run(question: str, planner_llm, worker_llm, aggregator_llm) -> dict:
    raise NotImplementedError("TODO: learner implements this")
