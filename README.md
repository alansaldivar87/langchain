# LangChain course projects

My projects from Eden Marco's [LangChain course on Udemy](https://www.udemy.com/course/langchain/). Each build has its own folder under `projects/`.

| Project | What I'll practice |
| --- | --- |
| [Hello World](projects/hello-world/) | Use a prompt template and a chat model to build a simple chain. |

## Following the course

When a lesson switches to a project branch, open the matching folder here. Run the lesson's `uv` commands from that folder so each project keeps its own dependencies and virtual environment.

Next up after Hello World are Search Agent, Agents Under the Hood, and RAG Gist. The [instructor's project index](https://github.com/emarco177/langchain-course) links to the reference implementations.

## OpenAI API key setup

The course projects can share one personal, course-only API key. On Windows, keep the local settings file at `%LOCALAPPDATA%\langchain-course\openai.env`, outside the repository.

Keep the existing `OPENAI_API_KEY` entry. To add another variable, add a line with its name and value, for example `COURSE_TOPIC=hello-world`. Real keys belong only in the local file. Tools with access to that file can read its contents.

When a lesson needs the settings, review the code and run it yourself from the project folder in Git Bash:

```bash
env -u OPENAI_API_KEY uv run --env-file "$(cygpath -m "$LOCALAPPDATA")/langchain-course/openai.env" python main.py
```

This uses the file's copy of `OPENAI_API_KEY` even if the shell already has an empty value. Python can read the loaded variables with its standard library, for example `os.getenv("COURSE_TOPIC")` after `import os`.
