"""Turn a request dictionary into a reply dictionary.

AS400 analogy: a data-queue server job. Requests arrive in a fixed format,
the job dispatches on the request type, and always writes a reply in a fixed
format, including when something went wrong. It never just dies.

Requests:
    {"id": 1, "method": "list_tools"}
    {"id": 2, "method": "call_tool",
     "params": {"name": "add", "arguments": {"a": 2, "b": 3}}}

Replies (the "id" is copied from the request):
    success: {"id": 2, "result": 5}
    error:   {"id": 2, "error": {"code": -32602, "message": "..."}}
"""

# Error codes used in this lab (borrowed from JSON-RPC, which MCP builds on).
METHOD_NOT_FOUND = -32601  # unknown method, or unknown tool name
INVALID_PARAMS = -32602  # arguments failed validation
TOOL_ERROR = -32000  # the tool function itself raised an exception


# Read the request, do the work, and return a reply dict.
#   - "list_tools"  -> result is the list from registry.list_tools
#   - "call_tool"   -> look up the tool, validate the arguments, call the
#                      function with the arguments, result is its return value
#   - anything else -> METHOD_NOT_FOUND
# This function must NEVER raise: every problem becomes an error reply.
def handle_request(registry: dict, request: dict) -> dict:
    raise NotImplementedError("TODO: learner implements this")
