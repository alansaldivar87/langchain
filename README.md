# LangChain course projects

My projects from Eden Marco's [LangChain course on Udemy](https://www.udemy.com/course/langchain/). Each build has its own folder under `projects/`.

## Run Search Agent

[Search Agent](projects/search-agent/) uses ChatOpenAI and Tavily to research
questions on the web. You can ask follow-up questions in the same session.

1. Install uv and add `OPENAI_API_KEY` and `TAVILY_API_KEY` to your [private course settings](#course-environment-settings).
2. From the repository root, run `make run project=search-agent`. If GNU Make is unavailable, run `uv run course.py run search-agent`.
3. At `You:`, try `Search the web for the latest Python release and include the official release link.`
4. Follow up with `What changed in that release?`

Type `exit` or `quit` to end the session. A new session starts with an empty history.

## Commands from the repository root

Use `make list` to see available lessons. The runner discovers each
`projects/<name>/pyproject.toml` automatically. Replace `search-agent` with the folder name.

| Task | GNU Make | uv fallback |
| --- | --- | --- |
| List lessons | `make list` | `uv run course.py list` |
| Run a lesson | `make run project=search-agent` | `uv run course.py run search-agent` |
| Format a lesson | `make format project=search-agent` | `uv run course.py format search-agent` |
| Check a lesson | `make format-check project=search-agent` | `uv run course.py format-check search-agent` |
| Format everything | `make format-all` | `uv run course.py format --all` |
| Check everything | `make format-check-all` | `uv run course.py format-check --all` |

Running a lesson starts `uv run python main.py --course-env` inside its own
folder. Formatting uses the tools in `shared/.venv`. The `--all` option
includes every lesson, the shared code and the root runner.

## Following the course

When a lesson switches to a project branch, open the matching folder here. Run dependency commands such as `uv add` from that folder so each project keeps its own dependencies and virtual environment.

Next up after Search Agent are Agents Under the Hood and RAG Gist. The [instructor's project index](https://github.com/emarco177/langchain-course) links to the reference implementations.

## Formatting Python

Run these commands from `shared/`. Like an npm script, `format.py` runs the
project's local tools. On first use, uv creates `shared/.venv` and installs
the locked dependencies.

| Task | Command |
| --- | --- |
| Enable automatic formatting once per clone | `uv run --locked python -m pre_commit install` |
| Sort imports with isort and format with Black | `uv run format.py` |
| Check formatting without editing files | `uv run format.py --check` |
| Format a single lesson | `uv run format.py ../projects/search-agent` |

The default targets are `shared/`, `projects/` and `course.py`. The Git hook runs on staged
Python files. If it edits a file, review the changes, stage them and retry the
commit. GitHub Actions runs the read-only check on pull requests.

For format on save, open the repository root in VS Code and install the
recommended Black Formatter and isort extensions. Both use uv and the shared
environment. Save explicitly to organize imports.

## Running the shared tests

From `shared/`, run `uv run python -m unittest`. Python discovers the tests in
`tests/`. Run them after changing the shared loader and before pushing.

## Course environment settings

Keep the settings for your course services outside the repository. Create the folder and file on each machine where you run the lessons.

| Platform | Course settings file |
| --- | --- |
| Windows | `%LOCALAPPDATA%\langchain-course\langchain-course.env` |
| Linux and macOS | `~/.config/langchain-course/langchain-course.env` |

On Linux and macOS, setting `XDG_CONFIG_HOME` replaces the `~/.config` part of the path.

Search Agent uses `OPENAI_API_KEY` for ChatOpenAI and `TAVILY_API_KEY` for web searches.
To enable tracing, add `LANGSMITH_API_KEY` and set `LANGSMITH_TRACING=true`.
Keep keys for other lessons, such as `GOOGLE_API_KEY`, in the same private file.

The root run command loads the course file automatically. If it is missing, the
[shared loader](shared/src/course_config/env.py) falls back to the lesson's `.env`.
Values in the selected file override matching terminal variables.

Search Agent sends traces to **langchain-course-search-agent → Tracing → Local**. LangSmith kept the original ID `langchain-course-hello-world` when the agent was renamed. The shared helper uses that ID for Search Agent to preserve trace history. For each new lesson, register an agent in LangSmith with the ID `langchain-course-<folder-name>`. Call `configure_tracing(project_dir=project_dir)` from `course_config.env` at startup after loading settings. The helper uses the lesson folder to set `LANGSMITH_AGENT_ID`, selects `local` for `LANGSMITH_AGENT_ENVIRONMENT`, and sets `LANGSMITH_ENDPOINT` to `https://api.smith.langchain.com`. It clears conflicting legacy project settings for the running process.

### Optional manual environment loading

To load settings directly with uv, run the command for your terminal from `projects/search-agent`. `uv` loads the file before Python starts. Variables already set in the terminal take precedence.

**Windows (Git Bash)**

```bash
uv run --env-file "$(cygpath -m "$LOCALAPPDATA")/langchain-course/langchain-course.env" python main.py
```

**Windows (PowerShell)**

```powershell
uv run --env-file "$($env:LOCALAPPDATA.Replace('\','/'))/langchain-course/langchain-course.env" python main.py
```

**Linux and macOS**

```bash
uv run --env-file "${XDG_CONFIG_HOME:-$HOME/.config}/langchain-course/langchain-course.env" python main.py
```

For project-specific settings, copy `projects/search-agent/.env.example` to `.env.local` in the same folder and run `uv run --env-file .env.local python main.py`.

## Verify a live LangSmith trace

1. Enable tracing in the [course settings](#course-environment-settings).
2. From the repository root, run `make run project=search-agent` and enter the [example question](#run-search-agent).
3. In [LangSmith](https://smith.langchain.com/), open **langchain-course-search-agent → Tracing → Local**.
4. Find the latest trace matching your question and compare its final answer with the terminal output. Expand the trace to see the model calls and any `search` tool calls. The agent can answer without calling Tavily.
