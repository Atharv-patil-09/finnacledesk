# Requirements: Module 5 - Signed Approval Links

## Goal

Fill in four functions in `links.py` to create cryptographically signed approval links and enforce "first click wins" logic. A manager receives Approve and Reject links for claims waiting for review. Each link contains an HMAC-SHA256 signature that proves it came from the desk, and the database ensures that only the first click on any link for a claim records a decision.

## Functional Requirements

### FR1: Sign a payload with HMAC-SHA256
`sign(payload, key)` computes the HMAC-SHA256 signature of the payload string (encoded as UTF-8 bytes) using the secret key, and returns it as 64 lowercase hexadecimal characters.

**Test:** Call `sign("EXP-0035.approve.1800172800", KEY)` and verify it returns exactly `"c4cc7040613084bd8ff103de8d4a19e38484fc1427fd9ca78c7308e21764bf9c"`. Verify that different payloads and different keys produce different signatures, and that the output contains only the characters `0-9a-f`.

### FR2: Create a signed token
`make_token(claim_id, decision, expires_at, key)` builds a token in the format `claim_id.decision.expires_at.signature`, where the signature is the result of calling `sign()` on the first three parts joined with dots.

**Test:** Call `make_token("EXP-0035", "approve", LATER, KEY)` and verify the token starts with `"EXP-0035.approve."`, has exactly three dots (four parts), and that calling `check_token()` on it returns `("ok", "EXP-0035", "approve")`.

### FR3: Validate token structure and signature
`check_token(token, key, now)` parses the token and validates its form, signature, and expiry. It returns a tuple `(outcome, claim_id, decision)` where outcome is `"ok"`, `"invalid"`, or `"expired"`.

A token is **invalid** (returns `("invalid", "", "")`) if:
- It doesn't have exactly four dot-separated parts
- The claim_id doesn't match the pattern `EXP-\d+` (EXP- followed by one or more digits)
- The decision is not exactly `"approve"` or `"reject"`
- The expiry is not a string of 1-12 digits
- The signature is not exactly 64 hexadecimal characters
- The signature doesn't match the HMAC-SHA256 of `claim_id.decision.expiry` with the given key (compare using `hmac.compare_digest`, never `==`)

A token is **expired** (returns `("expired", claim_id, decision)`) if the form and signature are valid but `now >= expires_at` (the boundary second counts as expired).

A token is **ok** (returns `("ok", claim_id, decision)`) if all checks pass.

**Test:** Verify that a good token returns `"ok"` with the correct claim_id and decision. Verify that changing any character in any part of the token (including the signature itself) returns `"invalid"`. Verify that a token signed with a different key returns `"invalid"`. Verify that malformed tokens (empty string, too few parts, wrong formats) return `"invalid"`. Verify that a token with `expires_at` in the past returns `"expired"` with the parsed claim_id and decision. Verify that a token expiring at exactly `now` returns `"expired"`.

### FR4: Record the first decision only
`record_decision(conn, claim_id, new_status)` updates the claim's status to `new_status` and sets `decided_by` to `"manager"`, but only if the claim's current status is `"manager_review"`. It returns `True` if a row was updated (this click was first), or `False` if no row was updated (someone already decided, or the claim doesn't exist). The function does not commit; the caller manages the transaction.

The UPDATE statement must be guarded: `WHERE claim_id = ? AND status = 'manager_review'`. This ensures that two simultaneous clicks cannot both succeed, even if they both read the status at the same moment, because the database processes them serially and only the first one finds `status = 'manager_review'`.

**Test:** Insert a claim with status `'manager_review'`. Call `record_decision(conn, claim_id, "approved")` and verify it returns `True` and the status is now `"approved"` with `decided_by = "manager"`. Call it again with `"rejected"` and verify it returns `False` and the status is still `"approved"` (unchanged). Insert a claim with status `"refused"`. Call `record_decision()` and verify it returns `False` and the status is still `"refused"`.

## Guardrails

**G1: Timing-safe signature comparison**  
`check_token()` must use `hmac.compare_digest()` to compare the expected and actual signatures, never `==`. The `==` operator returns as soon as it finds a mismatch, so an attacker measuring response time could learn how many characters of their forged signature were correct. `hmac.compare_digest()` takes constant time regardless of where the difference is, preventing this timing attack.

**Enforced by:** Using `hmac.compare_digest(expected_sig, actual_sig)` in `check_token()` for the signature comparison.

**G2: Atomic "first click wins"**  
The first click must always win, even if two requests arrive at exactly the same moment. This is enforced by a single UPDATE with a WHERE clause that includes `status = 'manager_review'`. The database serializes concurrent updates, and only the first one finds a row matching that condition. The row count tells us if we were first.

**Enforced by:** One UPDATE statement: `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`. Check `cursor.rowcount`: 1 means first, 0 means not first.

**G3: No key leakage**  
The secret key never appears in logs, printed output, or committed to version control. `links.py` receives the key as a parameter; `approvals.py` manages it and ensures `data/approval.key` is in `.gitignore`.

**Enforced by:** `links.py` only receives the key as bytes, uses it for computation, and never prints or logs it. The key file is managed by `approvals.py` and already listed in `.gitignore`.

## What We Will Not Do

- Change any file other than `links.py`
- Add CLI commands or web routes (those are given in `approvals.py` and `approval_pages.py`)
- Store or cache the key (that's `approvals.py`'s responsibility)
- Validate that the claim exists in the database in `check_token()` (the caller, `approvals.py`, checks the stored expiry)
- Add extra tests to `tests/test_module5.py` (it's locked; any extra tests go in a new file)
