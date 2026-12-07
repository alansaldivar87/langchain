# LangChain course projects

My projects from Eden Marco's [LangChain course on Udemy](https://www.udemy.com/course/langchain/). Each build has its own folder under `projects/`.

| Project | What I'll practice |
| --- | --- |
| [Hello World](projects/hello-world/) | Use a prompt template and a chat model to build a simple chain. |

## Following the course

When a lesson switches to a project branch, open the matching folder here. Run the lesson's `uv` commands from that folder so each project keeps its own dependencies and virtual environment.

Next up after Hello World are Search Agent, Agents Under the Hood, and RAG Gist. The [instructor's project index](https://github.com/emarco177/langchain-course) links to the reference implementations.

## OpenAI API key setup

Use one personal, course-only key across the projects and save it in your password manager. Each app reads the same environment variable, `OPENAI_API_KEY`. You can keep a separate Python virtual environment for each project without copying the key into project folders.

When a lesson first needs OpenAI, open a separate PowerShell 7.1 or later terminal. Run this command, then paste the key at the masked prompt:

```powershell
$env:OPENAI_API_KEY = Read-Host "Paste your course API key" -MaskInput
```

Review the lesson code, then run it yourself from the active project folder in that terminal. Programs launched there inherit the key, so launch Codex separately. Close the terminal after the lesson and repeat the setup for your next session.

Keep the key out of chat, source files, and Git. The repository ignores `.env` files, but tools with filesystem access can still read them. [OpenAI API key safety](https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety)
