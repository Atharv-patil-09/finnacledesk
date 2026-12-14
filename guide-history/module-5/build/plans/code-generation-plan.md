# Code Generation Plan: Module 5

## Step 1: Add imports to `links.py`
- [x] Add `import hmac` at the top
- [x] Add `import hashlib` at the top
- [x] Add `import re` at the top

These modules provide HMAC-SHA256 signing (`hmac`, `hashlib`) and pattern matching for claim_id validation (`re`).

## Step 2: Implement `sign()` function
- [x] Replace the `NotImplementedError` with the implementation
- [x] Encode the payload as UTF-8 bytes: `payload.encode('utf-8')`
- [x] Create HMAC with SHA256: `hmac.new(key, payload_bytes, hashlib.sha256)`
- [x] Return the hexadecimal digest: `.hexdigest()`
- [x] Verify the output is 64 lowercase hex characters

The signature is computed over the UTF-8 bytes of the payload string using HMAC-SHA256, then returned as a 64-character lowercase hexadecimal string.

## Step 3: Implement `make_token()` function
- [x] Replace the `NotImplementedError` with the implementation
- [x] Build the payload string: `f"{claim_id}.{decision}.{expires_at}"`
- [x] Call `sign(payload, key)` to get the signature
- [x] Return the complete token: `f"{payload}.{signature}"`

The token format is: `claim_id.decision.expires_at.signature`

## Step 4: Implement `check_token()` function - Part A: Parse and validate structure
- [x] Replace the `NotImplementedError` with the implementation
- [x] Split the token by dots: `parts = token.split('.')`
- [x] Check if there are exactly 4 parts; if not, return `("invalid", "", "")`
- [x] Extract the four parts: `claim_id, decision, expiry_str, signature = parts`
- [x] Validate claim_id matches pattern `EXP-\d+` using `re.fullmatch(r'EXP-\d+', claim_id)`; if not, return `("invalid", "", "")`
- [x] Validate decision is exactly `"approve"` or `"reject"`; if not, return `("invalid", "", "")`
- [x] Validate expiry_str is 1-12 digits using `re.fullmatch(r'\d{1,12}', expiry_str)`; if not, return `("invalid", "", "")`
- [x] Validate signature is exactly 64 hex characters using `re.fullmatch(r'[0-9a-f]{64}', signature)`; if not, return `("invalid", "", "")`

## Step 5: Implement `check_token()` function - Part B: Verify signature
- [x] Build the payload: `payload = f"{claim_id}.{decision}.{expiry_str}"`
- [x] Compute the expected signature: `expected_sig = sign(payload, key)`
- [x] Compare signatures using `hmac.compare_digest(expected_sig, signature)` (never use `==`)
- [x] If signatures don't match, return `("invalid", "", "")`

The timing-safe comparison prevents an attacker from measuring how long the comparison takes to learn how many characters were correct.

## Step 6: Implement `check_token()` function - Part C: Check expiry
- [x] Convert expiry_str to integer: `expires_at = int(expiry_str)`
- [x] Check if `now >= expires_at` (boundary second counts as expired)
- [x] If expired, return `("expired", claim_id, decision)` (note: returns the parsed values, not empty strings)
- [x] If not expired, return `("ok", claim_id, decision)`

## Step 7: Implement `record_decision()` function
- [x] Replace the `NotImplementedError` with the implementation
- [x] Execute a guarded UPDATE: `cursor = conn.execute("UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'", (new_status, claim_id))`
- [x] Check the row count: `cursor.rowcount`
- [x] Return `True` if `cursor.rowcount == 1` (this click was first)
- [x] Return `False` if `cursor.rowcount == 0` (someone already decided, or claim doesn't exist, or not waiting)

The WHERE clause with `status = 'manager_review'` ensures that only the first click can update the row. The database serializes concurrent updates, so even if two clicks arrive at the same instant, only one will find the status still set to 'manager_review'.

## Step 8: Run tests
- [x] Run `uv run pytest tests/test_module5.py` and verify all tests pass
- [x] Run `uv run pytest` and verify all project tests pass
- [x] Run `uv run approvals.py list` and verify a claim is waiting with Approve/Reject links
- [x] Run `uv run approvals.py decide "<approve link>"` and verify "Decision recorded: approved"
- [x] Run the same decide command again and verify "Decision already recorded"
- [x] Run `uv run check.py` and verify all checks pass

## Success Criteria

All eight steps completed with checkboxes ticked, and all six test commands show passing output.
