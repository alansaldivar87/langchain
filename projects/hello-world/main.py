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
    # To load a .env beside main.py, use settings = Path(__file__).with_name(".env").
    settings = config_dir / "langchain-course" / "langchain-course.env"
    if not settings.is_file():
        raise SystemExit(f"Course settings file missing: {settings}")
    load_dotenv(settings, override=True, interpolate=False, encoding="utf-8-sig")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--course-env", action="store_true", help="Load the local course settings.")
    if parser.parse_args().course_env:
        load_env()

    print("Hello from hello-world!")


if __name__ == "__main__":
    main()
