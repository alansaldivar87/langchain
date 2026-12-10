.PHONY: list run format format-check format-all format-check-all

list:
	uv run cli.py list

run format format-check:
	uv run cli.py $@ "$(project)"

format-all:
	uv run cli.py format --all

format-check-all:
	uv run cli.py format-check --all
