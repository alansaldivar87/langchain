# Search Agent

The [agent](main.py) passes your question to ChatOpenAI as a `HumanMessage`.
The system prompt asks the model to handle greetings, thanks, and small talk
without searching. For new factual questions or a name like `tantia`, it asks
the model to search with Tavily before requesting clarification.
The agent keeps messages and results in memory so it can answer follow-ups
from earlier sources and search again when it needs new or updated facts.
The terminal shows each Tavily query and result count as the agent works.
Numbered citations point to links below the answer, including sources reused
from earlier turns.
Type `exit` or `quit` to end the session and clear that local history.

Follow the [setup instructions](../../README.md#course-environment-settings), then run
`make run project=search-agent` from the repository root. Without GNU Make, use
`uv run course.py run search-agent`.

See the [example question](../../README.md#run-search-agent) and
[LangSmith trace walkthrough](../../README.md#verify-a-live-langsmith-trace).
