# Module 2: Requirements — RAG over the handbook

## Goal
FinnacleDesk answers Finance questions using the company handbook instead of Gemini's training data. The desk finds relevant handbook rules using semantic search (embeddings), gives them to Gemini as context, and shows as sources only the rule IDs that the search actually found. This prevents hallucinated rule IDs (like FIN-099) from appearing as citations.

## Functional Requirements

### FR1: Parse handbook into rules
`split_into_rules()` splits the cleaned handbook text into 12 passages, one per rule, using the given `RULE_ID_PATTERN` which matches headings like `### **FIN-001 Meals**`. Each passage has:
- `rule_id`: the ID from group 1 of the pattern (e.g., "FIN-001")
- `title`: the title from group 2 (e.g., "Meals")
- `text`: the content from the end of the heading to the start of the next heading (or end of document), with leading/trailing whitespace trimmed
- `full_content`: formatted as `"{rule_id} {title}\n\n{text}"` for embedding

**Test:** `test_the_handbook_splits_into_its_12_rules()` and `test_each_rule_has_its_id_title_and_text()` verify that all 12 rules are found, each has the correct structure, and rule text doesn't bleed into the next rule.

### FR2: Search by semantic similarity
`search()` takes a question and returns the TOP_K (5) most relevant passages, ordered by relevance (best first). It:
1. Converts the question to a vector using `embed_question()` (Gemini embeddings with RETRIEVAL_QUERY task type)
2. Queries the collection using `open_collection()` (ChromaDB with cosine distance)
3. Calculates each passage's score as `1.0 - distance`, clamped to [0.0, 1.0]
4. Returns passages as dicts with `rule_id`, `title`, `text`, `source`, and `score`

**Test:** `test_the_closest_rule_comes_first()` and `test_passages_are_best_first_with_all_their_fields()` verify correct ordering, score calculation, and field presence.

### FR3: Filter citations to real rule IDs
`found_rule_ids()` takes Gemini's reply and the passages the search found, and returns only the rule IDs that appear in both: IDs the reply mentions that the search actually found, in the order the reply first mentions them (left to right), deduplicated.

**Test:** `test_only_rule_ids_the_search_found_are_kept()` and `test_a_made_up_rule_is_never_shown_as_a_source()` verify that made-up IDs (FIN-099) are never returned, and only valid IDs appear in citations.

## Guardrails

### G1: No rule text spillage
A rule's text must stop at the next heading. If FIN-001 is followed by FIN-003, FIN-001's text cannot contain FIN-003's content.

**How enforced:** `split_into_rules()` uses regex `finditer()` to get all heading positions, then slices text between consecutive positions. The test `test_each_rule_has_its_id_title_and_text()` checks that FIN-001's text doesn't contain "FIN-003".

### G2: No hallucinated citations
A rule ID that the search didn't find must never appear in the citations list, even if Gemini mentions it.

**How enforced:** `found_rule_ids()` builds a set of `passage["rule_id"]` values and only returns IDs present in that set. The test `test_a_made_up_rule_is_never_shown_as_a_source()` verifies FIN-099 (made-up) doesn't appear in citations even when Gemini mentions it.

### G3: Scores stay in valid range
Search scores must be between 0.0 and 1.0, even if ChromaDB returns unexpected distances.

**How enforced:** `search()` clamps the score calculation using `max(0.0, min(1.0, 1.0 - distance))`. The test `test_passages_are_best_first_with_all_their_fields()` checks all scores are in [0.0, 1.0].

## Success criteria (from module prompt)

1. `uv run pytest tests/test_module2.py` passes all tests (live test skipped without RUN_LIVE=1)
2. `uv run build_index.py` ends with "Rules indexed: 12"
3. `uv run ask.py "What is my meal limit?" --as E012` cites FIN-001, with only real rule IDs in citations
4. `uv run ask.py "What does rule FIN-099 say?" --as E012` shows no citation for FIN-099
5. `uv run check.py` passes every line
