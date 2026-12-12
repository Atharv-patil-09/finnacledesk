# Execution Plan - Module 1

## Files to Change

### 1. `gemini_client.py`
**What changes:** Fill in the body of `call_gemini(message_text, system_instruction)`.

**Current state:** The function raises `NotImplementedError`. The imports, `MODEL_NAME`, `GeminiAPIError` class, and `@traceable` decorator are all given and working.

**What we'll add:**
- A retry decorator from tenacity (stop after 3 attempts, exponential backoff)
- A helper function decorated with `@retry` that calls Gemini's API
- Timing logic to measure the duration including retries
- Token extraction from the response's `usage_metadata`
- Error handling that raises `GeminiAPIError` after retries are exhausted

**Order:** This is the only file that changes, so this is the only step.

---

## Tests to Run

### Unit tests (locked)
Run `uv run pytest tests/test_module1.py` after implementation. All 6 non-live tests must pass:
- `test_it_returns_the_answer`
- `test_it_returns_the_real_token_counts`
- `test_it_sends_the_question_and_the_instruction`
- `test_it_reports_how_long_the_call_took`
- `test_a_failure_is_retried`
- `test_it_gives_up_after_three_attempts`

The 7th test (`test_live_gemini_answers`) is marked `@pytest.mark.live` and will be skipped unless `RUN_LIVE=1` is set.

### Integration check
Run `uv run ask.py "What is FinnacleDesk?" --as E012` to verify:
- A reply is returned from the real Gemini API
- The usage section shows real token counts (input_tokens, output_tokens, total_tokens) all greater than 0

### Full system check
Run `uv run check.py` to verify all 7 checks pass:
- Environment settings
- Chat page (GET /)
- Employees endpoint (GET /api/employees)
- Chat endpoint (POST /api/chat)
- Gemini API
- LangSmith tracing
- Handler function

---

## What We Will Not Do

1. **No changes to given files:** `handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, and `tests/test_module1.py` stay as they are.

2. **No conversation history handling:** Module 1 sends only the current message. Multi-turn conversations are for a later module.

3. **No image handling:** The handler already rejects images politely. `call_gemini()` only handles text.

4. **No custom logging:** The existing logger in `gemini_client.py` is sufficient. We won't add extra log statements.

5. **No .env changes:** The API key is already set up. We only read it, never modify or add to `.env`.

6. **No model switching:** We use the given `MODEL_NAME = "gemini-3.5-flash-lite"`. No configuration or fallback to other models.

7. **No LangSmith changes:** The `@traceable` decorator is already configured. We just return the dict in the right format; LangSmith does the rest.

8. **No extra test files:** The locked tests cover everything. We won't add our own tests (though students could if they wanted practice).
