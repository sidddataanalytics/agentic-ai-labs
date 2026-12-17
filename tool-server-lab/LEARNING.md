# Learning notes: tool-server-lab

Concepts first, then where each one shows up in the code.

## 1. What is a "tool" to an AI application?

A tool is an ordinary function the application is willing to run when the
model asks. The model never runs code itself; it only writes a request
("call `add` with a=2, b=3"). The application runs the function and passes
the answer back.

- **AS400:** like a service program or a callable `*PGM` that other jobs
  are allowed to `CALL`, with a fixed parameter list.
- **Alteryx:** like a tool on the canvas: it does one job, and has defined
  inputs and outputs.

## 2. The catalogue (`registry.py`)

Before calling anything, the client asks for a list of tools: name,
description, parameter names and types. Our registry is a Python `dict`
(a set of key/value pairs, like a keyed physical file where the key is the
tool name).

- Names must be unique and not empty, just as two programs in one library
  cannot share a name.
- The listing shows *how to call* a tool, never the function itself.

## 3. Checking arguments (`validate.py`)

Arguments arrive as a `dict` such as `{"a": 2, "b": 3}`. We compare it with
the tool's declared parameters and collect a list of problems: missing,
unknown, wrong type. An empty list means "valid".

- **AS400:** a parameter mismatch on `CALL` can give a decimal data error.
  We want to catch it before the program runs.
- **Alteryx:** the configuration warning on a tool before you press Run.

Python point to watch: `isinstance(x, int)` is the usual type check, and in
Python `True` and `False` are a kind of `int`.

## 4. The request/reply format (`server.py`)

One function, `handle_request`, takes a request dictionary and returns a
reply dictionary. It reads `method`, does the work, and builds either a
`result` or an `error` reply. The `id` is copied across so the caller can
match the reply to its request.

- **AS400:** a server job reading a data queue: read entry, dispatch on the
  request type, write a reply entry with the same correlation key.

## 5. Errors as data, not crashes

The server never raises an exception to its caller; every problem becomes
an `error` reply with a numeric `code` and a `message`. Why this matters
for AI: the error message can be shown to the model, which can correct its
arguments and try again. In Python you will use `try` / `except` for the
case where the tool function itself fails (similar to a `MONITOR` /
`ON-ERROR` group in free-format RPG).

## 6. What this lab leaves out (real MCP has these)

JSON text over a transport (stdio or HTTP), an initialise handshake,
capability negotiation, JSON Schema for parameters, resources and prompts,
notifications. Our version keeps only the core idea.

## Learning log

Write a line or two after each session: what you implemented, what
surprised you, what you would ask your tutor.

| Date | What I did | What I learned / questions |
|------|------------|----------------------------|
|      |            |                            |
