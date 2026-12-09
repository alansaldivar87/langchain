# LangChain course projects

My projects from Eden Marco's [LangChain course on Udemy](https://www.udemy.com/course/langchain/). Each build has its own folder under `projects/`.

| Project | What I'll practice |
| --- | --- |
| [Search Agent](projects/search-agent/) | Use a prompt template and a chat model to build a simple chain. |

## Commands from the repository root

With uv installed, choose a folder name from `uv run course.py list`.
The runner discovers each `projects/<name>/pyproject.toml` automatically.

| Task | uv | Optional GNU Make shortcut |
| --- | --- | --- |
| List lessons | `uv run course.py list` | `make list` |
| Run a lesson | `uv run course.py run search-agent` | `make run project=search-agent` |
| Format a lesson | `uv run course.py format search-agent` | `make format project=search-agent` |
| Check a lesson | `uv run course.py format-check search-agent` | `make format-check project=search-agent` |
| Format everything | `uv run course.py format --all` | `make format-all` |
| Check everything | `uv run course.py format-check --all` | `make format-check-all` |

Running a lesson starts `uv run python main.py --course-env` inside its own
folder. Formatting uses the tools in `shared/.venv`. The `--all` option
includes every lesson, the shared code and the root runner.

## Following the course

When a lesson switches to a project branch, open the matching folder here. Run the lesson's `uv` commands from that folder so each project keeps its own dependencies and virtual environment.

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

Keep `OPENAI_API_KEY`, `GOOGLE_API_KEY`, and `LANGSMITH_API_KEY` in the private settings file. Set `LANGSMITH_TRACING=true` there to enable tracing.

Search Agent sends traces to **langchain-course-search-agent → Tracing → Local**. LangSmith kept the original ID `langchain-course-hello-world` when the agent was renamed. The shared helper uses that ID for Search Agent to preserve trace history. For each new lesson, register an agent in LangSmith with the ID `langchain-course-<folder-name>`. Call `configure_tracing(project_dir=project_dir)` from `course_config.env` at startup after loading settings. The helper uses the lesson folder to set `LANGSMITH_AGENT_ID`, selects `local` for `LANGSMITH_AGENT_ENVIRONMENT`, and sets `LANGSMITH_ENDPOINT` to `https://api.smith.langchain.com`. It clears conflicting legacy project settings for the running process.

From `projects/search-agent`, use the command for your terminal. `uv` loads the file before Python starts. Variables already set in the terminal take precedence.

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

1. From `shared/`, run the offline checks with `uv run python -m unittest`.
2. In your own terminal, open the lesson folder and run the lesson with a recognizable, non-sensitive input. For Search Agent, run `uv run python main.py --course-env` from `projects/search-agent/`. At the prompt, enter `Grace Hopper helped develop COBOL.` and wait for the summary.
3. Open the lesson’s agent in [LangSmith](https://smith.langchain.com/). For Search Agent, select **langchain-course-search-agent**. Choose **Tracing** in the sidebar and **Local** in the **Environment** dropdown.
4. Open the newest trace row (`RunnableSequence` for Search Agent). Match the input and output to your terminal run to confirm that LangSmith received it. If the row is missing, refresh the table and check the terminal for a tracing warning.
