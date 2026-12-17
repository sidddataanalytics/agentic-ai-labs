"""Worker: answer one sub-task.

AS400 analogy: one submitted batch job doing one unit of work.
Alteryx analogy: one branch of the workflow processing its own stream.
"""


# run_subtask(subtask, llm) -> str
#
# What it must do (checked in tests/test_worker.py):
#   - Build a prompt that contains the sub-task text.
#   - Call llm(prompt) exactly once.
#   - Return the reply with surrounding whitespace removed.
def run_subtask(subtask: str, llm) -> str:
    raise NotImplementedError("TODO: learner implements this")
