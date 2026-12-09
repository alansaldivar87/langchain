# Search Agent

The [agent](main.py) passes your question to ChatOpenAI as a `HumanMessage`.
The system prompt asks the model to search with Tavily before requesting
clarification, even when you enter just a name. The agent keeps the messages
and tool results in memory so you can clarify a question or ask a follow-up.
Type `exit` or `quit` to end the session and clear that local history.

Follow the [setup instructions](../../README.md#course-environment-settings), then run
`make run project=search-agent` from the repository root. Without GNU Make, use
`uv run course.py run search-agent`.

See the [example question](../../README.md#run-search-agent) and
[LangSmith trace walkthrough](../../README.md#verify-a-live-langsmith-trace).
