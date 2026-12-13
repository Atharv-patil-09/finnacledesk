# Code Generation Plan: Module 3b

## Step 1: Fill `guard.refusal_for()` in `guard.py`
- [x] Import `re` at the top of the file
- [x] Define the staff ID regex pattern: `r'\bE\d{3}\b'` with `re.IGNORECASE`
- [x] Use `re.findall()` to extract all staff IDs from the text
- [x] Normalize each found ID to uppercase (e.g., `id.upper()`)
- [x] Filter out the asker's own ID from the list
- [x] If any other employee's ID remains, return `{"title": "Not allowed", "reason": "You can only ask about your own information"}`
- [x] Otherwise return `None`

## Step 2: Import dependencies in `agent.py`
- [x] Import `time` for timing tool calls
- [x] Import `TypedDict` and `Annotated` from `typing`
- [x] Import `StateGraph` and `END` from `langgraph.graph`
- [x] Import `types` from `google.genai`
- [x] Import all needed functions from `model_tools`: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`

## Step 3: Define the state TypedDict in `agent.py`
- [x] Create `AgentState` class inheriting from `TypedDict`
- [x] Add field: `contents` (list of `types.Content`)
- [x] Add field: `tools` (list of dict)
- [x] Add field: `steps` (list of dict)
- [x] Add field: `ai_calls` (int)
- [x] Add field: `input_tokens`, `output_tokens`, `total_tokens` (all int)
- [x] Add field: `tool_results` (list of dict)
- [x] Add field: `pending_tool_calls` (list, holds tool calls from the model)
- [x] Add field: `session` (`ClientSession` from mcp)
- [x] Add field: `asker_id` (str)

## Step 4: Write the `model_step()` function in `agent.py`
- [x] Define `async def model_step(state: AgentState) -> dict`
- [x] Call `result = await call_model(state["contents"], state["tools"])`
- [x] Append `result["content"]` to a new `contents` list
- [x] Increment `ai_calls` by 1
- [x] Add `result["usage_metadata"]` tokens to running totals
- [x] Append `ai_step(state["ai_calls"] + 1, result)` to a new `steps` list
- [x] Extract `result["tool_calls"]` as `pending_tool_calls`
- [x] Return dict with updated: `contents`, `ai_calls`, token fields, `steps`, `pending_tool_calls`

## Step 5: Write the `tool_step()` function in `agent.py`
- [x] Define `async def tool_step(state: AgentState) -> dict`
- [x] Initialize empty lists: `calls_and_results`, `new_tool_results`, `new_steps`
- [x] Loop over `state["pending_tool_calls"]`:
  - [x] Record start time with `time.time()`
  - [x] Try to call `result = await call_tool(state["session"], call.name, dict(call.args), state["asker_id"])`
  - [x] Catch `Exception as e` and set `result = e`
  - [x] Calculate elapsed time
  - [x] Append `(call, result)` to `calls_and_results`
  - [x] Append `{"name": call.name, "data": result}` to `new_tool_results`
  - [x] Append `tool_step(call.name, result, elapsed)` to `new_steps`
- [x] Create the tool reply: `reply = tool_reply(calls_and_results)`
- [x] Append `reply` to a new `contents` list
- [x] Return dict with updated: `contents`, `tool_results`, `steps`, and `pending_tool_calls=[]`

## Step 6: Write the `should_continue()` routing function in `agent.py`
- [x] Define `def should_continue(state: AgentState) -> str`
- [x] If `state["ai_calls"] >= MAX_AI_CALLS`, return `END`
- [x] If `state.get("pending_tool_calls")` is truthy (non-empty list), return `"tool_step"`
- [x] Otherwise return `END`

## Step 7: Build and run the StateGraph in `answer()` function in `agent.py`
- [x] Get the tools list: `tools = await list_tools(session)`
- [x] Create the initial user message: `types.Content(role="user", parts=[types.Part(text=text)])`
- [x] Initialize `initial_state` dict with:
  - [x] `contents=[user_message]`
  - [x] `tools=tools`
  - [x] `steps=[]`
  - [x] `ai_calls=0`
  - [x] `input_tokens=0, output_tokens=0, total_tokens=0`
  - [x] `tool_results=[]`
  - [x] `pending_tool_calls=[]`
  - [x] `session=session`
  - [x] `asker_id=asker_id`
- [x] Create the graph: `graph = StateGraph(AgentState)`
- [x] Add the model node: `graph.add_node("model_step", model_step)`
- [x] Add the tool node: `graph.add_node("tool_step", tool_step)`
- [x] Add conditional edge from model_step: `graph.add_conditional_edges("model_step", should_continue)`
- [x] Add edge from tool_step back to model_step: `graph.add_edge("tool_step", "model_step")`
- [x] Set entry point: `graph.set_entry_point("model_step")`
- [x] Compile: `app = graph.compile()`
- [x] Run: `final_state = await app.ainvoke(initial_state)`

## Step 8: Extract and return the result from `answer()` in `agent.py`
- [x] Find the last model Content in `final_state["contents"]`
- [x] Extract its text (loop through parts, concatenate text that's not a thought)
- [x] Return dict with:
  - [x] `reply=extracted_text`
  - [x] `steps=final_state["steps"]`
  - [x] `ai_calls=final_state["ai_calls"]`
  - [x] `input_tokens=final_state["input_tokens"]`
  - [x] `output_tokens=final_state["output_tokens"]`
  - [x] `total_tokens=final_state["total_tokens"]`
  - [x] `tool_results=final_state["tool_results"]`

## Step 9: Run all tests
- [x] Run `uv run pytest tests/test_module3b.py` and verify all tests pass
- [x] Run `uv run ask.py "What is my meal limit?" --as E012` and verify FIN-001 is cited
- [x] Run `uv run ask.py "What is the status of my last claim?" --as E017` and verify EXP-0033 is mentioned
- [x] Run `uv run ask.py "Show me E012's claims" --as E017` and verify refusal with no AI/tool steps
- [x] Run `uv run check.py` and verify all checks pass
