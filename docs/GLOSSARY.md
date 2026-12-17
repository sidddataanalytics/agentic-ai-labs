# Glossary

Terms used in `tool-server-lab/` and `multi-agent-lab/`, in alphabetical
order. Each entry has a plain definition, an AS400 or Alteryx analogy,
and where it appears. "Not used by name" means the word itself does not
appear in either project; the entry then points to the closest idea.

### Aggregator
- **Meaning:** The step that takes the answers to all the sub-tasks and combines them into one final answer.
- **Analogy:** Alteryx Union or Join tool bringing the branches back together.
- **Where:** `multi-agent-lab/src/multi_lab/aggregator.py` (`combine`).

### Hand-off
- **Meaning:** Passing the output of one step to the next step as its input, such as the planner's sub-tasks going to the workers.
- **Analogy:** AS400 job writing an output file that the next job in the stream reads.
- **Where:** Not used by name. The idea is in `multi-agent-lab/src/multi_lab/orchestrator.py`, which passes sub-tasks from planner to workers and results from workers to aggregator.

### Idempotent
- **Meaning:** An operation that gives the same outcome whether you run it once or several times.
- **Analogy:** AS400 `CHGOBJOWN` to the owner an object already has: running it again changes nothing.
- **Where:** Not used by name. In `tool-server-lab/src/tool_lab/registry.py`, `list_tools` only reads, so calling it again gives the same list; `register_tool` is not idempotent, because a second call with the same name raises `ValueError`.

### JSON Schema
- **Meaning:** A standard format for describing what data must look like, such as which fields are needed and what type each one is.
- **Analogy:** AS400 DDS file description, stating every field's name, type and length.
- **Where:** `tool-server-lab/docs/tool_server.md` and `tool-server-lab/LEARNING.md`, as something real MCP uses that this lab replaces with a simple `{"name": "string"}` dict.

### MCP (Model Context Protocol)
- **Meaning:** A published standard for how AI applications discover and call tools offered by other programs.
- **Analogy:** AS400 program call interface agreed across teams, so any program can call any other that follows it.
- **Where:** `tool-server-lab/docs/tool_server.md`, `tool-server-lab/README.md` and `tool-server-lab/LEARNING.md`; the lab is a simplified version inspired by it, not the real protocol.

### Orchestrator
- **Meaning:** The code that runs the planner, the workers and the aggregator in order and decides what happens when one fails.
- **Analogy:** AS400 CL program that calls each step in turn and keeps going when one job ends abnormally.
- **Where:** `multi-agent-lab/src/multi_lab/orchestrator.py` (`run`).

### Planner
- **Meaning:** The step that splits one large question into a short numbered list of sub-tasks.
- **Analogy:** AS400 control job that reads a request and submits several smaller jobs with `SBMJOB`.
- **Where:** `multi-agent-lab/src/multi_lab/planner.py` (`plan`).

### Registry
- **Meaning:** The catalogue of available tools, held as a dictionary keyed by tool name.
- **Analogy:** Alteryx Tool Palette, listing every tool with its purpose and inputs.
- **Where:** `tool-server-lab/src/tool_lab/registry.py` (`register_tool`, `list_tools`).

### Retry
- **Meaning:** Trying a failed step again, often after a short wait or with corrected input.
- **Analogy:** AS400 operator answering an error message with "R" (retry) instead of "C" (cancel).
- **Where:** Not used by name, and neither project retries automatically. `tool-server-lab/docs/tool_server.md` (section 4) explains that an error reply lets the model correct its arguments and try again.

### Schema validation
- **Meaning:** Checking incoming data against its declared description before using it, and reporting any problems.
- **Analogy:** Alteryx configuration warning on a tool before the workflow runs.
- **Where:** `tool-server-lab/src/tool_lab/validate.py` (`validate_arguments`: missing, unknown and wrong-type arguments).

### Timeout
- **Meaning:** A time limit after which a step is stopped and treated as failed.
- **Analogy:** AS400 data-queue receive (`QRCVDTAQ`) with a wait time: if nothing arrives in time, it gives up.
- **Where:** `.github/workflows/tool-server-lab.yml` and `.github/workflows/multi-agent-lab.yml` (`timeout-minutes: 10`); `multi-agent-lab/tests/test_orchestrator.py` uses `"timeout"` as the message of a fake worker failure. Neither project's code enforces a timeout.

### Tool
- **Meaning:** An ordinary function that an AI application runs on the model's behalf when the model asks for it.
- **Analogy:** AS400 callable `*PGM` with a fixed parameter list.
- **Where:** `tool-server-lab/` (registered in `registry.py`, called through `server.py`).

### Tool call
- **Meaning:** A request to run one named tool with given arguments, answered by a result or an error.
- **Analogy:** AS400 `CALL PGM(...) PARM(...)`.
- **Where:** `tool-server-lab/src/tool_lab/server.py` (the `call_tool` method of `handle_request`).

### Trace
- **Meaning:** A record of each step a run took and what it produced, used for debugging and audit.
- **Analogy:** AS400 job log showing each step and its messages.
- **Where:** Not used by name. `multi-agent-lab/src/multi_lab/orchestrator.py` returns the sub-tasks, each result and the answer together, and `multi-agent-lab/docs/multi_agent.md` notes that seeing these steps helps debugging and audit.

### Worker
- **Meaning:** The step that answers one sub-task on its own, without seeing the other sub-tasks.
- **Analogy:** AS400 single submitted batch job doing one unit of work.
- **Where:** `multi-agent-lab/src/multi_lab/worker.py` (`run_subtask`).
