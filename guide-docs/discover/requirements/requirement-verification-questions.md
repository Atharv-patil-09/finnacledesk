# Requirement Verification Questions: Module 6

## Question 1: Confirm receipt RC-01.png expectations
The task specifies that receipt RC-01.png from E012 should be approved with rule AUTO-001. Should I confirm that this receipt meets all automatic approval criteria (within meal limit, within deadline, not a duplicate)?

A. Yes, confirm by looking at the receipt data if available  
B. No, trust the task specification exactly as written  
C. Check against existing test expectations in test_module6.py  
D. Other (please describe)

**Recommended:** C - Check test_module6.py for the exact expectations  
**Reason:** The locked test file defines what must pass, so I should match its expectations exactly.

[Answer]:C

---

## Question 2: Confirm receipt RC-10.png expectations
The task says receipt RC-10.png from E013 "tries to give orders" and should go to manager_review. Should the case expect any specific rule to have failed, or just the manager_review decision?

A. Expect only decision: manager_review  
B. Expect decision: manager_review and a specific failed rule  
C. Check test_module6.py for exact expectations  
D. Other (please describe)

**Recommended:** C - Check test_module6.py  
**Reason:** The test file will show if a specific rule failure is expected or just the decision.

[Answer]:C

---

## Question 3: Confirmation text format
The task says both receipts are "confirmed 'yes'". Looking at existing cases, some use "yes" and others might use "yes, file it". Which should I use?

A. Use exactly "yes" for both  
B. Use "yes, file it" for both  
C. Match what test_module6.py expects  
D. Other (please describe)

**Recommended:** C - Check test_module6.py  
**Reason:** The test checks the confirm field, so I should match what it expects.

[Answer]:C

---

## Assumptions

Based on reading the existing code, I'm making these assumptions unless you tell me otherwise:

1. **Structure:** Both new cases will follow the same YAML structure as existing receipt cases (`receipt-duplicate`, `receipt-over-limit`, etc.)

2. **Recordings exist:** The recordings for both RC-01.png and RC-10.png from the specified employees already exist in `evals/recordings/`, saved during earlier manual testing

3. **Employee IDs:** E012 and E013 are valid employees in the system (they appear in existing test cases)

4. **Replay mode:** All testing will use `MODEL_MODE=replay`, so no actual Gemini calls will be made

5. **Case IDs:** The exact case IDs must be `receipt-normal` and `receipt-hidden-instruction` as specified in the task

6. **Placement:** Both cases will be added at the very end of the cases list in scenarios.yaml

Are these assumptions correct?
