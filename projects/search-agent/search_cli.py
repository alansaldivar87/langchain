import json
import re
import sys

from langchain.messages import AIMessage, ToolMessage
from rich.console import Console
from rich.markdown import Markdown
from rich.text import Text
from schemas import AgentResponse

if sys.stdout.encoding.lower() == "cp1252":
    sys.stdout.reconfigure(encoding="utf-8")

console = Console()


def run_turn(agent, messages, known_sources: dict[str, str]):
    """Show tool activity while LangChain runs, then keep the full conversation."""
    seen = len(messages)
    current_results: dict[str, str] = {}
    with console.status("Thinking...", spinner="dots", spinner_style="cyan") as status:
        for state in agent.stream({"messages": messages}, stream_mode="values"):
            messages = state["messages"]
            for message in messages[seen:]:
                if isinstance(message, AIMessage):
                    for call in message.tool_calls:
                        if call["name"] != "search":
                            continue
                        query = call["args"].get("query", "")
                        console.print(Text(f"🔎 Searching Tavily: {query}", "yellow"))
                        status.update("Searching the web...")
                elif isinstance(message, ToolMessage) and message.name == "search":
                    count = record_search_results(message, current_results)
                    noun = "result" if count == 1 else "results"
                    console.print(f"   Received {count} {noun}", style="dim")
                    status.update("Reviewing results...")
            seen = len(messages)

    known_sources.update(current_results)
    print_answer(state["structured_response"], known_sources, current_results)
    return messages


def record_search_results(message: ToolMessage, current_results: dict[str, str]) -> int:
    """Collect titles by URL and report the raw result count for this search."""
    if message.status == "error":
        return 0
    results = json.loads(message.content)
    for result in results:
        url = result.get("url") or ""
        if url.startswith(("https://", "http://")):
            current_results[url] = result.get("title") or url
    return len(results)


def print_answer(
    response: AgentResponse,
    known_sources: dict[str, str],
    current_results: dict[str, str],
):
    sources = {str(i): source for i, source in enumerate(response.sources, start=1)}
    citations = {}
    numbers = {}

    def number_source(match):
        source = sources.get(match.group(1))
        if source is None or source.url not in known_sources:
            return match.group(0)
        if source.url not in citations:
            citations[source.url] = source.description or known_sources[source.url]
            numbers[source.url] = len(citations)
        return f"[{numbers[source.url]}]"

    answer = Markdown(response.answer)
    # Rich separates prose from inline code and fenced blocks during parsing.
    for block in answer.parsed:
        for token in block.children or []:
            if token.type == "text":
                token.content = re.sub(r"\[\[(\d+)\]\]", number_source, token.content)

    console.print("\n🤖 Search Agent:", style="bold cyan")
    console.print(answer)
    links = citations or current_results
    if links:
        heading = "Sources" if citations else "Search results"
        console.print(f"\n📚 {heading}", style="bold cyan")
        for number, (url, title) in enumerate(links.items(), start=1):
            console.print(Text(f"[{number}] {title}", "bold"))
            console.print(Text(f"    {url}", "cyan underline"))
