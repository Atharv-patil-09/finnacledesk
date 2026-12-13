# Requirements Verification Questions: Module 3b

## 1. Staff ID pattern matching
The guard needs to find staff IDs in the message text. Should it match only the exact pattern (E followed by digits), or also catch variations?

**Options:**
- A. Match only E followed by exactly 3 digits (E012, e012) ✓ **Recommended**
- B. Match E followed by any number of digits (E1, E0123)
- C. Match with or without leading zeros (E12 and E012 both mean employee 12)
- D. Other (please describe)

**Why A:** The test cases and employee data use exactly 3 digits. Simpler is safer.

[Answer]:A

---

## 2. Guard refusal message wording
When the guard refuses a message, what should the title and reason say?

**Options:**
- A. Generic: "Not allowed" / "You can only ask about your own information" ✓ **Recommended**
- B. Specific: "Privacy violation" / "You asked about E012's claims, but you are E017"
- C. Helpful: "Access restricted" / "For questions about another employee's expenses, please contact Finance"
- D. Other (please describe)

**Why A:** Plain words, no jargon, tells the employee what they can do instead.

[Answer]:A

---

## 3. Agent state structure
The LangGraph state holds the conversation, tools, counts, and results. What goes in it?

**Options:**
- A. Only what the return value needs: contents, steps, counters, tool_results ✓ **Recommended**
- B. Add logging: each AI call's full response for debugging
- C. Add error tracking: a list of which tools failed and why
- D. Other (please describe)

**Why A:** Keep state minimal. The module's scope is the working agent; extra tracking is for later.

[Answer]:A

---

## 4. Routing decision after model step
The edge after the model step decides: go to tools, or end. When should it end?

**Options:**
- A. End if the model gave text (no tool calls) OR if 4 AI calls are done ✓ **Recommended**
- B. End only if the model gave text; loop forever if it keeps asking for tools
- C. End if 4 AI calls are done, even if the model wants more tools
- D. Other (please describe)

**Why A:** The guardrail is "at most 4 AI calls"; the agent must stop at that limit or when the model answers.

[Answer]:A

---

## 5. Tool error handling
If a tool call fails (for example, MCP server is down), what should the agent do?

**Options:**
- A. Store the error as the tool's result and let the model see it ✓ **Recommended**
- B. Stop the agent immediately and return an error to the user
- C. Retry the tool call up to 3 times before giving up
- D. Other (please describe)

**Why A:** The model can often work around a failed tool. If it can't, it will say so in its reply.

[Answer]:A

---

## 6. Steps order in return value
The return value includes "steps" showing what happened. Should tool steps list the tools in the order they were called, or group them?

**Options:**
- A. Strict order: AI call 1, then tool calls from that turn, then AI call 2, etc. ✓ **Recommended**
- B. Grouped: all AI calls first, then all tool calls
- C. Only the final AI call and final tool calls (drop intermediate steps)
- D. Other (please describe)

**Why A:** The test expects `["ai", "tool", "ai"]` for one tool turn. Order shows the actual flow.

[Answer]:A

---

## Assumptions

1. **Employee IDs are case-insensitive:** E012 and e012 both mean employee E012.
2. **Multiple IDs in one message:** If the message mentions E012 and E013, refuse it (the asker E017 owns neither).
3. **LangGraph nodes vs edges:** State changes only in nodes (model_step, tool_step). Edges only route.
4. **Empty reply at limit:** If the agent stops at 4 AI calls without a final answer, return `reply=""` (handler.py turns that into "contact Finance").
5. **Tool results structure:** Each entry in `tool_results` is `{"name": tool_name, "data": what the tool returned or the Exception}`.
