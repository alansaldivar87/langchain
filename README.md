# LangChain course projects

My projects from Eden Marco's [LangChain course on Udemy](https://www.udemy.com/course/langchain/). Each build has its own folder under `projects/`.

| Project | What I'll practice |
| --- | --- |
| [Hello World](projects/hello-world/) | Use a prompt template and a chat model to build a simple chain. |

## Following the course

When a lesson switches to a project branch, open the matching folder here. Run the lesson's `uv` commands from that folder so each project keeps its own dependencies and virtual environment.

Next up after Hello World are Search Agent, Agents Under the Hood, and RAG Gist. The [instructor's project index](https://github.com/emarco177/langchain-course) links to the reference implementations.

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

Hello World sends traces to **langchain-course-hello-world → Tracing → Local**. For each new lesson, register an agent in LangSmith with the ID `langchain-course-<folder-name>`. Call `configure_tracing(project_dir=project_dir)` from `course_config.env` at startup after loading settings. The helper uses the lesson folder to set `LANGSMITH_AGENT_ID`, selects `local` for `LANGSMITH_AGENT_ENVIRONMENT`, and sets `LANGSMITH_ENDPOINT` to `https://api.smith.langchain.com`. It clears conflicting legacy project settings for the running process.

From `projects/hello-world`, use the command for your terminal. `uv` loads the file before Python starts. Variables already set in the terminal take precedence.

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

For project-specific settings, copy `projects/hello-world/.env.example` to `.env.local` in the same folder and run `uv run --env-file .env.local python main.py`.

## Verify a live LangSmith trace

1. From `shared/`, run the offline checks with `uv run python -m unittest`.
2. In your own terminal, open the lesson folder and run the lesson with a recognizable, non-sensitive input. For Hello World, run `uv run python main.py --course-env` from `projects/hello-world/`. At the prompt, enter `Grace Hopper helped develop COBOL.` and wait for the summary.
3. Open the lesson’s agent in [LangSmith](https://smith.langchain.com/). For Hello World, select **langchain-course-hello-world**. Choose **Tracing** in the sidebar and **Local** in the **Environment** dropdown.
4. Open the newest trace row (`RunnableSequence` for Hello World). Match the input and output to your terminal run to confirm that LangSmith received it. If the row is missing, refresh the table and check the terminal for a tracing warning.
