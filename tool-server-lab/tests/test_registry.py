"""Tests for registry.py. Fake tools only, no network."""

import pytest

from tool_lab.registry import list_tools, register_tool


def fake_add(a, b):
    return a + b


def fake_greet(name):
    return f"Hello, {name}"


# Proves: registering a tool stores it in the registry under its name.
def test_register_tool_adds_entry():
    registry = {}
    register_tool(registry, "add", "Add two numbers.", {"a": "number", "b": "number"}, fake_add)
    assert "add" in registry


# Proves: the same name cannot be registered twice (catalogue names are unique).
def test_register_duplicate_name_raises():
    registry = {}
    register_tool(registry, "add", "Add two numbers.", {"a": "number", "b": "number"}, fake_add)
    with pytest.raises(ValueError):
        register_tool(registry, "add", "Again.", {"a": "number"}, fake_add)


# Proves: a tool must have a real name; empty or blank names are refused.
@pytest.mark.parametrize("bad_name", ["", "   "])
def test_register_empty_name_raises(bad_name):
    with pytest.raises(ValueError):
        register_tool({}, bad_name, "No name.", {}, fake_add)


# Proves: list_tools returns name, description and params, sorted by name.
def test_list_tools_sorted_with_public_fields():
    registry = {}
    register_tool(registry, "greet", "Say hello.", {"name": "string"}, fake_greet)
    register_tool(registry, "add", "Add two numbers.", {"a": "number", "b": "number"}, fake_add)
    assert list_tools(registry) == [
        {"name": "add", "description": "Add two numbers.", "params": {"a": "number", "b": "number"}},
        {"name": "greet", "description": "Say hello.", "params": {"name": "string"}},
    ]


# Proves: the Python function is never exposed to callers in the listing.
def test_list_tools_hides_function():
    registry = {}
    register_tool(registry, "greet", "Say hello.", {"name": "string"}, fake_greet)
    assert "func" not in list_tools(registry)[0]


# Proves: an empty catalogue lists as an empty list, not an error.
def test_list_tools_empty_registry():
    assert list_tools({}) == []
