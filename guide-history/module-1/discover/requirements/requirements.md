# Requirements - Module 1: The Gemini Call

## Goal
Fill in `call_gemini(message_text, system_instruction)` in `gemini_client.py` so FinnacleDesk can send employee questions to Google's Gemini AI and show the reply with accurate token counts. The function must handle temporary API failures by retrying, and must report the real cost (in tokens and time) for every call.

## Functional Requirements

### FR1: Call Gemini with the given message and system instruction
The function must create a Gemini client using the API key from `.env`, then call `client.models.generate_content()` with the model name `gemini-3.5-flash-lite`, the user's message text, and a system instruction that tells Gemini how to behave.

**Test:** The locked test `test_it_sends_the_question_and_the_instruction` checks that the call includes the model name, the message text, and the system instruction in a `GenerateContentConfig`.

---

### FR2: Return the AI's reply text
Extract the response text from Gemini's response object (`.text` property) and return it in a dict under the key `reply`. If the response has no text, return an empty string.

**Test:** `test_it_returns_the_answer` checks that the returned dict has `reply` with the AI's text.

---

### FR3: Return real token counts from the response
Read three token counts from the response's `usage_metadata`: `prompt_token_count` (input), `candidates_token_count` (output), and `total_token_count` (total). Return them in a dict under `usage_metadata` with keys `input_tokens`, `output_tokens`, `total_tokens`. Never estimate or invent these numbers: LangSmith calculates cost from them.

**Test:** `test_it_returns_the_real_token_counts` checks that the returned `usage_metadata` matches the response's counts exactly.

---

### FR4: Retry failed calls up to 3 times
If `generate_content()` raises any exception, wait and try again. Allow at most 3 attempts in all, with an exponentially growing wait (1 second after the first failure, then 2, capped at 4). Use tenacity's `@retry` decorator with `stop_after_attempt(3)` and `wait_exponential(multiplier=1, min=1, max=4)`.

**Test:** `test_a_failure_is_retried` checks that one failure triggers a second attempt that succeeds. `test_it_gives_up_after_three_attempts` checks that after 3 failures the function raises `GeminiAPIError`.

---

### FR5: Raise GeminiAPIError after 3 failed attempts
If all 3 attempts fail, raise `GeminiAPIError` (already defined in `gemini_client.py`) with a short message. The handler catches this and shows a friendly "I'm having trouble connecting" message to the employee.

**Test:** `test_it_gives_up_after_three_attempts` checks that the exception is raised and that exactly 3 attempts were made.

---

### FR6: Report how long the call took
Measure the time from the start of the first attempt to the end of the final attempt (success or failure), including all retry waits. Return the duration in seconds (as a float) in the dict under the key `duration`.

**Test:** `test_it_reports_how_long_the_call_took` checks that `duration` is a number >= 0.

---

## Guardrails

### GR1: The API key never leaves `.env`
The key must be read from the environment with `os.getenv("GEMINI_API_KEY")`, never printed to logs, never written into code or config files, and never shown in error messages. The given code already loads `.env` with `load_dotenv()` at the top of `gemini_client.py`.

**Enforcement:** Code review before commit. At Finish stage, run `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` on staged files to check that no key pattern appears in committed code.

---

### GR2: The `@traceable` decorator stays unchanged
The given `@traceable` line above `call_gemini()` sends call metadata to LangSmith. It must remain exactly as written so LangSmith can read the token counts from the returned `usage_metadata` dict and calculate the cost.

**Enforcement:** Code review before commit. The function signature and decorator must match the given code.

---

### GR3: Locked test file is never modified
`tests/test_module1.py` is locked. Any extra tests must go in a new file. This ensures the student's work is judged against a stable, known test suite.

**Enforcement:** Code review before commit. `test_module1.py` must have no uncommitted changes.
