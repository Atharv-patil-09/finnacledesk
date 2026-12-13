# Code Generation Plan: Module 3a

## Steps

- [x] **Step 1:** Add imports at the top of `finnacle_mcp_server/server.py`
  - Add `import csv` and `from pathlib import Path` to the imports section

- [x] **Step 2:** Create the input model `GetMyExpenseClaimsInput`
  - Define an empty Pydantic `BaseModel` class with no fields
  - Place it after `SearchHandbookInput` and before the tool function

- [x] **Step 3:** Implement the `get_my_expense_claims` tool function
  - Add the `@mcp.tool()` decorator
  - Define function signature with `ctx: Context` parameter only
  - Write the docstring describing what the tool returns, field formats, and that it takes no input
  - Read asker ID using `getattr(ctx.request_context.meta, "asker_id", None)`
  - Raise error if asker is None, with message containing "asker"
  - Open and read `data/expense_claims.csv` using `csv.DictReader`
  - Filter rows where `row["employee_id"]` matches asker ID
  - Convert `amount` field from string to int for each claim
  - Sort claims by `expense_date` in descending order (newest first)
  - Log the asker ID and count of claims using `logger.info()` to stderr
  - Return claims as JSON string using `json.dumps()`

- [x] **Step 4:** Verify the implementation
  - Review code to confirm: no inputs, asker from `_meta` with `getattr()`, logs to stderr only, `mcp` version unchanged at 1.30.0

## Implementation Notes

**Why no inputs:** The Pydantic model is empty so the AI model writing tool arguments cannot specify an employee ID. This enforces that only the system (via `_meta.asker_id`) determines whose claims are returned.

**Why getattr():** The `_meta` object is not a dictionary, so we use `getattr(ctx.request_context.meta, "asker_id", None)` to safely read the attribute.

**Why read CSV fresh:** Simple approach for a learning module with 6 claims. The tool sees any CSV changes immediately without server restart.

**Why sort by expense_date:** "Recent expenses" naturally means recent expense dates, not submission dates.

**Why log to stderr:** MCP servers communicate over stdout (standard output), so any print to stdout breaks the protocol. The `logger` writes to stderr.
