# tool-server-lab

A learning project: how an AI application **discovers** tools and **calls**
them through a standard message format. It is similar in spirit to MCP
(Model Context Protocol) but uses no SDK and no network: just Python
dictionaries. This is a simplified teaching version, not the real protocol.

The code is a skeleton. Every function raises
`NotImplementedError("TODO: learner implements this")` until you write it.

Start by reading [`docs/tool_server.md`](docs/tool_server.md), then
[`LEARNING.md`](LEARNING.md).

## Project layout

```
tool-server-lab/
├── src/tool_lab/
│   ├── registry.py   # the tool catalogue: register_tool, list_tools
│   ├── validate.py   # validate_arguments: check a caller's arguments
│   └── server.py     # handle_request: request dict in, reply dict out
├── tests/            # one test file per module, plus test_docs.py
├── docs/tool_server.md
├── pyproject.toml    # project settings (src layout, pytest config)
├── requirements.txt  # only pytest
└── LEARNING.md       # concepts and your learning log
```

## Setup on WSL 2 Ubuntu

Run these in the Ubuntu terminal (or the VS Code terminal connected to WSL).

1. Install Python's virtual-environment and package tools, and git:

   ```bash
   sudo apt update
   ```

   ```bash
   sudo apt install python3-venv python3-pip git
   ```

2. Get the code and go into this project's folder:

   ```bash
   git clone https://github.com/sidddataanalytics/agentic-ai-labs.git
   ```

   ```bash
   cd agentic-ai-labs/tool-server-lab
   ```

3. Create a virtual environment (a private set of Python packages for this
   project only, like a separate library list on AS400) and switch it on:

   ```bash
   python3 -m venv .venv
   ```

   ```bash
   source .venv/bin/activate
   ```

   Your prompt now starts with `(.venv)`. Run the `source` line again each
   time you open a new terminal.

4. Install pytest:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the tests:

   ```bash
   pytest
   ```

   At the start, the two tests in `tests/test_docs.py` pass and every other
   test fails with `NotImplementedError`. That is expected: each failure is
   a piece of work waiting for you.

To run one file only, for example `pytest tests/test_registry.py`; add `-v`
to see each test's name.

## Status

| Module        | Function             | Tests                    | Status          |
|---------------|----------------------|--------------------------|-----------------|
| `registry.py` | `register_tool`      | `tests/test_registry.py` | Not started     |
| `registry.py` | `list_tools`         | `tests/test_registry.py` | Not started     |
| `validate.py` | `validate_arguments` | `tests/test_validate.py` | Not started     |
| `server.py`   | `handle_request`     | `tests/test_server.py`   | Not started     |
| docs          | README, LEARNING     | `tests/test_docs.py`     | Done (passing)  |

## Continuous integration

`.github/workflows/tool-server-lab.yml` (at the repository root) runs when
files in this folder change. The **working code** job runs
`tests/test_docs.py` and must pass. The **learner progress** job runs all
tests and is allowed to fail while you are still implementing.

## Data and safety

Only synthetic examples (adding numbers, greeting a name). No API keys, no
API calls, no network access, no personal or employer data.
