# Requirement Verification Questions - Module 1

## Question 1: Error handling scope
When a Gemini call fails (network issue, rate limit, server error), which errors should trigger a retry?

**Options:**
- A. Only HTTP 503 (service overloaded) errors
- B. All RuntimeError exceptions from the Gemini client
- C. Any exception raised by generate_content() ✓ (Recommended)
- D. Other (please describe)

**Why C:** The tests show RuntimeError for overload scenarios, but real-world failures (network timeouts, temporary API issues) can raise other exceptions. Retrying any failure makes the desk more resilient, and after 3 attempts we raise GeminiAPIError anyway.

[Answer]: C

---

## Question 2: Response text extraction
The Gemini response object has a `.text` property. What should we return if it's empty or missing?

**Options:**
- A. Raise GeminiAPIError("No response text")
- B. Return an empty string "" ✓ (Recommended)
- C. Return a default message like "I couldn't generate a response"
- D. Other (please describe)

**Why B:** The docstring says return "" if there's no text. The handler will show it to the employee as-is; wrapping it in a default message here would mix concerns.

[Answer]: B

---

## Question 3: Timing measurement
The function must return how long the call took. Should this include retry wait times?

**Options:**
- A. Yes, measure from first attempt to final success/failure ✓ (Recommended)
- B. No, measure only the successful call
- C. Measure each attempt separately and return a list
- D. Other (please describe)

**Why A:** The employee sees one "AI call" in the chat page, so the duration should reflect the whole operation, including any retries and waits. That's the real cost in time.

[Answer]: A

---

## Question 4: Retry wait behavior
Tenacity's `wait_exponential(multiplier=1, min=1, max=4)` means: wait 1 second after the first failure, then 2, then capped at 4. Is this acceptable?

**Options:**
- A. Yes, that matches the requirement ✓ (Recommended)
- B. No, start at 0.5 seconds to respond faster
- C. No, wait longer (e.g., max=10) to avoid rate limits
- D. Other (please describe)

**Why A:** The requirement says "waiting a little longer each time" with the given tenacity settings. It balances quick recovery (1s, 2s) with not hammering a struggling API (capped at 4s).

[Answer]: A

---

## Assumptions

1. **API key location:** The key is already in `.env` as `GEMINI_API_KEY`, and `load_dotenv()` has already run (it's at the top of `gemini_client.py`).

2. **Model name:** `MODEL_NAME = "gemini-3.5-flash-lite"` is correct and doesn't need verification. The tests and given code use it.

3. **LangSmith integration:** The `@traceable` decorator is already configured correctly. We just return the dict with `usage_metadata` and LangSmith reads it automatically.

4. **Response structure:** The Gemini client returns an object with `.text` and `.usage_metadata` attributes, where `usage_metadata` has `prompt_token_count`, `candidates_token_count`, and `total_token_count` as integers.

5. **No conversation history yet:** Module 1 sends only the current message. Multi-turn conversation is for a later module, so we don't need to handle history formatting here.

6. **Test compatibility:** The locked tests in `test_module1.py` use a fake client that returns `SimpleNamespace` objects. Our real code will work with both the fake (in tests) and the real Gemini client (in production) because they have the same interface.
