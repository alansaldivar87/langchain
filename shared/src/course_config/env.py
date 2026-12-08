import os
import sys
from pathlib import Path

from dotenv import load_dotenv


def load_env(*, project_dir: Path) -> None:
    if sys.platform == "win32":
        config_dir = Path(os.getenv("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
    else:
        config_dir = Path(os.getenv("XDG_CONFIG_HOME") or Path.home() / ".config")
    course_file = config_dir / "langchain-course" / "langchain-course.env"
    settings = course_file if course_file.exists() else project_dir / ".env"
    if not settings.is_file():
        raise SystemExit(f"Expected a settings file at {settings} (course file: {course_file}).")
    load_dotenv(settings, override=True, interpolate=False, encoding="utf-8-sig")
