# agentic-ai-labs

Small learning projects on GenAI and agentic AI patterns, each in its own
folder. Each project is built **stubs and tests first**: the skeleton,
documents and tests come first, every function starts out raising
`NotImplementedError`, and the learner writes the code until the tests
pass. The projects are built with AI assistance. They use public or
synthetic data only, with no API keys and no network calls.

## Projects

| Folder | Purpose | Status | README |
|--------|---------|--------|--------|
| `tool-server-lab/` | How an AI application discovers tools and calls them through a standard message format (similar in spirit to MCP; plain Python dictionaries, no SDK) | All functions not started; docs tests passing | [tool-server-lab/README.md](tool-server-lab/README.md) |
| `multi-agent-lab/` | A minimal planner → workers → aggregator pattern, with fake language models passed in as functions | All functions to do; docs tests passing | [multi-agent-lab/README.md](multi-agent-lab/README.md) |

Each project's README has the full status table, and its `LEARNING.md`
explains the ideas before the code.

## Run one project

The steps are the same for each project (shown here for
`tool-server-lab`). Each project's README has the WSL 2 Ubuntu setup in
full, including the one-off `sudo apt install python3-venv python3-pip git`.

```bash
cd tool-server-lab
```

```bash
python3 -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

```bash
pytest
```

Until the stubs are implemented, the tests in `tests/test_docs.py` pass
and the other tests fail with `NotImplementedError`. That is expected.

## Continuous integration

Each project has its own workflow in `.github/workflows/`
(`tool-server-lab.yml`, `multi-agent-lab.yml`), and it runs only when
files in that project's folder change. Each workflow has two jobs:
**working code** runs `tests/test_docs.py` and must pass, and **learner
progress** runs all tests and is allowed to fail while the stubs are
still empty.

## Add a new project

Create a new folder at the root with the same shape as the existing
projects: `src/<package>/`, `tests/`, `docs/`, `pyproject.toml` (src
layout, pytest `pythonpath = ["src"]`), `requirements.txt`, `README.md`
with a status table, and `LEARNING.md`. Add a workflow
`.github/workflows/<folder>.yml` that runs only on changes to that
folder, then add a row to the table above.
