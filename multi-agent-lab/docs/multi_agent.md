# The planner, workers, aggregator pattern

## What it is

A large question is handled in three stages:

1. **Plan.** One model call reads the question and writes a short,
   numbered list of sub-tasks.
2. **Work.** Each sub-task is sent separately to a model. Each call sees
   only its own sub-task, not the others.
3. **Aggregate.** One more model call reads the original question and
   all the sub-task results, and writes the final answer.

An **orchestrator** runs the stages in order and decides what happens
when something goes wrong.

AS400 picture: a control job submits batch jobs, each does its part,
and a final job merges their output. Alteryx picture: split into
branches, process each, Union them back.

People often call each stage an "agent". In this lab an agent is
nothing more mysterious than *a function that builds a prompt, calls a
model, and handles the reply*.

## When it helps

- **The question really has separable parts.** "Compare the climate,
  cost of living and transport of three cities" splits cleanly into
  independent lookups.
- **Each part benefits from focus.** A short prompt about one thing is
  often answered better than one long prompt about everything.
- **Parts can run in parallel.** Workers do not depend on each other, so
  in a real system they can run at the same time (this lab runs them
  one after another, to keep it simple).
- **You want partial results to survive.** If one worker fails, the
  others still deliver; the answer can say what is missing.
- **You want to see the reasoning steps.** The list of sub-tasks and
  each result are visible and testable on their own, which helps
  debugging and audit.

## When it only adds cost and complexity

Be honest with yourself here; this pattern is over-used.

- **More calls, more cost, more waiting.** A question split into 4
  sub-tasks costs at least 6 model calls (1 plan + 4 work + 1
  aggregate) instead of 1. If workers run one after another, the user
  waits for all of them.
- **Simple questions get worse, not better.** "What is the capital of
  France?" does not need a plan. Splitting it adds latency and gives the
  planner a chance to invent pointless sub-tasks.
- **Lost context.** Workers do not see each other's work. If the parts
  depend on each other ("find X, then use X to compute Y"), splitting
  them breaks the link. That needs a sequential chain, not parallel
  workers.
- **Errors compound.** A bad plan poisons everything after it. The
  aggregator can also smooth over a wrong worker result and make it
  sound confident.
- **More code to test and maintain.** Parsing the plan, handling
  failures and merging results are all places for bugs. A single
  well-written prompt is often good enough.
- **Harder to explain to stakeholders.** "Six model calls with a
  planner" is harder to reason about, budget and govern than one call.

A good rule: start with one model call. Move to this pattern only when
you can show that a single call does worse on real examples, and the
extra cost is worth it.

## Design choices in this lab (and why)

- **Models are plain functions.** No SDK, no key, no network. You can
  test every stage with fakes and swap in a real model later without
  changing the stages.
- **At most 5 sub-tasks.** A cap keeps cost bounded if the planner
  over-splits.
- **Fallback to the question itself.** If the planner reply has no
  numbered lines, the question becomes the single sub-task, so the
  pipeline degrades to "one worker call" instead of crashing.
- **Failures are recorded, not raised.** A failed worker becomes
  `"FAILED: <message>"`, so the aggregator can mention the gap. Like a
  job log entry rather than stopping the whole batch.
- **Empty results short-circuit.** `combine` returns `"no results"`
  without spending a model call on nothing.

## Order to implement

Do them in this order; each step uses only what came before.

1. **`worker.run_subtask`** — the smallest piece: one prompt, one call,
   strip the reply. Run `pytest tests/test_worker.py -v` until green.
2. **`planner.plan`** — input checking (`ValueError`), text parsing of
   numbered lines, the cap of 5, and the fallback.
   Run `pytest tests/test_planner.py -v`.
3. **`aggregator.combine`** — the empty-list shortcut, then building a
   numbered prompt. Run `pytest tests/test_aggregator.py -v`.
4. **`orchestrator.run`** — wire the three together, then add the
   `try/except` so one failing worker does not stop the run.
   Run `pytest tests/test_orchestrator.py -v`.
5. Run `pytest` for everything, and update the status table in
   `README.md`.

Tips while you work:

- Read the test file for a module before writing its code. The tests
  are the specification.
- Change one thing at a time and re-run the tests.
- Print the prompt you build (`print(prompt)`) and run pytest with
  `-s` to see it.

## Going further (optional, after all tests pass)

- Run the workers in parallel with `concurrent.futures.ThreadPoolExecutor`
  and check that the results stay in sub-task order.
- Count model calls per question and compare against a single-call
  baseline on a few public example questions.
- Write a tiny adapter that turns a real model SDK into the
  `prompt -> text` function shape, using your own personal account key
  kept outside the repository.
