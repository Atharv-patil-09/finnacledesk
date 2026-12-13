# Requirements Verification Questions: Module 3a

## Question 1: Empty result for unknown employees
When an employee ID in `_meta` doesn't exist in the data (for example "E999"), what should the tool return?

A. An empty list `[]`  
B. An error message  
C. A JSON object with an error field  
D. Other (please describe)

**Recommended: A** — The test expects an empty list, which is the simplest approach: no claims found means an empty result.

[Answer]:A

---

## Question 2: CSV reading approach
How should the tool read `data/expense_claims.csv`?

A. Read it fresh on every call using Python's `csv` module  
B. Load it once at server startup and cache it in memory  
C. Use pandas to read and filter it  
D. Other (please describe)

**Recommended: A** — Read fresh each time. This is a learning module with 6 claims, so performance doesn't matter, and reading fresh means the tool sees any changes to the CSV immediately without restarting the server.

[Answer]:A

---

## Question 3: Date field format in the CSV
The CSV has `expense_date` as "2026-12-07" and `submitted_on` as "2026-12-08". Should the tool parse these or return them as strings?

A. Return them as strings exactly as they appear in the CSV (YYYY-MM-DD)  
B. Parse them into date objects then format back to YYYY-MM-DD  
C. Convert them to a different format for the model  
D. Other (please describe)

**Recommended: A** — They're already in the right format (YYYY-MM-DD), so just pass them through as strings. No parsing needed.

[Answer]:A

---

## Question 4: Amount field format
The CSV has amounts like "650" and "4200". Should these be returned as numbers or strings?

A. Return as numbers (integers or floats)  
B. Return as strings from the CSV  
C. Format with currency symbols or commas  
D. Other (please describe)

**Recommended: A** — Numbers, so the model can do calculations if needed (for example summing claims). The description will say they're in rupees.

[Answer]:A

---

## Question 5: Sorting by newest first
The test expects claims newest first. Should "newest" mean by `expense_date` or by `submitted_on`?

A. Sort by `expense_date` descending  
B. Sort by `submitted_on` descending  
C. Sort by `claim_id` descending (they're sequential)  
D. Other (please describe)

**Recommended: A** — Sort by `expense_date` (when the expense happened), because that's what an employee would naturally ask about: "my recent expenses" means recent expense dates, not recent submission dates.

[Answer]:A

---

## Assumptions

1. All rows in `expense_claims.csv` are valid (no missing or malformed data).
2. The CSV file exists at `data/expense_claims.csv` relative to the project root.
3. The tool returns all claim fields from the CSV, not a subset.
4. No logging of claim details themselves (amounts, vendors) to avoid sensitive data in logs; only log the asker ID and the count of claims returned.
