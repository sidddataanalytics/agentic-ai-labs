# multi-agent-lab

A minimal **planner → workers → aggregator** pattern, built by you, one
function at a time.

A question goes in. A *planner* splits it into a few sub-tasks. A
*worker* answers each sub-task on its own. An *aggregator* combines the
answers into one reply. An *orchestrator* runs the three in order.

Every language model here is a plain Python function you pass in
(`prompt -> text`). The tests pass in fake functions, so **no API, no
key and no network** are needed.

The code in `src/multi_lab/` is **empty stubs**: each function only
raises `NotImplementedError`. Your job is to fill them in until the
tests pass. Read [LEARNING.md](LEARNING.md) first, then
[docs/multi_agent.md](docs/multi_agent.md).

## Folder layout

```
multi-agent-lab/
├── pyproject.toml        project settings; tells pytest where the code is
├── requirements.txt      only pytest
├── README.md             this file
├── LEARNING.md           concepts and Python basics, with AS400/Alteryx analogies
├── docs/multi_agent.md   the pattern, its trade-offs, and your build order
├── src/multi_lab/        the code you write
│   ├── planner.py        plan(question, llm) -> list[str]
│   ├── worker.py         run_subtask(subtask, llm) -> str
│   ├── aggregator.py     combine(question, results, llm) -> str
│   └── orchestrator.py   run(question, planner_llm, worker_llm, aggregator_llm) -> dict
└── tests/                one test file per module, plus test_docs.py
```

## Setup on WSL 2 Ubuntu

Open your Ubuntu terminal (or the VS Code terminal connected to WSL).

1. Install Python's virtual-environment and package tools, and git
   (one-off; asks for your Ubuntu password):

   ```bash
   sudo apt update
   ```

   ```bash
   sudo apt install python3-venv python3-pip git
   ```

2. Get the repository and move into this project:

   ```bash
   git clone https://github.com/sidddataanalytics/agentic-ai-labs.git
   ```

   ```bash
   cd agentic-ai-labs/multi-agent-lab
   ```

3. Create a virtual environment. This is a private copy of Python just
   for this project, like a separate library list on the AS400, so what
   you install here does not affect anything else:

   ```bash
   python3 -m venv .venv
   ```

4. Switch it on (do this each time you open a new terminal; your prompt
   will start with `(.venv)`):

   ```bash
   source .venv/bin/activate
   ```

5. Install pytest:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the tests:

   ```bash
   pytest
   ```

   To run one file only:

   ```bash
   pytest tests/test_worker.py -v
   ```

## What to expect when you first run pytest

The two tests in `tests/test_docs.py` pass. Every other test **fails
with `NotImplementedError`**. That is correct: it means the tests are
waiting for your code. Each function you implement turns its tests
green.

## Status

| Module | Function | Tests | Status |
|---|---|---|---|
| `worker.py` | `run_subtask` | `tests/test_worker.py` | ⬜ to do |
| `planner.py` | `plan` | `tests/test_planner.py` | ⬜ to do |
| `aggregator.py` | `combine` | `tests/test_aggregator.py` | ⬜ to do |
| `orchestrator.py` | `run` | `tests/test_orchestrator.py` | ⬜ to do |
| docs | README, LEARNING | `tests/test_docs.py` | ✅ passing |

Update the table (⬜ → ✅) as you go.

## Continuous integration

`.github/workflows/multi-agent-lab.yml` (at the repository root) runs
only when files in `multi-agent-lab/` change. It has two jobs:

- **working code** runs `tests/test_docs.py` and must pass.
- **learner progress** runs all tests; it is allowed to fail
  (`continue-on-error: true`) while the stubs are still empty.
