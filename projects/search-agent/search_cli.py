import json
import re
import sys

from langchain.messages import AIMessage, ToolMessage
from rich.console import Console
from rich.markdown import Markdown
from rich.text import Text

if sys.stdout.encoding.lower() == "cp1252":
    sys.stdout.reconfigure(encoding="utf-8")

console = Console()


def run_turn(agent, messages):
    """Show tool activity while LangChain runs, then keep the full conversation."""
    turn_start = seen = len(messages)
    with console.status("Thinking...", spinner="dots", spinner_style="cyan") as status:
        for state in agent.stream({"messages": messages}, stream_mode="values"):
            messages = state["messages"]
            for message in messages[seen:]:
                if isinstance(message, AIMessage):
                    for call in message.tool_calls:
                        query = call["args"].get("query", "")
                        console.print(Text(f"🔎 Searching Tavily: {query}", "yellow"))
                        status.update("Searching the web...")
                elif isinstance(message, ToolMessage):
                    count = len(search_results(message))
                    noun = "result" if count == 1 else "results"
                    console.print(f"   Received {count} {noun}", style="dim")
                    status.update("Reviewing results...")
            seen = len(messages)

    print_answer(messages, turn_start)
    return messages


def search_results(message):
    if message.name != "search" or message.status == "error":
        return []
    return json.loads(message.content)


def print_answer(messages, turn_start):
    # Earlier searches can also supply citations for a follow-up.
    titles = {}
    current_results = {}
    for index, message in enumerate(messages):
        if not isinstance(message, ToolMessage):
            continue
        for result in search_results(message):
            url = result.get("url") or ""
            if url.startswith(("https://", "http://")):
                titles[url] = result.get("title") or url
                if index >= turn_start:
                    current_results.setdefault(url, len(current_results) + 1)
    citations = {}

    def number_source(match):
        url = match.group(1)
        if url not in titles:
            return ""
        number = citations.setdefault(url, len(citations) + 1)
        return f"[{number}]"

    answer = re.sub(r"\[\[(https?://[^\s\]]+)\]\]", number_source, messages[-1].text)
    console.print("\n🤖 Search Agent:", style="bold cyan")
    console.print(Markdown(answer))
    links = citations or current_results
    if links:
        heading = "Sources" if citations else "Search results"
        console.print(f"\n📚 {heading}", style="bold cyan")
        for url, number in links.items():
            console.print(Text(f"[{number}] {titles[url]}", "bold"))
            console.print(Text(f"    {url}", "cyan underline"))
