# Requirements: Module 4 — Claim Decision Logic

## Goal

Implement `decide_claim()` in `claim_rules.py` to evaluate expense claims using three business rules in plain Python code. The function decides whether a confirmed claim should be approved, refused, or sent to a manager, ensuring that decisions cannot be manipulated by text on receipts (a model can be fooled, but code that checks facts cannot).

## Functional Requirements

### FR-1: Check meal limit by grade (FIN-001)
The function checks the claim amount against the meal limit for the employee's grade from the rule card. A claim at or under the limit passes (₹2,500 passes for grade 3). A claim over the limit fails. If the grade is empty or not in the rule card, the check fails (no known limit means we cannot approve automatically).

**How tested:** `test_exactly_at_the_meal_limit_passes`, `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval`, `test_the_limit_depends_on_the_grade`, `test_no_known_limit_for_the_grade_goes_to_the_manager`.

### FR-2: Check the 30-day deadline (FIN-003)
The function checks that the expense date is at most 30 days before today. 30 days passes, 31 days fails. Dates are compared as `datetime.date` objects, never as text. The claim's `expense_date` string (YYYY-MM-DD) is parsed to a date and compared with `today`.

**How tested:** `test_thirty_days_old_passes`, `test_thirty_one_days_old_is_refused_by_fin_003`.

### FR-3: Detect duplicates (FIN-008)
The function refuses a claim if an earlier claim from the same employee has the same vendor and expense date. Vendor names match ignoring capitals and extra spaces: "Cafe  Aroma" matches "CAFE AROMA". The function builds a set of (normalized_vendor, date) pairs once from `earlier_claims`, then checks the current claim with one lookup.

**How tested:** `test_a_duplicate_is_refused_by_fin_008`, `test_same_vendor_on_another_day_is_not_a_duplicate`.

### FR-4: Decide the outcome
The function returns a decision and the rule that decided:
- **"refused"** with `decided_by` "FIN-008" if duplicate, else "FIN-003" if past deadline (the first refusal wins)
- **"approved"** with `decided_by` "AUTO-001" only if all three checks pass
- **"manager_review"** with `decided_by` "" for anything else (over limit, no known limit, or any unclear case)

Anything not clearly fine goes to a person, never to automatic approval.

**How tested:** `test_a_claim_that_passes_all_three_rules_is_approved`, `test_a_duplicate_wins_over_the_deadline`.

### FR-5: Record all checks
The function returns a `checks` list with one entry per rule, each recording `rule_id`, `name`, what was compared (`checked`), and whether it passed. All three checks run and are recorded even if one fails, giving a complete view of the claim.

**How tested:** `test_each_check_says_what_was_compared`.

## Guardrails

**G-1: Pure function, no external dependencies**  
`decide_claim()` makes no AI calls, reads no files, queries no database, and reads no clock. Everything it needs arrives as arguments. This makes the function impossible to fool with text on a receipt and easy to test. The rule card, the employee's grade, earlier claims, and today's date are gathered by `claim_decision.py` (given) and passed in.  
*Enforced by:* The function signature accepts only `claim`, `rules`, `earlier_claims`, and `today`. No imports of file, database, or AI libraries inside the function.

**G-2: Conservative approval**  
The function approves only when all three rules clearly pass. A claim over the limit, a grade with no limit, or any unexpected condition goes to manager review, never to approval. A refusal (duplicate or deadline) always stands.  
*Enforced by:* The logic checks for explicit pass conditions (grade in rule card, amount ≤ limit, date within 30 days, not a duplicate). Anything else returns "manager_review".

**G-3: Efficient duplicate detection**  
Duplicate checking uses a set built once from `earlier_claims`, not a loop for each claim. With 100 earlier claims, checking one claim is O(1), not O(100).  
*Enforced by:* Build the set outside the duplicate check logic, then use `in` to test membership.
