"""Aggregator: combine the workers' results into one answer.

AS400 analogy: the final job that waits for the batch jobs and merges
their output files into one report.
Alteryx analogy: the Union / Join tool that brings branches back together.
"""

NO_RESULTS = "no results"


# combine(question, results, llm) -> str
#
# What it must do (checked in tests/test_aggregator.py):
#   - If results is empty, return NO_RESULTS without calling the llm.
#   - Otherwise build a prompt that contains the original question and
#     every result, numbered "1. ...", "2. ...", in the order given.
#   - Call llm(prompt) and return its reply.
def combine(question: str, results: list[str], llm) -> str:
    raise NotImplementedError("TODO: learner implements this")
