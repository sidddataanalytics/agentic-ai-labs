"""Tests for server.py. Fake tools in a hand-built registry, no network."""

from tool_lab.server import handle_request


def fake_add(a, b):
    return a + b


def fake_broken(text):
    raise RuntimeError("fake tool failure")


def make_registry():
    # Built by hand in the shape described in registry.py, so these tests
    # do not depend on register_tool being finished.
    return {
        "add": {
            "name": "add",
            "description": "Add two numbers.",
            "params": {"a": "number", "b": "number"},
            "func": fake_add,
        },
        "broken": {
            "name": "broken",
            "description": "Always fails.",
            "params": {"text": "string"},
            "func": fake_broken,
        },
    }


def call(name, arguments, request_id=7):
    return {"id": request_id, "method": "call_tool", "params": {"name": name, "arguments": arguments}}


# Proves: list_tools replies with the catalogue (sorted, no functions) and echoes the id.
def test_list_tools_request():
    reply = handle_request(make_registry(), {"id": 1, "method": "list_tools"})
    assert reply == {
        "id": 1,
        "result": [
            {"name": "add", "description": "Add two numbers.", "params": {"a": "number", "b": "number"}},
            {"name": "broken", "description": "Always fails.", "params": {"text": "string"}},
        ],
    }


# Proves: a valid call_tool runs the function and returns its value as the result.
def test_call_tool_success():
    assert handle_request(make_registry(), call("add", {"a": 2, "b": 3})) == {"id": 7, "result": 5}


# Proves: an unknown method is an error reply with code -32601, not an exception.
def test_unknown_method():
    reply = handle_request(make_registry(), {"id": 2, "method": "delete_everything"})
    assert reply["id"] == 2
    assert reply["error"]["code"] == -32601
    assert "result" not in reply


# Proves: calling a tool that is not in the catalogue gives code -32601.
def test_unknown_tool():
    reply = handle_request(make_registry(), call("multiply", {"a": 2, "b": 3}))
    assert reply["error"]["code"] == -32601


# Proves: bad arguments give code -32602 and the message explains the problem.
def test_bad_arguments():
    reply = handle_request(make_registry(), call("add", {"a": 2}))
    assert reply["error"]["code"] == -32602
    assert "b" in reply["error"]["message"]


# Proves: a tool that raises becomes an error reply with code -32000; the server survives.
def test_tool_function_raises():
    reply = handle_request(make_registry(), call("broken", {"text": "x"}))
    assert reply["id"] == 7
    assert reply["error"]["code"] == -32000


# Proves: every error reply has both a code and a human-readable message.
def test_error_reply_shape():
    reply = handle_request(make_registry(), {"id": 3, "method": "nope"})
    assert set(reply["error"]) == {"code", "message"}
    assert isinstance(reply["error"]["message"], str)
