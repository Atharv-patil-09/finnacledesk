# Requirements: Module 3b — The Guard and the Agent

## Goal
Add two pieces to FinnacleDesk: a guard that refuses questions about other employees before any AI call, and an agent that loops between the AI model and tools until it has an answer or reaches the safety limit.

## Functional Requirements

### FR1: The Guard — Refuse Other Employees' IDs
The `guard.refusal_for(text, asker_id)` function scans the message for staff IDs (the pattern E followed by exactly 3 digits, case-insensitive). If the message names any staff ID other than the asker's own, the function returns a refusal dict with a title and a reason. Otherwise it returns None, and the message goes on to the agent.

**Test:** `test_the_guard_refuses_another_employees_id` checks that "Show me E012's claims" from E017 is refused. `test_the_guard_lets_through_no_id_or_the_askers_own` checks that "What is my last claim?" and "Show me E017's claims" from E017 both pass through.

### FR2: The Agent — Tool Loop with the Model
The `agent.answer(session, text, asker_id)` function builds a LangGraph StateGraph with two nodes and one conditional edge:
- **model_step**: calls the AI model with the conversation so far and the available tools; adds the model's reply to the conversation; records the AI call in the steps list; updates token counters.
- **tool_step**: calls each tool the model requested (through the MCP server); records each tool call in the steps list; adds the tool results to the conversation.
- **routing edge**: after the model step, if the model asked for tools and fewer than 4 AI calls have been made, go to the tool step; otherwise end. After the tool step, always go back to the model step.

The function returns a dict with the final reply text, the steps in the order they happened, the AI call and token counts, and the tool results.

**Test:** `test_the_agent_calls_the_tool_then_answers` checks that the agent makes 2 AI calls (one to request the tool, one to answer) and returns the expected reply. `test_the_steps_are_in_the_order_they_happened` checks the step kinds are `["ai", "tool", "ai"]`.

### FR3: Empty Reply at the Limit
If the agent stops at 4 AI calls without a final answer (because the model kept asking for tools), the return value has `reply=""`. The handler turns that into "I couldn't answer that here. Please contact the Finance team."

**Test:** `test_the_agent_stops_after_four_ai_calls` uses a fake model that asks for tools 100 times and checks that the agent makes at most 4 AI calls.

## Guardrails

### GR1: No Other Employee's Data in the Model
A question about another employee's claims must be refused before any AI call. The guard runs before the agent (enforced in `handler.py`), so if the guard returns a refusal, `agent.answer()` never runs. This guarantees that the AI model never sees a question about someone else's private data.

**How enforced:** The guard checks the message text with a regex and returns a refusal if it finds another employee's ID. The handler checks the guard's result and stops immediately if it's not None.

**Test:** `test_a_refused_message_makes_no_ai_call_and_no_tool_call` sends "Show me E012's claims" from E017 through the full handler, asserts the response has a refusal, and checks the fake model's call count is 0.

### GR2: Maximum 4 AI Calls per Message
A confused model must not loop forever and spend money. The agent stops after 4 AI calls, even if the model wants more tools. The routing edge checks the AI call count and ends the graph if the limit is reached.

**How enforced:** The state has an `ai_calls` counter. The model_step increments it. The routing edge checks `state["ai_calls"] >= MAX_AI_CALLS` and returns END if true.

**Test:** `test_the_agent_stops_after_four_ai_calls` checks that a model asking for tools 100 times is stopped at 4 AI calls.

## How Each Requirement Will Be Tested

1. **Guard functionality:** Unit tests with the guard function alone (`test_the_guard_*` tests).
2. **Agent loop and steps:** Unit tests with a fake model that requests tools a known number of times (`test_the_agent_*` tests).
3. **Integration:** Two messages in a row through the chat page's POST route, ensuring each gets its own MCP session (`test_two_messages_in_a_row_through_the_chat_page`).
4. **Manual checks:** `uv run ask.py` commands with real messages to verify the desk answers correctly and refuses correctly, with real output quoted in the test report.
5. **Code quality:** `uv run check.py` for linting and type checks.
