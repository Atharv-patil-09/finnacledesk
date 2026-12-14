# Execution Plan: Module 5

## Files to Change

### 1. `links.py` (modify)
Fill in the four empty functions:
- `sign()` - compute HMAC-SHA256 signature
- `make_token()` - build signed token string
- `check_token()` - validate token structure, signature, and expiry
- `record_decision()` - atomic database update with "first click wins" logic

Add imports at the top: `import hmac`, `import hashlib`, and `import re` (for pattern validation).

## Tests to Run

1. **Module 5 unit tests:** `uv run pytest tests/test_module5.py`  
   These test each function directly with known inputs and outputs.

2. **All project tests:** `uv run pytest`  
   Ensures we haven't broken anything from earlier modules.

3. **Terminal command - list:** `uv run approvals.py list`  
   Shows the manager's inbox with Approve and Reject links for waiting claims. We'll verify that a claim (Sneha's RC-10) is listed with valid links.

4. **Terminal command - decide:** `uv run approvals.py decide "<approve link>"`  
   Records the decision, then run again to verify second click is refused.

5. **Code quality:** `uv run check.py`  
   Linter and formatter checks.

6. **Key safety check:** `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"`  
   After staging, verify no API keys are in the commit.

## Implementation Order

1. **`sign()` first** - the foundation. Use `hmac.new()` with SHA256, return hexdigest.

2. **`make_token()` second** - builds the token by joining parts and calling `sign()`.

3. **`check_token()` third** - most complex. Parse, validate structure (regex for claim_id, check decision in allowed values, check expiry digits, check signature length), verify signature with `hmac.compare_digest()`, check expiry against now.

4. **`record_decision()` last** - simple guarded UPDATE, check rowcount.

## What We Will Not Do

- Not changing `approvals.py`, `approval_pages.py`, or `tests/test_module5.py` (all given and locked)
- Not adding new web routes or CLI commands
- Not creating a new test file (the locked tests are comprehensive)
- Not adding logging or error messages (functions return status codes)
- Not validating that claim_id exists in database within `check_token()` (the caller does this)
