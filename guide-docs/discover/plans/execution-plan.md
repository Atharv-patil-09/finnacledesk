# Execution Plan: Module 3a

## Files to Change

### 1. `finnacle_mcp_server/server.py`
**What:** Add the `get_my_expense_claims` tool after the existing `search_handbook` tool.

**Changes:**
- Import `csv` and `Path` from standard library
- Create a Pydantic model `GetMyExpenseClaimsInput` with no fields (empty class)
- Add the `@mcp.tool()` decorated function `get_my_expense_claims` with:
  - Context parameter to access `_meta`
  - Code to read asker from `ctx.request_context.meta.asker_id` using `getattr()`
  - Error raised if asker is None
  - CSV reading code using Python's `csv.DictReader`
  - Filtering by employee_id matching asker
  - Sorting by expense_date descending
  - Amount conversion from string to int
  - Logging the asker and claim count
  - Return as JSON string

**Lines of code:** Approximately 30-35 lines for the tool function and input model.

## Tests to Run

1. **`uv run pytest tests/test_module3a.py`** — All 7 locked tests must pass:
   - Tool exists in MCP server
   - E017 sees only their claim
   - Claims come newest first (E012's test)
   - Each claim has all 8 fields
   - Tool takes no inputs
   - Call with no asker is refused
   - Unknown employee gets empty list

2. **`uv run tools_check.py --as E017`** — Manual check: should list only EXP-0033

3. **`uv run tools_check.py --as E012`** — Manual check: should list EXP-0031 and EXP-0027 (in that order)

4. **`uv run check.py`** — All linting and type checks pass

## What I Will Not Do

- Change any other files (`mcp_runtime.py`, `handler.py`, test files, data files remain untouched)
- Add caching or performance optimization (read CSV fresh each time as decided)
- Add data validation for the CSV (assume all rows are valid)
- Build the agent that decides when to call this tool (that's Module 3b)
- Add any UI or chat page integration (can't be tested until Module 3b)

## Work Units

**Unit 1:** Add the `get_my_expense_claims` tool to `server.py`
- This is one focused change: a single tool function following the existing `search_handbook` pattern

**Testing:** Run all four test commands above to verify the tool works correctly and securely.
