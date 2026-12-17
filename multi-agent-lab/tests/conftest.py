"""Shared test helpers.

ScriptedLLM is a fake language model: a plain callable that hands back
pre-written replies, one per call, and remembers every prompt it was
given. Think of it as a test stub program on the AS400 that returns
canned data so you can test the calling program on its own.

This file is test support code, so it is fully working (not a stub).
"""

import pytest


class ScriptedLLM:
    def __init__(self, replies):
        # Replies are used in order. An Exception in the list is raised
        # instead of returned, to simulate a failed model call.
        self.replies = list(replies)
        self.prompts = []

    def __call__(self, prompt: str) -> str:
        self.prompts.append(prompt)
        if not self.replies:
            raise AssertionError("ScriptedLLM was called more times than scripted")
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return reply


@pytest.fixture
def scripted_llm():
    # Usage in a test:  llm = scripted_llm(["reply 1", "reply 2"])
    return ScriptedLLM
