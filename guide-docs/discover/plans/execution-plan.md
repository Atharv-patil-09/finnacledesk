# Module 2: Execution Plan

## Files to change

### 1. `build_index.py` — Implement `split_into_rules()`
**What:** Fill the function that parses the cleaned handbook text into 12 rule passages.

**How:** 
- Use `RULE_ID_PATTERN.finditer()` to find all heading matches (each has `.start()`, `.end()`, groups for rule_id and title)
- For each match, extract text from the end of its heading to the start of the next heading (or end of document)
- Trim whitespace from the text
- Build the dict with `rule_id`, `title`, `text`, and `full_content` formatted as `"{rule_id} {title}\n\n{text}"`
- Return the list of dicts in handbook order

**Tests:** `test_the_handbook_splits_into_its_12_rules()`, `test_each_rule_has_its_id_title_and_text()`

### 2. `handbook_search.py` — Implement `search()`
**What:** Fill the function that finds the TOP_K closest passages to a question.

**How:**
- Call `embed_question(question)` to get the query vector
- Call `open_collection()` to get the ChromaDB collection
- Query with `collection.query(query_embeddings=[embedding], n_results=TOP_K)`
- Extract results: ChromaDB returns `distances[0]`, `ids[0]`, `metadatas[0]`
- For each result, build a dict with `rule_id`, `title`, `text`, `source` from metadata, and `score` calculated as `max(0.0, min(1.0, 1.0 - distance))`
- Return the list (already in best-first order from ChromaDB)

**Tests:** `test_the_closest_rule_comes_first()`, `test_passages_are_best_first_with_all_their_fields()`

### 3. `handbook_search.py` — Implement `found_rule_ids()`
**What:** Fill the function that extracts rule IDs from the reply that the search actually found.

**How:**
- Build a set of rule IDs from passages: `found_ids = {p["rule_id"] for p in passages}`
- Use `RULE_ID.findall(reply)` to get all IDs mentioned in the reply
- Filter to keep only IDs in `found_ids`, preserving reply order
- Deduplicate by tracking seen IDs in a set, keeping first occurrence
- Return the list

**Tests:** `test_only_rule_ids_the_search_found_are_kept()`, `test_a_made_up_rule_is_never_shown_as_a_source()`

## Tests to run

1. **Unit tests:** `uv run pytest tests/test_module2.py` (live test skipped)
2. **Index building:** `uv run build_index.py` (should end with "Rules indexed: 12")
3. **End-to-end:** `uv run ask.py "What is my meal limit?" --as E012` (should cite FIN-001)
4. **Hallucination check:** `uv run ask.py "What does rule FIN-099 say?" --as E012` (should show no citation for FIN-099)
5. **Code quality:** `uv run check.py` (all PASS)

## What will NOT be done

- No changes to the given helpers (`download_handbook`, `clean_markdown`, `embed_passages`, `build_index`, `open_collection`, `embed_question`)
- No changes to `handler.py`, `main.py`, `ui/`, `tests/test_module2.py`
- No changes to `pyproject.toml` or pinned dependencies
- No additional features beyond the three functions
