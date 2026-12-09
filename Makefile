.PHONY: list run format format-check format-all format-check-all

list:
	uv run course.py list

run format format-check:
	uv run course.py $@ "$(project)"

format-all:
	uv run course.py format --all

format-check-all:
	uv run course.py format-check --all
