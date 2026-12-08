import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI


def load_env():
    if sys.platform == "win32":
        config_dir = Path(os.getenv("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
    else:
        config_dir = Path(os.getenv("XDG_CONFIG_HOME") or Path.home() / ".config")
    course_file = config_dir / "langchain-course" / "langchain-course.env"
    settings = course_file if course_file.exists() else Path(__file__).with_name(".env")
    if not settings.is_file():
        raise SystemExit(f"Expected a settings file at {settings} (course file: {course_file}).")
    load_dotenv(settings, override=True, interpolate=False, encoding="utf-8-sig")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--course-env", action="store_true", help="Load the local course settings.")
    if parser.parse_args().course_env:
        load_env()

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
    llm = ChatOpenAI(model="gpt-4.1-mini", temperature=0)
    chain = summary_prompt_template | llm
    information = input("Enter the information to summarize: ").strip()
    if not information:
        return
    response = chain.invoke(input={"information": information})
    print(response.content)


if __name__ == "__main__":
    main()
