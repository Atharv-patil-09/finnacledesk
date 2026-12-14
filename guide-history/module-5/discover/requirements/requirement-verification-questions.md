# Requirement Verification Questions: Module 5

## Question 1: Token expiry boundary
When checking if a token is expired, should a token that expires at exactly `now` (expiry == now) be considered expired or still valid?

**Options:**
A. Expired (the boundary second counts as expired)  
B. Valid (only strictly past the expiry is expired)  
C. Either is fine as long as it's consistent  
D. Other (please describe)

**Recommended:** A - The test `test_an_expired_link_is_refused()` checks both `NOW - 1` (clearly expired) and `NOW` itself, expecting both to return "expired", so the boundary second should count as expired.

[Answer]:A

---

## Question 2: Invalid token handling for claim_id and decision
When `check_token()` returns "invalid", should it return empty strings for `claim_id` and `decision`, or should it try to parse and return whatever values it found (even if the signature failed)?

**Options:**
A. Always return empty strings ("", "") for invalid tokens  
B. Return parsed values if the structure was valid, even with a bad signature  
C. Return empty strings for malformed tokens, parsed values for bad signatures  
D. Other (please describe)

**Recommended:** A - The test and docstring clearly state "For 'invalid', return '' for claim_id and decision", and the test checks this behavior directly.

[Answer]:A

---

## Question 3: Expired token data
When `check_token()` returns "expired", should it return the parsed `claim_id` and `decision` from the token, or empty strings?

**Options:**
A. Return the parsed claim_id and decision  
B. Return empty strings  
C. Either is fine  
D. Other (please describe)

**Recommended:** A - The test `test_an_expired_link_is_refused()` expects the tuple to include the parsed claim_id and decision: `("expired", "EXP-0035", "reject")`, not empty strings.

[Answer]:A

---

## Question 4: Claim ID validation
Should `check_token()` validate that the claim_id matches the pattern `EXP-\d+`, or just that the token has four dot-separated parts?

**Options:**
A. Validate the claim_id pattern strictly (EXP- followed by digits)  
B. Accept any non-empty string as a claim_id  
C. Only validate structure (four parts), not claim_id content  
D. Other (please describe)

**Recommended:** A - The docstring says "claim IDs look like EXP-0035" and the test pattern validates this, so we should enforce it.

[Answer]:A

---

## Question 5: Decision validation
Should `check_token()` validate that the decision is exactly "approve" or "reject", or accept any string?

**Options:**
A. Validate strictly: only "approve" or "reject"  
B. Accept any non-empty string  
C. Accept anything, even empty  
D. Other (please describe)

**Recommended:** A - The docstring states "the decision is approve or reject" as a requirement for valid form, so we should enforce this.

[Answer]:A

---

## Question 6: Database state check in record_decision
Should `record_decision()` check if the claim_id exists in the database before attempting the UPDATE, or just let the UPDATE return 0 rows changed if it doesn't exist?

**Options:**
A. Check existence first, raise an error if not found  
B. Just do the UPDATE; 0 rows changed means not found or already decided  
C. Check existence first but don't raise an error, just return False  
D. Other (please describe)

**Recommended:** B - The test `test_a_claim_that_is_not_waiting_is_never_changed()` shows the function returns False for any status other than 'manager_review'. A non-existent claim would also return False (0 rows changed), which is the correct behavior: nothing to update means "not first".

[Answer]:B

---

## Assumptions

Based on the given files and tests, I am making these assumptions:

1. **Token structure is strict:** Four parts separated by dots, no more, no less. Each part has specific format requirements.

2. **Signature is lowercase hex:** The `sign()` function should return 64 lowercase hexadecimal characters (from `hashlib.hexdigest()` or similar).

3. **Payload encoding:** The signature is computed over the UTF-8 bytes of the string "claim_id.decision.expiry" (the first three parts joined with dots).

4. **No validation beyond form and signature in check_token():** The function checks the token's internal validity (form, signature, expiry) but doesn't check if the claim exists in the database or if the stored expiry matches - `approvals.py` does that additional check.

5. **Thread safety through SQL:** The "first click wins" guarantee comes entirely from the WHERE clause in the UPDATE statement, not from application-level locking.

6. **No exceptions in record_decision():** The function returns a boolean, not raises exceptions. Any database errors would propagate from the sqlite3 module, but the function itself just returns True or False based on row count.

If any of these assumptions are incorrect or if you want different behavior, please let me know in your answers above.
