"""tool_lab: a tiny, simplified tool server for learning.

Three modules, implemented in this order:
    registry.py  - the tool catalogue (register and list tools)
    validate.py  - check a caller's arguments against a tool's parameters
    server.py    - turn request dictionaries into reply dictionaries

This is a teaching version inspired by MCP (Model Context Protocol).
It is NOT the real protocol. See docs/tool_server.md.
"""
