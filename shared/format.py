"""Run the shared development tools from the editable course checkout."""

import argparse
import subprocess
import sys
from pathlib import Path

SHARED = Path(__file__).resolve().parent
TARGETS = [SHARED, SHARED.parent / "projects", SHARED.parent / "course.py"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Report changes without editing files."
    )
    parser.add_argument("paths", nargs="*", type=Path, default=TARGETS)
    args = parser.parse_args()
    isort = ["isort", "--settings-path", SHARED / "pyproject.toml"]
    black = ["black"]
    if args.check:
        isort.append("--check-only")
        black.append("--check")

    status = 0
    for command in (isort, black):
        result = subprocess.run([sys.executable, "-m", *command, *args.paths])
        if result.returncode:
            if not args.check:
                return result.returncode
            status = result.returncode
    return status


if __name__ == "__main__":
    sys.exit(main())
