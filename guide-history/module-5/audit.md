# G.U.I.D.E. Audit Trail: Module 5

## Start, 2026-12-14T09:53:39Z
**Student said:** "FinnacleDesk is a Finance help desk that runs on my laptop. In Module 4, claims that can't be approved automatically are marked for the manager's review. In this module the manager decides them, by opening an Approve or a Reject link and pressing Confirm.

Two things must be true, and both are enforced in code. A link can't be forged or altered: each one carries an HMAC-SHA256 signature made with a secret key that only the desk holds, so changing a single character breaks it. And only the first decision counts: if the manager clicks Approve twice, or Approve and then Reject, the second click changes nothing, even if both arrive at the same moment.

Those two pieces are mine: four functions in `links.py`.

These files are given and already work. Read them before you plan, and use them as they are:

- `links.py`: the four empty functions, `sign()`, `make_token()`, `check_token()` and `record_decision()`. Their docstrings are the contract, including the token's exact form.

- `approvals.py`: holds the secret key in `data/approval.key`, stores each link's expiry, and calls your functions. Its commands `uv run approvals.py list` and `uv run approvals.py decide "<link>"` test the links from the terminal.

- `approval_pages.py`: the manager's pages, `/manager` and `/approve`.

- `tests/test_module5.py`: the tests your work must pass. They are locked: don't change them. If you want an extra test, add it in a new file.

Fill in the four functions in `links.py`.

- Use Python's `hmac` and `hashlib` modules for the signature, and compare signatures with `hmac.compare_digest`, never `==`, so the time taken doesn't reveal how much of a forged signature was right.

- "First click wins" is one guarded UPDATE whose WHERE clause includes `status = 'manager_review'`; its row count says whether this click was first. Don't read the status first and then write: two clicks at the same moment could both pass the read.

- `record_decision()` doesn't commit; `approvals.py` runs it inside its own transaction.

- Never print, log or commit the key. `data/approval.key` is already in `.gitignore`.

- Change only `links.py`.

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module5.py` passes.

2. `uv run pytest` passes every test, including the earlier modules'.

3. `uv run approvals.py list` shows a waiting claim with an Approve and a Reject link (Sneha's RC-10, filed in Module 4's done checks). If the list is empty because you already decided that claim earlier in this module, don't file anything: quote the output you printed then. Only if no claim has been waiting at any point, file it first: `uv run ask.py --receipt receipts/RC-10.png --as E013`, then `uv run ask.py "Yes, file it" --as E013`.

4. `uv run approvals.py decide "<the Approve link>"` prints "Decision recorded: approved", and running it again prints "Decision already recorded".

5. `uv run check.py` passes every line.

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the four functions in `links.py`; suggest anything more at the end in one line instead of building it."
**Done:** Read the given files (`links.py`, `approvals.py`, `approval_pages.py`, `tests/test_module5.py`), created `guide-docs/` and initialized state tracking
**Decision:** Starting Module 5 fresh; moving to Requirements stage

## Requirements, 2026-12-14T10:01:13Z
**Student said:** "I've answered all the questions. Please continue."
**Done:** Wrote requirement verification questions, received answers (all A - matching recommendations), wrote requirements document covering four functions, their validation rules, guardrails, and test criteria
**Decision:** Requirements document complete and checked against checklist; waiting for student approval

## Execution plan, 2026-12-14T10:04:13Z
**Student said:** "Approve and continue."
**Done:** Requirements approved
**Decision:** Moving to execution plan

## Execution plan, 2026-12-14T10:04:13Z
**Student said:** "Approve and continue."
**Done:** Wrote execution plan listing the one file to change (`links.py`), the four functions to fill in, the tests to run, and the implementation order
**Decision:** Execution plan complete and checked against checklist; waiting for student approval

## Code generation plan, 2026-12-14T10:06:47Z
**Student said:** "Approve and continue."
**Done:** Execution plan approved
**Decision:** Moving to code generation plan

## Code generation plan, 2026-12-14T10:06:47Z
**Student said:** "Approve and continue."
**Done:** Wrote code generation plan with 8 steps: add imports, implement four functions (sign, make_token, check_token in three parts, record_decision), and run tests. Each step has checkboxes and explains the technical reasoning (timing-safe comparison, guarded UPDATE, etc.)
**Decision:** Code generation plan complete and checked against checklist; waiting for student approval

## Code and test run, 2026-12-14T10:10:09Z
**Student said:** "Approve and continue."
**Done:** Code generation plan approved
**Decision:** Starting implementation

## Code and test run, 2026-12-14T10:16:30Z
**Student said:** "Approve and continue."
**Done:** Implemented all four functions in `links.py` (sign, make_token, check_token, record_decision) with imports (hmac, hashlib, re). All tests pass: Module 5 (9/9), all project tests (59/59), terminal commands work (filed RC-10, listed claim with links, decided with approve link, second click refused), check.py passes (9/9).
**Decision:** All implementation complete and verified; waiting for student to run done checks and approve

## Finish, 2026-12-14T10:21:36Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message "Module 5: the manager decides"."
**Done:** Updated guide-state.md and audit.md to Finish stage
**Decision:** Ready to stage files, check for keys, and commit
