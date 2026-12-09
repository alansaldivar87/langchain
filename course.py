"""Run a lesson or use the shared formatters from the repository root."""

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SHARED = ROOT / "shared"


def main() -> int:
    projects = {
        config.parent.name: config.parent
        for config in sorted((ROOT / "projects").glob("*/pyproject.toml"))
    }
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List available lessons")
    run = commands.add_parser("run", help="Run a lesson with its course settings")
    run.add_argument("project", choices=projects)
    for name in ("format", "format-check"):
        command = commands.add_parser(name, help=f"{name} one lesson or the whole repo")
        target = command.add_mutually_exclusive_group(required=True)
        target.add_argument("project", nargs="?", choices=projects)
        target.add_argument("--all", action="store_true")
    args = parser.parse_args()

    if args.command == "list":
        print(*projects, sep="\n")
        return 0

    if args.command == "run":
        directory = projects[args.project]
        if not (directory / "main.py").is_file():
            parser.error(f"{args.project} has no main.py")
        command = ["uv", "run", "python", "main.py", "--course-env"]
    else:
        directory = SHARED
        command = ["uv", "run", "--locked", "format.py"]
        if args.command == "format-check":
            command.append("--check")
        if not args.all:
            command.append(str(projects[args.project]))

    return subprocess.run(command, cwd=directory).returncode


if __name__ == "__main__":
    raise SystemExit(main())
