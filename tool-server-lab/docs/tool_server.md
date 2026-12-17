# How an AI application discovers and calls tools

> **Simplified teaching version.** This lab is *inspired by* MCP (Model
> Context Protocol) but it is **not** the real protocol. Real MCP runs over
> JSON-RPC 2.0 with a transport (standard input/output or HTTP), an
> initialisation handshake, capability negotiation, JSON Schema for
> parameters, and more methods (resources, prompts). Here there is no SDK,
> no network and no JSON text: just Python dictionaries passed to a
> function. The method names (`list_tools`, `call_tool`) and the parameter
> format are our own simplifications.

## 1. The problem tools solve

A language model can only produce text. To *do* something (look up a
price, add numbers exactly, query a database) the application around the
model offers it **tools**: ordinary functions the application runs on the
model's behalf. The model writes "please call `add` with a=2, b=3"; the
application runs the function and gives the answer back.

For that to work across many applications and many tool providers, both
sides agree a **standard message format**. That agreement is what MCP
standardises, and what this lab imitates in miniature.

## 2. Step one: discover the tools

The client first asks "what can you do?" (`list_tools`). The server replies
with a catalogue: for each tool its name, a description in plain words, and
its parameters with their types.

- **AS400 analogy:** before you `CALL PGM(ADDNUM)` you need to know the
  program exists and what its parameter list (`*ENTRY PLIST`) is. The
  catalogue is that documentation, delivered on request.
- **Alteryx analogy:** the Tool Palette. You can see every tool, what it is
  for, and which inputs it needs, before you drop it on the canvas.

The description matters more than it looks: the model reads it to decide
*which* tool fits the user's question. The Python function itself is never
sent; only the description of how to call it.

## 3. Step two: call a tool with checked arguments

The client then sends `call_tool` with a tool name and arguments. The
server checks the arguments **before** running anything:

- missing argument (the tool needs `b`, the caller did not send it)
- unknown argument (the caller sent `colour`, the tool has no such input)
- wrong type (`"3"` the text, where the number `3` was expected)

Models sometimes produce slightly wrong arguments. Checking first means a
clear message instead of a crash deep inside the tool. On AS400, passing
the wrong parameters to a program could give you a decimal data error at
run time; here we catch it at the door.

## 4. Why errors come back as data

Every request gets a reply, and every reply has the same shape:

```python
{"id": 1, "result": ...}                                  # it worked
{"id": 1, "error": {"code": -32602, "message": "..."}}    # it did not
```

The server **never raises an exception** to its caller. Reasons:

1. **The caller is a program, often far away.** An exception inside the
   server cannot travel back across a pipe or network; a reply can.
2. **The model can recover.** An error message such as "missing argument:
   b" can be shown to the model, which can then try again correctly.
3. **One bad tool must not stop the service.** Like a well-written batch
   job that writes a failure record and carries on with the next request.

The `id` is copied from request to reply so the caller can match answers
to questions, like a correlation key on a data queue. The numeric codes are
borrowed from JSON-RPC:

| Code   | Meaning in this lab                        |
|--------|--------------------------------------------|
| -32601 | unknown method, or unknown tool name       |
| -32602 | arguments failed validation                |
| -32000 | the tool function raised an exception      |

## 5. Suggested order to implement

Work one module at a time. After each step run its test file and watch the
failures turn into passes.

1. `registry.py` - `register_tool`, then `list_tools`.
   Run `pytest tests/test_registry.py`.
2. `validate.py` - `validate_arguments`: missing, then unknown, then wrong
   type. Run `pytest tests/test_validate.py`.
3. `server.py` - `handle_request`: `list_tools` first, then a successful
   `call_tool`, then each error code in the table above.
   Run `pytest tests/test_server.py`.
4. Run all tests: `pytest`.

Questions to think about as you go (no answers here on purpose):

- Where should the "what type is a number?" rule live, and why there?
- In `handle_request`, which problems can you detect *before* calling the
  tool, and which only *after*?
- What should happen if the request has no `id` at all?
