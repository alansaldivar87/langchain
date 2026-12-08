import argparse
import os
import sys
from pathlib import Path

from dotenv import load_dotenv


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

    print("Hello from hello-world!")


if __name__ == "__main__":
    main()
