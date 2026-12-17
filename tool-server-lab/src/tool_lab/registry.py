"""The tool catalogue.

AS400 analogy: think of a list of callable programs, each with a documented
parameter list (like the *ENTRY PLIST of an RPG program). Before you CALL a
program you need to know it exists and what parameters it takes.

Alteryx analogy: the Tool Palette. Each tool has a name, a short description
and a set of inputs it expects.

The registry is a plain dict. Suggested shape of one entry (key = tool name):

    registry["add"] = {
        "name": "add",
        "description": "Add two numbers.",
        "params": {"a": "number", "b": "number"},
        "func": <the Python function that does the work>,
    }

params maps each argument name to a type word: "string" or "number".
"""


# Add one tool to the registry dict (change the dict in place, return None).
# Rules:
#   - an empty name ("" or only spaces) raises ValueError
#   - a name already in the registry raises ValueError
def register_tool(
    registry: dict,
    name: str,
    description: str,
    params: dict[str, str],
    func,
) -> None:
    raise NotImplementedError("TODO: learner implements this")


# Return what a caller is allowed to see about each tool: a list of dicts
# with only "name", "description" and "params" (never "func"), sorted by name.
# An empty registry gives an empty list.
def list_tools(registry: dict) -> list[dict]:
    raise NotImplementedError("TODO: learner implements this")
