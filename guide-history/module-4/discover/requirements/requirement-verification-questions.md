# Requirements Verification Questions: Module 4

## Question 1: Order of rule checking
When a claim fails multiple rules (for example, it's both a duplicate and past the deadline), which rule should `decided_by` report?

**A.** The first rule that fails (duplicate wins over deadline)  
**B.** The most serious failure (deadline wins over duplicate)  
**C.** Both rules in the decided_by field  
**D.** Other (please describe)

**Recommended: A** — The docstring says "a duplicate wins over the deadline," and the test `test_a_duplicate_wins_over_the_deadline` confirms this. Checking in order (FIN-001, FIN-003, FIN-008) and stopping at the first refusal makes the logic straightforward.

[Answer]:A

---

## Question 2: Vendor normalization for duplicate detection
When comparing vendor names (for example "Cafe  Aroma" and "CAFE AROMA"), how much normalization should we do?

**A.** Convert to uppercase and collapse all whitespace to single spaces  
**B.** Convert to lowercase and collapse whitespace  
**C.** Remove all spaces and punctuation, then compare  
**D.** Other (please describe)

**Recommended: A** — The docstring says "ignoring capitals and extra spaces," and the test shows "Cafe  Aroma " (with trailing space and double space) matching "CAFE AROMA". Uppercase and collapsing spaces is the simplest approach that passes the test.

[Answer]:A

---

## Question 3: Date parsing from earlier_claims
The earlier_claims list contains expense_date as a string (YYYY-MM-DD). Should we parse these once when building the duplicate set, or parse them on every comparison?

**A.** Parse once when building the set (the expense_date in the set is a date object)  
**B.** Keep them as strings in the set, parse the current claim's date to string for comparison  
**C.** Parse on every comparison  
**D.** Other (please describe)

**Recommended: A** — The rules say "compare dates as dates (datetime.date), never as text." Parsing once when building the set is more efficient and ensures we're comparing date objects, not strings that might have formatting differences.

[Answer]:A

---

## Question 4: What to record in check["checked"]
Each check must record what was compared. How detailed should this be?

**A.** Just the values: "2600 against 2500"  
**B.** Values with context: "₹2,600 against the grade 3 limit of ₹2,500"  
**C.** Values with units but no currency symbol: "2600 INR against limit 2500 INR"  
**D.** Other (please describe)

**Recommended: B** — The test `test_each_check_says_what_was_compared` only requires that `check["checked"]` is not empty and is a string. Including context (the grade, what limit applies, the rule) makes the check useful for someone reading the decision later. We don't need to format rupees exactly, but showing what was compared clearly is helpful.

[Answer]:B

---

## Assumptions

1. **Empty grade is not in the rule card:** When `claim["grade"]` is an empty string or not in the rules["meal_limit"] dict, we send the claim to manager review. The test `test_no_known_limit_for_the_grade_goes_to_the_manager` confirms this.

2. **The duplicate set uses (normalized_vendor, date) tuples:** We build a set of `(normalized_vendor, expense_date_as_date_object)` from earlier_claims once, then check if the current claim's `(normalized_vendor, expense_date)` is in that set. This makes each duplicate check O(1) instead of looping through all earlier claims.

3. **All three checks always run and are recorded:** Even if FIN-001 fails, we still run FIN-003 and FIN-008 and record all three in the checks list. This gives a complete picture of the claim. The decision and decided_by depend on which checks passed.

4. **Expense dates in earlier_claims are always valid YYYY-MM-DD strings:** The given code and test data show dates in this format. We'll parse them with `date.fromisoformat()`.

5. **The claim's expense_date arrives as a string:** The docstring says "expense_date (YYYY-MM-DD)", and the test passes strings like "2026-12-07". We parse it to compare with today.
