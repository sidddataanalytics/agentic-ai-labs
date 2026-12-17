"""Planner: split one question into a short list of sub-tasks.

AS400 analogy: the planner is the job that reads a big request and
submits several smaller jobs (SBMJOB) to the job queue.
Alteryx analogy: the tool that splits one stream into several branches.
"""

MAX_SUBTASKS = 5


# plan(question, llm) -> list[str]
#
# What it must do (the tests in tests/test_planner.py check each point):
#   - An empty or whitespace-only question raises ValueError
#     (and the llm is not called).
#   - Build a prompt that contains the question and asks the llm for a
#     numbered list of sub-tasks; call llm(prompt) to get text back.
#   - Keep only numbered lines such as "1. Find the population".
#     The sub-task is the text after the number and dot, stripped.
#   - Return at most MAX_SUBTASKS sub-tasks, in the order given.
#   - If the reply has no numbered lines at all, return [question],
#     so the rest of the pipeline still has one task to work on.
def plan(question: str, llm) -> list[str]:
    raise NotImplementedError("TODO: learner implements this")
