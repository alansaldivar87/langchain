# LangChain course projects

My projects from Eden Marco's [LangChain course on Udemy](https://www.udemy.com/course/langchain/). Each build has its own folder under `projects/`.

| Project | What I'll practice |
| --- | --- |
| [Hello World](projects/hello-world/) | Use a prompt template and a chat model to build a simple chain. |

## Following the course

When a lesson switches to a project branch, open the matching folder here. Run the lesson's `uv` commands from that folder so each project keeps its own dependencies and virtual environment.

Next up after Hello World are Search Agent, Agents Under the Hood, and RAG Gist. The [instructor's project index](https://github.com/emarco177/langchain-course) links to the reference implementations.

## Course environment settings

Keep the settings for your course services outside the repository. Create the folder and file on each machine where you run the lessons.

| Platform | Course settings file |
| --- | --- |
| Windows | `%LOCALAPPDATA%\langchain-course\langchain-course.env` |
| Linux and macOS | `~/.config/langchain-course/langchain-course.env` |

On Linux and macOS, setting `XDG_CONFIG_HOME` replaces the `~/.config` part of the path.

Keep the existing `OPENAI_API_KEY` entry. To add another variable, add a line with its name and value, for example `COURSE_TOPIC=hello-world`. Real keys belong only in the local file. Tools with access to that file can read its contents.

When Hello World needs those settings, review the code and run this command yourself from its project folder in your terminal.

```bash
uv run python main.py --course-env
```

With `--course-env`, values in the file take precedence for that Python process. Lesson code can access a setting by name, for example `os.getenv("COURSE_TOPIC")`. Omit the flag to run the starter without loading the file.
