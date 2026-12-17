# LEARNING: concepts first, then code

Read this before you open any `.py` file.

## 1. The idea in one picture

```
              ┌──────────┐
 question ──▶ │ planner  │ ── "1. ...", "2. ...", "3. ..."
              └──────────┘
                 │   │   │
          ┌──────┘   │   └──────┐
          ▼          ▼          ▼
      ┌────────┐ ┌────────┐ ┌────────┐
      │ worker │ │ worker │ │ worker │   each answers one sub-task
      └────────┘ └────────┘ └────────┘
          │          │          │
          └──────┐   │   ┌──────┘
                 ▼   ▼   ▼
              ┌────────────┐
              │ aggregator │ ──▶ one final answer
              └────────────┘
```

**AS400 analogy.** Think of a nightly batch. A control job reads the
request and submits several smaller jobs to the job queue (`SBMJOB`).
Each job does one piece of work. A final job waits for them, reads their
output files and produces one report. If one job ends abnormally, the
operator sees it in the job log and the report notes the gap; the whole
night's run is not thrown away.

**Alteryx analogy.** One input stream is split into several branches.
Each branch has its own tools. At the end, a Union or Join tool brings
the branches back together into one output.

In this lab:

| Role | AS400 | Alteryx | Here |
|---|---|---|---|
| Planner | control job that submits jobs | the split into branches | `planner.plan` |
| Worker | one submitted batch job | one branch | `worker.run_subtask` |
| Aggregator | final merge/report job | Union / Join | `aggregator.combine` |
| Orchestrator | the CL program running it all | the whole canvas | `orchestrator.run` |

## 2. "The llm is just a function"

In real systems the planner, worker and aggregator each call a language
model over the internet. Here we hide that behind the simplest possible
contract:

```python
reply = llm("some prompt text")   # text in, text out
```

Your code never knows whether `llm` is a real model or a fake. This is
**dependency injection**: the caller hands in the thing to use. On the
AS400 it is like a program that calls whatever program name is passed
as a parameter, so you can pass a test stub instead of the live one.

Because of this, tests can hand in a fake that returns pre-written
replies and remembers what it was asked. See `ScriptedLLM` in
`tests/conftest.py`.

## 3. Python you will need (small pieces)

**Functions with type hints.** The hints document intent; Python does
not enforce them.

```python
def greet(name: str) -> str:
    return "Hello " + name
```

**Lists and loops.**

```python
items = []
for word in ["a", "b"]:
    items.append(word.upper())   # items is now ["A", "B"]
```

**Strings.** `text.strip()` removes spaces and newlines at both ends.
`text.splitlines()` splits text into a list of lines.
`f"{n}. {item}"` builds a string with values in it.

**Raising and catching errors.** Like `MONMSG` in CL:

```python
try:
    risky()
except Exception as err:
    print("it failed:", err)    # str(err) is the message
```

**Dictionaries** (key → value, like a keyed record):

```python
row = {"name": "Paris", "pop": 2.1}
row["name"]    # "Paris"
```

## 4. How tests work here

Each test is a small function whose name starts with `test_`. `pytest`
finds and runs them. `assert something` fails the test if `something`
is false. A comment above each test says what it proves.

Right now most tests fail with `NotImplementedError`, because the
functions they call are empty stubs. That is your to-do list.

Fixtures: a test that takes a parameter called `scripted_llm` gets the
`ScriptedLLM` class from `tests/conftest.py` automatically. You write
`llm = scripted_llm(["reply one"])` to make a fake model.

## 5. Order of work

See [docs/multi_agent.md](docs/multi_agent.md) for the build order and
for an honest view of when this pattern is worth it.
