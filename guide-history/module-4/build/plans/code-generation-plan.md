# Code Generation Plan: Module 4

## Steps

- [x] **Step 1:** Parse the claim's expense_date string to a `datetime.date` object for comparison with `today`.

- [x] **Step 2:** Build the duplicate detection set from `earlier_claims`. For each earlier claim, normalize the vendor (uppercase and collapse whitespace), parse the expense_date to a date object, and add the `(normalized_vendor, date)` tuple to a set.

- [x] **Step 3:** Normalize the current claim's vendor the same way (uppercase, collapse whitespace).

- [x] **Step 4:** Check FIN-001 (meal limit). Get the limit from `rules["meal_limit"]` using the claim's grade as the key. If the grade is not in the dict (empty string or unknown grade), the check fails. Otherwise, compare `claim["amount"]` ≤ limit. Record the check with rule_id "FIN-001", name "Meal limit for grade", what was compared (amount, grade, limit), and whether it passed.

- [x] **Step 5:** Check FIN-003 (deadline). Calculate the age in days: `(today - expense_date).days`. The check passes if age ≤ `rules["max_age_days"]` (30). Record the check with rule_id "FIN-003", name "Expense within deadline", what was compared (expense date, today, age in days, max age), and whether it passed.

- [x] **Step 6:** Check FIN-008 (duplicate). Test if `(normalized_vendor, expense_date)` is in the duplicate set. The check fails (is a duplicate) if it's in the set. Record the check with rule_id "FIN-008", name "No duplicate claim", what was compared (vendor, date, whether found in earlier claims), and whether it passed.

- [x] **Step 7:** Decide the outcome. If the duplicate check failed, return "refused" with decided_by "FIN-008". Else if the deadline check failed, return "refused" with decided_by "FIN-003". Else if all three checks passed, return "approved" with decided_by "AUTO-001". Otherwise (meal limit failed or didn't clearly pass), return "manager_review" with decided_by "".

- [x] **Step 8:** Return the decision dict with keys "decision", "decided_by", and "checks" (the list of three check dicts).

- [x] **Step 9:** Run `uv run pytest tests/test_module4.py` and confirm all 11 tests pass.

- [x] **Step 10:** Run `uv run pytest` and confirm all tests from earlier modules still pass.

- [x] **Step 11:** Run the end-to-end test: `uv run ask.py --receipt receipts/RC-14.png --as E012`, then `uv run ask.py "Yes, file it" --as E012`, and confirm the output says "Approved automatically (AUTO-001)".

- [x] **Step 12:** Run `uv run check.py` and confirm every line passes (linter, formatter, type checker).
