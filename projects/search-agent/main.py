import argparse
from pathlib import Path

from course_config.env import configure_tracing, load_env

OPENAI_MODEL = "gpt-4.1-mini"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--course-env", action="store_true", help="Load the local course settings."
    )
    project_dir = Path(__file__).resolve().parent
    if parser.parse_args().course_env:
        load_env(project_dir=project_dir)
    configure_tracing(project_dir=project_dir)

    from langchain_core.prompts import PromptTemplate
    from langchain_openai import ChatOpenAI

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
