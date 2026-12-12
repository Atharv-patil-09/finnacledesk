# Module 2: Code Generation Plan

# Module 2: Code Generation Plan

## Step 1: Implement `split_into_rules()` in `build_index.py`
- [x] Find all rule headings using `RULE_ID_PATTERN.finditer(text)`
- [x] Store matches as a list to access positions
- [x] Loop through matches, extracting for each:
  - `rule_id` from match group 1
  - `title` from match group 2
  - Start position: `match.end()` (after the heading line)
  - End position: next match's `.start()`, or `len(text)` for the last rule
- [x] Extract `text` by slicing `text[start_pos:end_pos].strip()`
- [x] Build `full_content` as `f"{rule_id} {title}\n\n{text}"`
- [x] Append dict with all four fields to results list
- [x] Return the list

## Step 2: Implement `search()` in `handbook_search.py`
- [x] Call `embed_question(question)` to get the query vector
- [x] Call `open_collection()` to get the ChromaDB collection
- [x] Query collection: `collection.query(query_embeddings=[embedding], n_results=TOP_K)`
- [x] Extract from results: `distances[0]`, `ids[0]`, `metadatas[0]`
- [x] Build results list by iterating through indices 0 to len(ids[0])-1:
  - Get distance, metadata for index i
  - Calculate score: `max(0.0, min(1.0, 1.0 - distance))`
  - Build dict with `rule_id`, `title`, `text`, `source` from metadata, plus `score`
- [x] Return the list (already best-first from ChromaDB)

## Step 3: Implement `found_rule_ids()` in `handbook_search.py`
- [x] Build set of found IDs: `found_ids = {p["rule_id"] for p in passages}`
- [x] Find all IDs in reply: `mentioned_ids = RULE_ID.findall(reply)`
- [x] Filter and deduplicate:
  - Create empty result list and seen set
  - For each ID in mentioned_ids:
    - If ID in found_ids and ID not in seen:
      - Append to result list
      - Add to seen set
- [x] Return the result list

## Step 4: Run unit tests
- [x] Execute `uv run pytest tests/test_module2.py`
- [x] Verify all tests pass (live test skipped)
- [x] Fix any failures before proceeding

## Step 5: Build the index
- [x] Execute `uv run build_index.py`
- [x] Verify output ends with "Rules indexed: 12"

## Step 6: Test end-to-end with real queries
- [x] Run `uv run ask.py "What is my meal limit?" --as E012`
- [x] Verify FIN-001 appears in citations
- [x] Run `uv run ask.py "What does rule FIN-099 say?" --as E012`
- [x] Verify no citation for FIN-099 (made-up ID)

## Step 7: Run code quality checks
- [x] Execute `uv run check.py`
- [x] Verify all checks pass

## Step 8: Write test report
- [x] Document test results with quoted output
- [x] Verify all success criteria met
