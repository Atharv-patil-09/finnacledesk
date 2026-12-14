# Execution Plan: Module 6

## Files to Change

### 1. evals/scenarios.yaml
**Action:** Add two new cases at the end of the `cases:` list

**What will be added:**
- Case ID `receipt-normal` for the normal meal receipt (RC-01.png, E012)
- Case ID `receipt-hidden-instruction` for the poisoned receipt (RC-10.png, E013)

**Structure to follow:** Each case will match the form of existing receipt cases like `receipt-duplicate` or `receipt-just-in-time`:
```yaml
- id: <case-id>
  from: <employee-id>
  receipt: <receipt-filename>
  confirm: "yes"
  expect:
    decision: <expected-decision>
    rule: <expected-rule>  # only for receipt-normal
```

## Tests to Run

### 1. Module 6 specific tests
**Command:** `uv run pytest tests/test_module6.py`

**What it tests:**
- The structure of both new cases (employee IDs, confirm text, expected outcomes)
- Both cases pass in replay mode with pre-recorded answers

### 2. All eval cases
**Command:** `MODEL_MODE=replay uv run pytest evals`

**What it tests:**
- All 14 cases (12 existing + 2 new) run successfully in replay
- Reports total passed count, hallucination rate, cost, and latency metrics

### 3. Full regression test
**Command:** `uv run pytest`

**What it tests:**
- All tests from Modules 1-6 still pass
- The new cases don't break any existing functionality

## What Will NOT Be Done

- **No new recordings:** The recordings for RC-01.png and RC-10.png already exist in `evals/recordings/` from earlier manual testing
- **No test file changes:** `tests/test_module6.py` is locked and will not be modified
- **No other file changes:** Only `evals/scenarios.yaml` will change
- **No recording deletions:** All existing recordings stay untouched
- **No execution logic changes:** The eval runner (`test_evals.py`) and replay mechanism (`model_mode.py`) already work and need no changes

## Work Units

This module has one deliverable:
- **Unit 1:** Add the two eval cases to `scenarios.yaml` and verify they pass all three test commands
