import argparse
from pathlib import Path

from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

from course_config.env import configure_tracing, load_env

OPENAI_MODEL = "gpt-5.4-mini"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--course-env", action="store_true", help="Load the local course settings."
    )
    project_dir = Path(__file__).resolve().parent
    if parser.parse_args().course_env:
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
    agent = create_agent(model=llm, tools=tools)

    query = input("What would you like to search for? ").strip()
    if not query:
        return
    result = agent.invoke({"messages": [HumanMessage(content=query)]})
    print(result["messages"][-1].content)


def run_summarizer():
    summary_template = (
        "Using only the information below, write a short summary of who this person is\n"
        "and what they are known for. Follow the summary with a bulleted list of exactly\n"
        "two interesting facts about them.\n\n"
        "Information:\n{information}"
    )
    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
    )
    llm = ChatOpenAI(model=OPENAI_MODEL, temperature=0)
    chain = summary_prompt_template | llm
    information = input("Enter the information to summarize: ").strip()
    if not information:
        return
    response = chain.invoke(input={"information": information})
    print(response.content)


if __name__ == "__main__":
    main()
