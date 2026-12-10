# Search Agent

Ask a question in the terminal, watch the agent search the web, and follow up
without repeating the topic. The agent keeps messages and search results in
memory until you type `exit` or `quit`.

## Run it

Install uv and add `OPENAI_API_KEY` and `TAVILY_API_KEY` to your
[private environment settings](../../README.md#environment-settings).
From the repository root, run

```bash
make run project=search-agent
```

Without GNU Make, run `uv run cli.py run search-agent`.

## Try a conversation

Start with `hi`, then enter a name like `tantia`. If the search turns up several
possible matches, tell the agent which one you mean. Try asking it to summarize
the answer in one sentence.

The system prompt guides the model to handle greetings conversationally, search
for new topics, and reuse earlier results when possible. The model decides
whether to call the tool on each turn.

## Read the output

| Terminal label | What it means |
| --- | --- |
| 👤 **You** | Enter a question, a topic, or a follow-up. |
| **Thinking...** | The agent is processing your message. This alone doesn't indicate a web search. |
| 🔎 **Searching Tavily** | The agent requested a search. The terminal shows the query, then the result count. |
| 🤖 **Search Agent** | The answer appears here. Numbers like `[1]` refer to the links below. |
| 📚 **Sources** | The agent cited these links from current or earlier search results. |
| 📚 **Search results** | The agent retrieved these pages this turn but didn't provide matching citations. |

## How it works

- [main.py](main.py) creates the LangChain agent with ChatOpenAI
  (`gpt-5.4-mini`) and a `search` tool backed by Tavily. The conversation loop
  saves each completed turn. If the model returns an invalid response,
  you can retry without losing earlier turns.
- [schemas.py](schemas.py) defines the Pydantic models. LangChain returns an
  `AgentResponse` with an answer and a list of `Source` objects. Each source
  has a URL and a description. A greeting has an empty list.
- [search_cli.py](search_cli.py) records each new result in the session's
  `known_sources` dictionary. It matches markers such as `[[1]]` in the
  `structured_response` to sources by position and checks each URL against
  that dictionary. A follow-up can cite earlier results without a new search.
  Only references in prose count. The CLI numbers URLs in order of first
  citation and leaves code examples intact. A URL match alone can't establish
  whether the page supports the claim.
- The optional [LangSmith walkthrough](../../README.md#verify-a-live-langsmith-trace)
  shows how to compare a greeting with a web search and inspect the tool calls.

## Offline tests

From `projects/search-agent/`, run `uv run --locked python -m unittest`.
The tests use simulated responses and require no API keys.
