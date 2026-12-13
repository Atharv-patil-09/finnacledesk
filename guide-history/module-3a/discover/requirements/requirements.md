# Requirements: Module 3a — get_my_expense_claims tool

## Goal
Add a tool to the MCP server that lets an employee retrieve their own expense claims through the AI desk, securely enforcing that each employee sees only their own data.

## Functional Requirements

### FR1: Return only the asker's claims
The tool returns a JSON list of expense claims belonging to the employee identified in the request's `_meta.asker_id`. It reads `data/expense_claims.csv` fresh on each call, filters by `employee_id` matching the asker, and returns claims sorted by `expense_date` descending (newest first).

**Test:** `uv run tools_check.py --as E017` returns only claim EXP-0033 (E017's one claim). `uv run tools_check.py --as E012` returns EXP-0031 and EXP-0027 in that order (E012's two claims, newest first).

### FR2: No inputs to the tool
The tool accepts no arguments. Its Pydantic input model has no fields, so the AI model cannot specify an employee ID or any other parameter.

**Test:** `uv run pytest tests/test_module3a.py::test_the_tool_takes_no_inputs` passes, verifying the tool's input schema has no properties.

### FR3: Each claim has all CSV fields
Each returned claim is a JSON object with these fields from the CSV: `claim_id`, `employee_id`, `expense_date` (YYYY-MM-DD string), `vendor`, `category`, `amount` (number in rupees), `status`, `decided_by`, and `submitted_on` (YYYY-MM-DD string).

**Test:** `uv run pytest tests/test_module3a.py::test_each_claim_has_the_described_fields` passes, checking all eight fields are present and dates are formatted as YYYY-MM-DD.

### FR4: Handle unknown employees gracefully
If the asker's employee ID doesn't exist in the data, the tool returns an empty list (not an error).

**Test:** `uv run pytest tests/test_module3a.py::test_an_unknown_employee_gets_no_claims` passes when calling with employee ID "E999".

## Guardrails

### GR1: Asker identity comes from the system, never the model
The tool reads the asker ID from `ctx.request_context.meta.asker_id` using `getattr()`. The desk's `mcp_runtime.py` sets this value; the AI model only writes the tool's arguments, which are empty.

**How enforced:** The tool has no input fields (FR2), so the model has no way to name an employee. The asker is read inside the tool's implementation with `getattr(ctx.request_context.meta, "asker_id", None)`.

**Test:** The input schema check (FR2) proves the model cannot specify an employee. All other tests confirm the tool uses the asker from `_meta` by passing different asker IDs in the test calls.

### GR2: Calls without an asker are rejected
If `_meta.asker_id` is missing (None), the tool raises an error stating the asker is required. This prevents anonymous access to expense data.

**How enforced:** Check `asker_id` at the start of the tool. If it's None, raise an error with a message containing the word "asker".

**Test:** `uv run pytest tests/test_module3a.py::test_a_call_with_no_asker_is_refused` passes, verifying the tool returns an error when called without `_meta.asker_id`.

### GR3: No sensitive data logged
The tool logs only the asker's employee ID and the count of claims returned. It does not log amounts, vendors, or other claim details.

**How enforced:** Use `logger.info()` with just the asker ID and result count, following the pattern in `search_handbook`.

**Test:** Manual inspection of the code during code review. The logger statement will be visible in the implementation.

## Tool Description (for the AI model)
The tool's docstring will state:
- What it returns: a JSON list of the calling employee's expense claims
- Sorted order: newest first by expense date
- Fields: claim_id, employee_id, expense_date (YYYY-MM-DD), vendor, category, amount (rupees), status, decided_by, submitted_on (YYYY-MM-DD)
- No inputs required

## Summary
This tool gives the AI model secure read access to expense claims. The employee ID comes from the desk's authentication system (via `_meta`), not from the model's output, so the model cannot access another employee's data no matter how it phrases the request.
