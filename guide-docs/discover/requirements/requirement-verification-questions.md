# Module 2: Requirements Verification Questions

Please answer each question below by choosing one option (A-D or Other).

## Q1: Handling malformed or partial rule headings
If the handbook has a heading that looks like a rule but doesn't match the exact pattern (e.g., "### FIN-001" without the title, or "### **FIN Meals**" without the number), what should `split_into_rules()` do?

**Options:**
- A. Skip it entirely and don't create a passage for it
- B. Try to extract what we can and create a partial passage
- C. Stop with an error since the handbook format is wrong
- D. Include it as part of the previous rule's text

**Recommended:** A
**Why:** The given `RULE_ID_PATTERN` is strict (requires both ID and title), so we should only split on headings that match it exactly. Malformed headings become part of the surrounding text.

[Answer]:A

---

## Q2: Score clamping when distance is negative or > 1
Chroma should return cosine distances between 0 and 2 (since cosine similarity is -1 to 1). If we get an unexpected value (negative distance, or distance > 2), what should the score be?

**Options:**
- A. Clamp to [0.0, 1.0]: negative distance → score 1.0, distance > 2 → score 0.0
- B. Raise an error since this indicates a problem with the index
- C. Return the raw calculation even if outside [0, 1]
- D. Log a warning and skip that passage

**Recommended:** A
**Why:** Defensive programming. Numerical edge cases shouldn't break the search. Clamping ensures the score is always meaningful (0 to 1).

[Answer]:A

---

## Q3: Finding rule IDs in the reply text
When scanning the reply for rule IDs, should we match them case-insensitively (e.g., "fin-001" counts as "FIN-001")?

**Options:**
- A. Case-sensitive only: only "FIN-001" in exact capitals counts
- B. Case-insensitive: "fin-001", "Fin-001", "FIN-001" all match
- C. Normalize to uppercase before comparing
- D. Match any pattern that looks like ID-digits

**Recommended:** A
**Why:** The handbook and Gemini both use uppercase (FIN-001, AUTO-001). The given `RULE_ID` regex is case-sensitive. Keeping it strict avoids false matches.

[Answer]:A

---

## Q4: Order of rule IDs in found_rule_ids()
When multiple rule IDs appear in the reply, in what order should they be returned?

**Options:**
- A. The order they first appear in the reply (left to right)
- B. The order of their scores (best match first)
- C. Alphabetical order (AUTO-001 before FIN-001)
- D. The order they appear in the passages list

**Recommended:** A
**Why:** The docstring says "in the order the reply first names them." This preserves the reply's narrative flow when showing citations.

[Answer]:A

---

## Q5: Empty or whitespace-only text in a rule
If a rule heading is followed immediately by another heading (so the rule's text is empty or only whitespace), what should `split_into_rules()` do?

**Options:**
- A. Include the rule with empty text (or whitespace trimmed to "")
- B. Skip that rule entirely since it has no content
- C. Raise an error since the handbook is malformed
- D. Use the title as the text

**Recommended:** A
**Why:** We should faithfully represent what's in the handbook. If a rule has no content, that's a data issue, not a code issue. Trimming whitespace keeps it clean, and downstream code (embedding, search) can handle empty text.

[Answer]:A

---

## Q6: Duplicate rule IDs in the reply
If the reply mentions the same rule ID multiple times (e.g., "FIN-001 says X. Also see FIN-001 for Y."), should it appear once or multiple times in the returned list?

**Options:**
- A. Once only (deduplicate, keeping the first mention's position)
- B. Multiple times (once per mention)
- C. Once, but at the position of the last mention
- D. Once, sorted by score

**Recommended:** A
**Why:** The citation list should show each source once. The user doesn't need to see "FIN-001" repeated. The first mention's position preserves the reply's flow.

[Answer]:A

---

## Assumptions

1. **The handbook format is stable:** All rules follow the pattern `### **RULE-ID Title**` as cleaned by `clean_markdown()`. We don't need to handle radically different formats.

2. **ChromaDB returns valid results:** The collection query will return distances, IDs, and metadatas in the expected format. We use the given `open_collection()` and don't need to validate the index structure.

3. **TOP_K is sufficient:** The constant `TOP_K = 5` gives us enough passages to cover most questions. We don't need a dynamic K based on score thresholds.

4. **Rule IDs are unique in the handbook:** Each rule ID (FIN-001, FIN-003, etc.) appears exactly once as a heading. We don't need to handle duplicate rule IDs in the source document.

5. **The reply is plain text:** Gemini returns text, not structured data. We scan it with a regex to find rule IDs, and don't need to parse markdown or other formats.

6. **Embedding and storage work correctly:** The given `embed_passages()` and `build_index()` correctly embed and store passages. We only implement `split_into_rules()`.
