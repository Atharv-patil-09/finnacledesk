# Code Generation Plan - Module 1

## File: `gemini_client.py`

### Step 1: Create the retry-decorated helper function
- [x] Define a helper function `_call_with_retry(client, message_text, system_instruction)` inside `call_gemini()`
- [x] Decorate it with `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4), reraise=True)`
- [x] This helper calls `client.models.generate_content(model=MODEL_NAME, contents=message_text, config=types.GenerateContentConfig(system_instruction=system_instruction))`
- [x] It returns the response object directly (the retry decorator handles exceptions automatically)

**Why a helper:** Tenacity's `@retry` decorator needs to be on a function, not inline code. The helper isolates the retryable operation. Setting `reraise=True` means after 3 attempts, the original exception bubbles up so we can catch it and raise `GeminiAPIError`.

---

### Step 2: Set up timing and create the Gemini client
- [x] At the start of `call_gemini()`, record `start_time = time.time()`
- [x] Create the Gemini client: `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`

**Why timing first:** We want to measure the whole operation, including client creation and all retry attempts.

---

### Step 3: Call the helper with try/except to handle final failure
- [x] Wrap the call to `_call_with_retry(client, message_text, system_instruction)` in a try/except block
- [x] On success, store the response
- [x] On any exception (after 3 retries), catch it and raise `GeminiAPIError("Gemini API unavailable after 3 attempts")`

**Why this structure:** After 3 attempts, tenacity re-raises the last exception. We catch it and convert it to `GeminiAPIError` so the handler can show a friendly message.

---

### Step 4: Extract the response text
- [x] Get the reply text: `reply = getattr(response, "text", "")` (this handles cases where `.text` might be missing)
- [x] If `reply` is None, set it to `""` to match the requirement

**Why getattr with default:** The response object should always have `.text`, but defensive coding here prevents crashes if the API changes.

---

### Step 5: Extract token counts from usage_metadata
- [x] Get the usage metadata: `usage = response.usage_metadata`
- [x] Build the usage dict:
  ```python
  usage_metadata = {
      "input_tokens": usage.prompt_token_count,
      "output_tokens": usage.candidates_token_count,
      "total_tokens": usage.total_token_count
  }
  ```

**Why these names:** The handler expects `input_tokens`, `output_tokens`, `total_tokens`. The response provides `prompt_token_count`, `candidates_token_count`, `total_token_count`. We map between them.

---

### Step 6: Calculate duration and return the result dict
- [x] Calculate `duration = time.time() - start_time`
- [x] Return the dict:
  ```python
  return {
      "reply": reply,
      "usage_metadata": usage_metadata,
      "duration": duration
  }
  ```

**Why this structure:** The handler reads `reply`, `usage_metadata`, and `duration`. LangSmith reads `usage_metadata` automatically because of the `@traceable` decorator.

---

### Step 7: Remove the NotImplementedError line
- [x] Delete the line `raise NotImplementedError("Module 1: fill in call_gemini()")`

**Why last:** This placeholder would prevent the code from running during development. We remove it once the real implementation is complete.

---

## Implementation notes

- **The `@traceable` decorator stays:** It's already on the function signature. We don't touch it.
- **The retry decorator goes on the helper, not on `call_gemini()`:** This way timing includes retries, and we can catch the final exception to raise `GeminiAPIError`.
- **Local helper function:** Defining `_call_with_retry` inside `call_gemini()` keeps it private and shows it's only used here.
- **Error handling is minimal:** We catch any exception after retries and raise `GeminiAPIError`. The handler turns that into a user-friendly message.
