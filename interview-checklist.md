# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

1.(module 1) :FinnacleDesk has a chat page, server, handler and Gemini client. Each part does a different job, so the      project is easy to understand and manage.
In Module 3a, I worked on the MCP server architecture. The desk connects to the MCP server through mcp_runtime.py, which passes the employee's identity through request metadata. I implemented get_my_expense_claims in finnacle_mcp_server/server.py to securely retrieve only that employee's expense claims.
"In Module 3b, I implemented an agent using LangGraph's StateGraph. It has two main nodes: model_step and tool_step. The model can request a tool, the agent executes it, and the result goes back to the model. Conditional routing controls this loop and stops it after a maximum of four AI calls."
"In Module 6, I added an evaluation layer that runs predefined scenarios to check whether the AI agent behaves as expected. These evaluations run automatically through GitHub Actions CI."

2.In Module 2, I implemented RAG to retrieve relevant rules from the Finance handbook before Gemini generates an answer. The found_rule_ids() function ensures that only rule IDs returned by the search are shown as citations. For example, the made-up rule FIN-099 is rejected.
module 6,"I created evaluation scenarios to test normal receipt processing and prompt-injection handling. All 14 evaluation cases passed, with a reported hallucination rate of 0%."

3.In Module 3a, I built the get_my_expense_claims tool in finnacle_mcp_server/server.py. The tool accepts no inputs from the AI model and identifies the employee using getattr(ctx.request_context.meta, "asker_id", None). This ensures an employee can access only their own expense claims, never another employee's data.
n Module 3b"The agent must not reveal another employee's expense claims. I implemented guard.refusal_for() to detect employee IDs in the user's message. If the message contains another employee's ID, the request is refused before any AI or tool call. I also enforce a maximum of four AI calls per message."
"In Module 4, I implemented decide_claim() in Python to enforce three rules: FIN-001 (meal limit), FIN-003 (30-day deadline), and FIN-008 (duplicate detection). Invalid claims are refused, unclear claims go to manager review, and only claims passing all checks are automatically approved."
In module 5,"The AI cannot directly approve or reject an expense claim. Only the manager can make the final decision. I enforced this using cryptographically signed approval links, signature verification and expiry checks. This ensures that only valid and authorized links can record a decision."


4.(module 1):If Gemini fails, the application tries again up to 3 times. If it still fails, it shows a friendly error message.

5.(module 1):The user's question and system instructions go to Gemini. The project uses sample employee data. The API key is safely stored in .env.
In Module 3a, the expense claims are synthetic data stored in data/expense_claims.csv. The employee's identity is passed separately through system-provided _meta, not taken from the user's message or AI-generated arguments. This prevents the model from choosing another employee's identity when retrieving claims.

6.In Module 2, I used vector similarity search with cosine distance to retrieve the top 5 relevant handbook passages. I also used a Python set in found_rule_ids() to check whether a rule ID exists in the retrieved passages and prevent duplicate citations.
"In Module 3b, I used LangGraph's StateGraph to manage the agent workflow. The state dictionary maintains the conversation, AI-call counter, tool results, execution steps and final reply. Conditional routing checks the AI-call counter and decides whether to execute a tool or stop. This makes the agent workflow controlled and predictable."
"In Module 4, I used a Python set of normalized (vendor, date) pairs to detect duplicate claims efficiently. Set lookup takes average O(1) time."
In module 5,"I used HMAC-SHA256 to generate secure signatures, regex to validate token structure, and hmac.compare_digest() for timing-safe signature comparison. I also used an atomic SQL UPDATE to ensure that only the first manager decision is recorded."

7.(module 1):My first successful answer used 84 tokens and took about 2 seconds. Gemini gives the actual token count.
"In Module 3b, one answer can involve multiple AI calls, especially when a tool is required. I track token usage across AI calls, and the model calls are traced through LangSmith. A tool-based answer typically requires two AI calls, while a direct answer requires fewer. The exact cost and latency depend on token usage and API response time."
"In Module 4, the claim decision is made using Python without an additional AI call. This avoids extra API cost and model-response latency during financial decision-making."
module 6,"My evaluation report showed a cost of $0.0090 and median latency of 3.73 seconds. I used replay mode, which uses prerecorded responses instead of making live Gemini API calls during evaluations."

8.(module 1):I connected Gemini to FinnacleDesk in gemini_client.py. I added retries, token counting and error handling. I used Kiro to build and test the project.
"I completed Module 3b by implementing the guard and the LangGraph agent. I built employee-ID validation, refusal before AI calls, model and tool execution nodes, and conditional routing with a four-call limit. I followed the G.U.I.D.E workflow, verified the implementation with 12 passing tests and manual checks, and committed and pushed the work using Git."
In Module 4, I implemented the claim decision engine using three financial rules, date validation, and set-based duplicate detection. I ran 11 module tests, 43 total tests and 8 system checks, then committed the implementation to GitHub."
"In Module 5, I implemented the manager approval workflow in links.py using four functions: sign(), make_token(), check_token() and record_decision(). I used Kiro to implement the requirements, tested approval and rejection links, verified that repeated clicks did not change the decision, and committed the completed work to Git."
"In Module 6, I added two evaluation scenarios, integrated evaluations into GitHub Actions CI, and verified that the workflow passed. This helps catch regressions automatically whenever code is pushed."

