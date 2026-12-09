# Course workflow

- Follow the user’s current lesson. When the instructor switches projects, work in the matching folder under `projects/`.
- When the user announces a new project, wait for the instructor’s first step or the user’s question. Explain Python tradeoffs using the current lesson, keep the instructor’s example recognizable, and verify library-specific behavior before changing the example to accommodate it.
- Explain new Python concepts briefly when they first appear. Use a familiar JavaScript example when it helps.
- When the user asks how to run a lesson, lead with `make run project=<folder-name>` from the repository root. For Search Agent, use `make run project=search-agent`. If GNU Make is unavailable, use `uv run course.py run search-agent` from the same root. Substitute the active lesson’s folder name in both commands.
- Use the [root commands](README.md#commands-from-the-repository-root) to list, format, or check lessons. Run lesson-specific `uv` commands such as `uv add` from the active project’s folder so each build keeps its own dependencies, lockfile, and virtual environment.
- In each runnable lesson, call `configure_tracing(project_dir=project_dir)` from `course_config.env` after loading settings. Pass the lesson’s own folder and keep credentials in the private course environment file. Follow the [README](README.md#course-environment-settings) for LangSmith setup.

## Secrets

- Never read or print secrets, including API keys, tokens, and passwords. Do not open credential files or dump environment variables. Refer to secrets by variable name only. If a lesson needs a live key, have the user run that step in their own terminal.
