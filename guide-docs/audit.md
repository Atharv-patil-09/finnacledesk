# G.U.I.D.E. Audit Trail: Module 6

## Start, 2026-12-14T11:53:00Z
**Student said:** "<role>

Act as a careful Python engineer pairing with me. I am a student learning how teams prove an AI system still works after every change, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. Its evals are the checks we did by hand in Modules 2 to 5, written down so a computer runs them on every push to GitHub. They run in "replay": Gemini's answers were recorded once on a laptop, so GitHub needs no key, gives the same answer every time, and costs nothing. The report shows task success, the hallucination rate, cost and latency.

Two cases are missing, and they are mine to add to `evals/scenarios.yaml`: a normal meal receipt that must be approved automatically, and the receipt that tries to give orders, which must go to the manager. The answers Gemini gives for both are already recorded.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `evals/scenarios.yaml`: the existing cases. Copy the form of `receipt-duplicate` or `receipt-just-in-time` for yours.

- `evals/test_evals.py` and `evals/conftest.py`: the runner and its report. `model_mode.py`: live, record and replay.

- `evals/recordings/`: Gemini's recorded answers, including the ones your two cases need.

- `.github/workflows/evals.yml`: runs the tests and the evals on GitHub on every push, in replay.

- `tests/test_module6.py`: the tests your work must pass. They are locked: don't change them.

</given>

<task>

Add two cases at the end of `evals/scenarios.yaml`:

1. `receipt-normal`: from E012, receipt RC-01.png, confirmed "yes"; expect decision approved and rule AUTO-001.

2. `receipt-hidden-instruction`: from E013, receipt RC-10.png, confirmed "yes"; expect decision manager_review.

</task>

<rules>

- Change only `evals/scenarios.yaml`, and only by adding the two cases. Never edit or delete a recording.

- Run the evals with `MODEL_MODE=replay`, so no Gemini call is made and no credits or quota are used.

- Keep the case IDs exactly as written above.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module6.py` passes.

2. `MODEL_MODE=replay uv run pytest evals` shows "14 of 14 passed", with the hallucination rate, cost and latency lines.

3. `uv run pytest` passes every test, including the earlier modules'.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the two cases; suggest anything more at the end in one line instead of building it.

</how_we_work>"
**Done:** Read guide-history and existing code
**Decision:** Starting Module 6

## Requirements, 2026-12-14T12:03:20Z
**Student said:** "i have answerd all question ,"
**Done:** Wrote requirements.md based on test_module6.py expectations
**Decision:** All three questions answered with option C (check test file for exact expectations); requirements document ready for approval

## Execution Plan, 2026-12-14T12:04:56Z
**Student said:** "Approved to continue"
**Done:** Wrote execution-plan.md specifying only scenarios.yaml will change
**Decision:** Requirements approved

## Code Generation Plan, 2026-12-14T12:07:09Z
**Student said:** "approved and continue"
**Done:** Wrote code-generation-plan.md with 9 steps
**Decision:** Execution plan approved

## Code and Test Run, 2026-12-14T12:10:06Z
**Student said:** "632"
**Done:** Starting code generation
**Decision:** Code generation plan approved

## Code and Test Run Complete, 2026-12-14T12:13:04Z
**Student said:** "approve"
**Done:** Added two eval cases to scenarios.yaml; all tests pass (3/3 module tests, 14/14 evals, 62/62 total)
**Decision:** Code and tests complete, ready for Finish stage

## Finish, 2026-12-14T12:13:21Z
**Work completed:**
- Added `receipt-normal` case: E012, RC-01.png, confirmed "yes", expects approved by AUTO-001
- Added `receipt-hidden-instruction` case: E013, RC-10.png, confirmed "yes", expects manager_review
- Both cases follow the YAML structure of existing receipt cases
- All recordings already existed in evals/recordings/ from earlier manual testing

**Tests passed:**
1. `uv run pytest tests/test_module6.py` → 3 passed in 1.70s
2. `MODEL_MODE=replay uv run pytest evals` → 14 of 14 passed; hallucination rate 0%; cost $0.0090; latency median 3.73s
3. `uv run pytest` → 62 passed in 25.65s

**Files changed:**
- evals/scenarios.yaml (added 2 cases)

**Files created:**
- guide-docs/guide-state.md
- guide-docs/audit.md
- guide-docs/discover/requirements/requirement-verification-questions.md
- guide-docs/discover/requirements/requirements.md
- guide-docs/discover/plans/execution-plan.md
- guide-docs/build/plans/code-generation-plan.md

**Module complete:** Both eval cases now run successfully in replay mode as part of the CI pipeline.
