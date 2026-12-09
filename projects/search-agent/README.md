# Search Agent

The [agent](main.py) passes your question to ChatOpenAI as a `HumanMessage`.
The model can call the `search` tool to retrieve web results from Tavily.
The program prints the final answer and exits.

Follow the [setup instructions](../../README.md#course-environment-settings), then run
`make run project=search-agent` from the repository root. Without GNU Make, use
`uv run course.py run search-agent`.

See the [example question](../../README.md#run-search-agent) and
[LangSmith trace walkthrough](../../README.md#verify-a-live-langsmith-trace).
