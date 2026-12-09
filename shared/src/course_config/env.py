import os
import sys
from pathlib import Path

from dotenv import load_dotenv


def configure_tracing(*, project_dir: Path) -> None:
    # LangSmith rejects a legacy project name alongside an agent destination.
    for key in (
        "LANGSMITH_PROJECT",
        "LANGCHAIN_PROJECT",
        "LANGCHAIN_SESSION",
        "LANGSMITH_SESSION",
    ):
        os.environ.pop(key, None)
    os.environ["LANGSMITH_ENDPOINT"] = "https://api.smith.langchain.com"
    # LangSmith kept the original agent ID when we renamed Search Agent.
    agent_slug = (
        "hello-world" if project_dir.name == "search-agent" else project_dir.name
    )
    os.environ["LANGSMITH_AGENT_ID"] = f"langchain-course-{agent_slug}"
    os.environ["LANGSMITH_AGENT_ENVIRONMENT"] = "local"


def load_env(*, project_dir: Path) -> None:
    if sys.platform == "win32":
        config_dir = Path(
            os.getenv("LOCALAPPDATA") or Path.home() / "AppData" / "Local"
        )
    else:
        config_dir = Path(os.getenv("XDG_CONFIG_HOME") or Path.home() / ".config")
    course_file = config_dir / "langchain-course" / "langchain-course.env"
    settings = course_file if course_file.exists() else project_dir / ".env"
    if not settings.is_file():
        raise SystemExit(
            f"Expected a settings file at {settings} (course file: {course_file})."
        )
    load_dotenv(settings, override=True, interpolate=False, encoding="utf-8-sig")
