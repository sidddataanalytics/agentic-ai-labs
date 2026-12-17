"""Check a caller's arguments before the tool runs.

AS400 analogy: a CALL with the wrong number or type of parameters is a
classic way to crash a program (think "decimal data error"). Here we check
the parameter list first, and report problems instead of crashing.

Alteryx analogy: the red warning on a tool whose required input is not
connected, shown before the workflow runs.
"""


# tool is one registry entry (it has a "params" dict, for example
# {"a": "number", "b": "number"}). arguments is what the caller sent,
# for example {"a": 2, "b": 3}.
#
# Return a list of problem messages (strings). An empty list means valid.
# Report each of these:
#   - missing argument: a name in params that is not in arguments
#   - unknown argument: a name in arguments that is not in params
#   - wrong type: "string" needs a str; "number" needs an int or float
#     (hint: in Python, True and False count as int - should they pass?)
# Each message should mention the argument's name.
def validate_arguments(tool: dict, arguments: dict) -> list[str]:
    raise NotImplementedError("TODO: learner implements this")
