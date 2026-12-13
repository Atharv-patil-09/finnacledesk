"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

import time
from typing import TypedDict

from google.genai import types
from langgraph.graph import END, StateGraph
from mcp import ClientSession

from model_tools import ai_step, call_model, call_tool, list_tools, tool_reply, tool_step as make_tool_step

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class AgentState(TypedDict):
    """The state that flows through the agent graph."""
    contents: list[types.Content]  # the conversation
    tools: list[dict]  # available MCP tools
    steps: list[dict]  # what happened (AI calls and tool calls)
    ai_calls: int  # how many AI calls so far
    input_tokens: int
    output_tokens: int
    total_tokens: int
    tool_results: list[dict]  # {"name": tool name, "data": result or Exception}
    pending_tool_calls: list  # tool calls the model just requested
    session: ClientSession  # the MCP session
    asker_id: str  # who is asking


async def model_step(state: AgentState) -> dict:
    """Call the AI model with the conversation and tools. The model may ask for tools or give a final answer."""
    result = await call_model(state["contents"], state["tools"])
    
    # Update conversation with the model's reply
    new_contents = state["contents"] + [result["content"]]
    
    # Update counters
    new_ai_calls = state["ai_calls"] + 1
    usage = result["usage_metadata"]
    new_input_tokens = state["input_tokens"] + usage["input_tokens"]
    new_output_tokens = state["output_tokens"] + usage["output_tokens"]
    new_total_tokens = state["total_tokens"] + usage["total_tokens"]
    
    # Record this AI call in the steps
    new_steps = state["steps"] + [ai_step(new_ai_calls, result)]
    
    # Store any tool calls the model requested
    pending = result["tool_calls"]
    
    return {
        "contents": new_contents,
        "ai_calls": new_ai_calls,
        "input_tokens": new_input_tokens,
        "output_tokens": new_output_tokens,
        "total_tokens": new_total_tokens,
        "steps": new_steps,
        "pending_tool_calls": pending,
    }


async def tool_step(state: AgentState) -> dict:
    """Call each tool the model requested, and add the results to the conversation."""
    calls_and_results = []
    new_tool_results = []
    new_steps = []
    
    for call in state["pending_tool_calls"]:
        start_time = time.time()
        try:
            result = await call_tool(state["session"], call.name, dict(call.args), state["asker_id"])
        except Exception as e:
            result = e
        elapsed = time.time() - start_time
        
        calls_and_results.append((call, result))
        new_tool_results.append({"name": call.name, "data": result})
        new_steps.append(make_tool_step(call.name, result, elapsed))
    
    # Add the tool results to the conversation
    reply = tool_reply(calls_and_results)
    new_contents = state["contents"] + [reply]
    
    return {
        "contents": new_contents,
        "tool_results": state["tool_results"] + new_tool_results,
        "steps": state["steps"] + new_steps,
        "pending_tool_calls": [],
    }


def should_continue(state: AgentState) -> str:
    """Decide where to go next: to tools, back to the model, or end."""
    # Stop if we've reached the AI call limit
    if state["ai_calls"] >= MAX_AI_CALLS:
        return END
    
    # If the model requested tools, go to the tool step
    if state.get("pending_tool_calls"):
        return "tool_step"
    
    # Otherwise the model gave a final answer; end
    return END


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    # Get the available tools
    tools = await list_tools(session)
    
    # Initialize the state
    user_message = types.Content(role="user", parts=[types.Part(text=text)])
    initial_state: AgentState = {
        "contents": [user_message],
        "tools": tools,
        "steps": [],
        "ai_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "tool_results": [],
        "pending_tool_calls": [],
        "session": session,
        "asker_id": asker_id,
    }
    
    # Build the graph
    graph = StateGraph(AgentState)
    graph.add_node("model_step", model_step)
    graph.add_node("tool_step", tool_step)
    graph.add_conditional_edges("model_step", should_continue)
    graph.add_edge("tool_step", "model_step")
    graph.set_entry_point("model_step")
    app = graph.compile()
    
    # Run the graph
    final_state = await app.ainvoke(initial_state)
    
    # Extract the final reply text from the last model Content
    reply_text = ""
    for content in reversed(final_state["contents"]):
        if content.role == "model" and content.parts:
            # Concatenate text parts that aren't thoughts
            reply_text = "".join(p.text for p in content.parts if p.text and not p.thought).strip()
            if reply_text:
                break
    
    return {
        "reply": reply_text,
        "steps": final_state["steps"],
        "ai_calls": final_state["ai_calls"],
        "input_tokens": final_state["input_tokens"],
        "output_tokens": final_state["output_tokens"],
        "total_tokens": final_state["total_tokens"],
        "tool_results": final_state["tool_results"],
    }
