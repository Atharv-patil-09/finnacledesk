# Execution Plan: Module 4

## Files to change

1. **`claim_rules.py`** — Fill in the `decide_claim()` function with the three rules (FIN-001, FIN-003, FIN-008) and decision logic. This is the only application code that changes.

## Tests to run

1. **`uv run pytest tests/test_module4.py`** — The locked tests for this module (11 tests covering all three rules, edge cases, and the checks list).

2. **`uv run pytest`** — All tests including earlier modules, to confirm nothing broke.

3. **`uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012`** — End-to-end test through the chat route: read a receipt, file it, and confirm it's approved (AUTO-001).

4. **`uv run check.py`** — Linter, formatter, and type checker for code quality.

## What we will not do

- Change `claim_decision.py`, `receipt_reader.py`, `receipt_flow.py`, `claims_store.py`, `handler.py`, or any other given files. They already work and gather what `decide_claim()` needs.

- Change `tests/test_module4.py` (it's locked). Any extra tests would go in a new test file, but the module doesn't require them.

- Add logging, error messages, or UI changes. The function returns structured data; `claim_decision.py` handles the rest.

- Optimize beyond the required set-based duplicate detection. The function will be fast enough for the desk's scale (a few hundred claims per employee).

## Work estimate

One unit of work: implement `decide_claim()` with all three rules, decision logic, and checks list (about 50-60 lines of Python).
