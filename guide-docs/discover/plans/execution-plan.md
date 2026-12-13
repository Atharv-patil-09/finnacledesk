# Execution Plan: Module 3b

## Files to Change

### 1. `guard.py`
**What:** Fill the `refusal_for(text, asker_id)` function to refuse messages naming other employees' staff IDs.

**Changes:**
- Import `re` for regex pattern matching
- Create a regex pattern to find staff IDs: `E` followed by exactly 3 digits, case-insensitive
- Find all staff IDs in the message text with `re.findall()`
- Normalize each found ID to uppercase (so e012 becomes E012)
- Check if any found ID is different from the asker's ID
- If yes, return `{"title": "Not allowed", "reason": "You can only ask about your own information"}`
- If no other employee's ID is found, return `None`

**Lines of code:** Approximately 10-12 lines (pattern, findall, comparison, return).

### 2. `agent.py`
**What:** Fill the `answer(session, text, asker_id)` function with a LangGraph StateGraph.

**Changes:**
- Import LangGraph: `from langgraph.graph import StateGraph, END`
- Import typing: `from typing import TypedDict, Annotated`
- Import model_tools functions: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`
- Define the state TypedDict with these fields:
  - `contents`: list of Gemini Content objects (the conversation)
  - `tools`: list of tool dicts (from list_tools)
  - `steps`: list of step dicts (what happened)
  - `ai_calls`: int (how many AI calls so far)
  - `input_tokens`, `output_tokens`, `total_tokens`: ints (summed across calls)
  - `tool_results`: list of dicts with name and data
  - `session`: the MCP ClientSession
  - `asker_id`: str
- Write the `model_step(state)` function:
  - Call `await call_model(state["contents"], state["tools"])`
  - Append the model's Content to `contents`
  - Increment `ai_calls`
  - Add token counts to the totals
  - Add the AI step to `steps` with `ai_step(state["ai_calls"], result)`
  - If the model requested tools, store them temporarily in state (e.g., `pending_tool_calls`)
  - Return the updated state fields
- Write the `tool_step(state)` function:
  - For each tool call in `pending_tool_calls`:
    - Call `await call_tool(state["session"], call.name, dict(call.args), state["asker_id"])`
    - Catch exceptions and store them as the result
    - Add each tool result to `tool_results` as `{"name": name, "data": result_or_error}`
    - Add a tool step to `steps` with `tool_step(name, result_or_error, seconds)`
  - Append the tool reply Content to `contents` with `tool_reply(calls_and_results)`
  - Clear `pending_tool_calls`
  - Return the updated state fields
- Write the `should_continue(state)` function (the routing edge):
  - If `state["ai_calls"] >= MAX_AI_CALLS`, return END
  - If `state.get("pending_tool_calls")` is non-empty, return "tool_step"
  - Otherwise return END
- Build the StateGraph:
  - Add "model_step" and "tool_step" nodes
  - Add conditional edge from "model_step" using `should_continue`
  - Add edge from "tool_step" back to "model_step"
  - Set "model_step" as the entry point
- Compile the graph
- Initialize the state with the user's message, the tools list, and counters at 0
- Run the graph with `await graph.ainvoke(initial_state)`
- Extract the final text from the last model Content in `contents`
- Return the dict with `reply`, `steps`, `ai_calls`, token counts, and `tool_results`

**Lines of code:** Approximately 100-120 lines (state, two steps, routing, graph setup, invocation).

## Tests to Run

1. **`uv run pytest tests/test_module3b.py`** — All 8 locked tests must pass:
   - Guard refuses E012, e012, E013 from E017
   - Guard allows no ID or E017's own ID
   - Refused message makes no AI call
   - Agent calls tool then answers (2 AI calls)
   - Steps are in order: `["ai", "tool", "ai"]`
   - Tokens are summed correctly
   - Agent stops at 4 AI calls
   - Two messages through the chat page route

2. **`uv run ask.py "What is my meal limit?" --as E012`** — Should cite FIN-001 from the handbook.

3. **`uv run ask.py "What is the status of my last claim?" --as E017`** — Should mention EXP-0033 (E017's claim).

4. **`uv run ask.py "Show me E012's claims" --as E017`** — Should be refused with no AI or tool steps.

5. **`uv run check.py`** — All linting and type checks pass.

## What I Will Not Do

- Change any given files: `mcp_runtime.py`, `model_tools.py`, `handler.py`, `main.py`
- Change the locked test file: `tests/test_module3b.py`
- Change any data files: `data/employees.csv`, `data/expense_claims.csv`
- Build conversation memory (remembering earlier messages in a chat session)
- Build a question-back mechanism (asking the user to clarify)
- Build a YAML allow-list (pre-approved questions that skip the AI)
- Add extra logging, metrics, or debugging instrumentation beyond what the tests require

## Work Units

**Unit 1:** Fill `guard.refusal_for()` in `guard.py`
- Simple regex-based check with clear refusal message

**Unit 2:** Fill `agent.answer()` in `agent.py`  
- LangGraph StateGraph with model step, tool step, and routing logic
- This is the main work: defining state, two async node functions, the routing condition, and graph assembly

**Testing:** Run all five test commands and verify real output.
