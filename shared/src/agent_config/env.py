import os
import sys
from pathlib import Path

from dotenv import dotenv_values, load_dotenv


def _settings_dir() -> Path:
    if sys.platform == "win32":
        config_dir = Path(
            os.getenv("LOCALAPPDATA") or Path.home() / "AppData" / "Local"
        )
    else:
        config_dir = Path(os.getenv("XDG_CONFIG_HOME") or Path.home() / ".config")
    return config_dir / "langchain-agents"


def configure_tracing(*, project_dir: Path) -> None:
    """Route a project to its own LangSmith agent, even after a display rename."""
    prefix = project_dir.name.upper().replace("-", "_")
    id_key = f"{prefix}_LANGSMITH_AGENT_ID"
    agent_id = os.getenv(id_key)
    if not agent_id:
        routing_file = _settings_dir() / "tracing.env"
        if routing_file.is_file():
            agent_id = dotenv_values(
                routing_file, interpolate=False, encoding="utf-8-sig"
            ).get(id_key)

    # LangSmith rejects a legacy project name alongside an agent destination.
    for key in (
        "LANGSMITH_PROJECT",
        "LANGCHAIN_PROJECT",
        "LANGCHAIN_SESSION",
        "LANGSMITH_SESSION",
    ):
        os.environ.pop(key, None)
    os.environ["LANGSMITH_ENDPOINT"] = "https://api.smith.langchain.com"
    os.environ["LANGSMITH_AGENT_ID"] = agent_id or project_dir.name
    os.environ["LANGSMITH_AGENT_ENVIRONMENT"] = "local"


def load_env(*, project_dir: Path) -> None:
    """Load shared settings, falling back to the project's own .env file."""
    settings_file = _settings_dir() / ".env"
    settings = settings_file if settings_file.exists() else project_dir / ".env"
    if not settings.is_file():
        raise SystemExit(
            f"Expected a settings file at {settings_file} or {project_dir / '.env'}."
        )
    load_dotenv(settings, override=True, interpolate=False, encoding="utf-8-sig")
