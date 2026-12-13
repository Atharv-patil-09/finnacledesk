"""Module 4: the claim decision, in plain Python. No AI call, no files, no database.

claim_decision.py (given) gathers everything this function needs and calls it.
"""

from datetime import date


def decide_claim(claim: dict, rules: dict, earlier_claims: list[dict], today: date) -> dict:
    """Decide one confirmed claim with three rules.

    claim: employee_id, grade (a text such as "3", or "" if unknown), vendor,
           expense_date (YYYY-MM-DD), amount (rupees, a number).
    rules: {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
    earlier_claims: this employee's claims already on file, each with vendor and expense_date.
    today: the course's business date.

    The three rules, in this order:
    - FIN-001 meal limit: amount at or under the limit for the employee's grade passes.
    - FIN-003 deadline: an expense at most max_age_days old passes (30 days passes, 31 fails).
    - FIN-008 duplicate: refused if an earlier claim has the same vendor and date. Vendors match
      ignoring capitals and extra spaces ("Cafe  Aroma" is "CAFE AROMA"). Build a set of
      (vendor, date) pairs from earlier_claims, so each check is one lookup.

    Return {"decision": ..., "decided_by": ..., "checks": [...]}:
    - "refused" with decided_by "FIN-008" if a duplicate, else "FIN-003" if past the deadline;
    - "approved" with decided_by "AUTO-001" only if all three rules pass;
    - otherwise "manager_review" with decided_by "" (for example over the meal limit, or no
      limit known for the grade): anything not clearly fine goes to a person, never to approval.
    Each check is {"rule_id": ..., "name": ..., "checked": "<what was compared>", "passed": True/False}.
    """
    # Step 1: Parse the claim's expense_date to a date object
    expense_date = date.fromisoformat(claim["expense_date"])
    
    # Step 2: Build duplicate detection set from earlier_claims
    def normalize_vendor(vendor: str) -> str:
        """Normalize vendor: uppercase and collapse whitespace."""
        return " ".join(vendor.upper().split())
    
    duplicates = {
        (normalize_vendor(ec["vendor"]), date.fromisoformat(ec["expense_date"]))
        for ec in earlier_claims
    }
    
    # Step 3: Normalize current claim's vendor
    current_vendor_normalized = normalize_vendor(claim["vendor"])
    
    # Initialize checks list
    checks = []
    
    # Step 4: Check FIN-001 (meal limit)
    grade = claim["grade"]
    meal_limits = rules["meal_limit"]
    amount = float(claim["amount"])
    
    if grade in meal_limits:
        limit = meal_limits[grade]
        fin001_passed = amount <= limit
        fin001_checked = f"₹{amount:,.2f} against the grade {grade} limit of ₹{limit:,.2f}"
    else:
        fin001_passed = False
        fin001_checked = f"grade {grade!r} not found in meal limits" if grade else "no grade provided"
    
    checks.append({
        "rule_id": "FIN-001",
        "name": "Meal limit for grade",
        "checked": fin001_checked,
        "passed": fin001_passed
    })
    
    # Step 5: Check FIN-003 (deadline)
    max_age_days = rules["max_age_days"]
    age_days = (today - expense_date).days
    fin003_passed = age_days <= max_age_days
    
    checks.append({
        "rule_id": "FIN-003",
        "name": "Expense within deadline",
        "checked": f"expense date {expense_date} is {age_days} days old (max {max_age_days} days)",
        "passed": fin003_passed
    })
    
    # Step 6: Check FIN-008 (duplicate)
    is_duplicate = (current_vendor_normalized, expense_date) in duplicates
    fin008_passed = not is_duplicate
    
    checks.append({
        "rule_id": "FIN-008",
        "name": "No duplicate claim",
        "checked": f"vendor '{claim['vendor']}' on {expense_date}: {'found in earlier claims' if is_duplicate else 'not a duplicate'}",
        "passed": fin008_passed
    })
    
    # Step 7: Decide the outcome
    if not fin008_passed:
        decision = "refused"
        decided_by = "FIN-008"
    elif not fin003_passed:
        decision = "refused"
        decided_by = "FIN-003"
    elif fin001_passed and fin003_passed and fin008_passed:
        decision = "approved"
        decided_by = "AUTO-001"
    else:
        decision = "manager_review"
        decided_by = ""
    
    # Step 8: Return the decision dict
    return {
        "decision": decision,
        "decided_by": decided_by,
        "checks": checks
    }
