import argparse
from pathlib import Path

from langchain.agents import create_agent
from langchain.agents.structured_output import StructuredOutputError
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from schemas import AgentResponse
from search_cli import console, run_turn
from tavily import TavilyClient

from agent_config.env import configure_tracing, load_env

OPENAI_MODEL = "gpt-5.4-mini"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--load-env", action="store_true", help="Load local environment settings."
    )
    project_dir = Path(__file__).resolve().parent
    if parser.parse_args().load_env:
        load_env(project_dir=project_dir)
    configure_tracing(project_dir=project_dir)
    run_search_agent()


@tool
def search(query: str) -> list[dict]:
    """Search the web for relevant pages and return their titles, URLs, and snippets."""
    client = TavilyClient()
    return client.search(query=query)["results"]


def run_search_agent():
    tools = [search]
    llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0)
    agent = create_agent(
        model=llm,
        tools=tools,
        response_format=AgentResponse,
        system_prompt=(
            "You are a web researcher. Use the conversation to decide what the "
            "user wants. If the message is just a greeting like 'hi', greet the "
            "user and ask what they would like to search for. Respond naturally "
            "to thanks, goodbyes, and small talk. Do not search for these social "
            "messages. If a greeting includes a request, handle the request. "
            "Use the search tool for new factual questions and standalone names "
            "or topics like 'tantia'. Search before asking the user to clarify "
            "an ambiguous topic. If several matches are "
            "plausible, briefly describe them and ask which one the user means. "
            "For follow-ups, reuse earlier results when they answer the question. "
            "Search again if you need new or updated facts. Cite each finding "
            "in the answer with [[1]], [[2]], etc., matching the positions in sources. "
            "List each source once with its exact search result URL and a brief "
            "description. Use an empty sources list when no sources were used. "
            "Do not add a separate bibliography or inline Markdown links."
        ),
    )

    messages = []
    known_sources: dict[str, str] = {}
    console.rule("[bold cyan]🤖 Search Agent")
    console.print("What would you like to search for?", style="bold cyan")
    console.print("Type 'exit' or 'quit' to finish.", style="dim")
    while True:
        try:
            query = console.input("\n[bold green]👤 You:[/] ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if query.lower() in ("exit", "quit"):
            break
        if not query:
            continue

        # Only keep the new question and tool calls if the turn succeeds.
        turn_messages = messages + [HumanMessage(content=query)]
        try:
            messages = run_turn(agent, turn_messages, known_sources)
        except StructuredOutputError:
            console.print(
                "I couldn't format an answer. Please try again or rephrase your question.",
                style="yellow",
            )


if __name__ == "__main__":
    main()
