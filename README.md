# LangChain Agent Collection

Independent Python projects that use LangChain to call tools, keep conversation
history, and return structured answers. Each project has its own dependencies,
lockfile, and virtual environment.

## Available projects

| Project | What it does | Key features |
| --- | --- | --- |
| [Search Agent](projects/search-agent/README.md) | Answers questions with live web research and numbered sources. | Tavily search, Pydantic responses, follow-up questions, optional LangSmith tracing |

## Run Search Agent

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and add
`OPENAI_API_KEY` and `TAVILY_API_KEY` to your [private settings](#environment-settings).
Search Agent uses Python 3.12. From the repository root, run

```bash
make run project=search-agent
```

Without GNU Make, run `uv run cli.py run search-agent`.

When you see **What would you like to search for?**, try these messages in order.

| You type | What to look for |
| --- | --- |
| `hi` | A greeting and an invitation to search |
| `What is the latest stable Python release? Include the official release link.` | A Tavily query, a result count, and numbered sources |
| `Summarize that in one sentence.` | A follow-up that uses the previous answer |

Type `exit` or `quit` to end the session. A new session starts with an empty history.

## Architecture

- [cli.py](cli.py) discovers projects by looking for `projects/<name>/pyproject.toml`.
  The [Makefile](Makefile) provides shortcuts for the same commands.
- Each project has a `main.py` entry point. The runner starts
  `uv run python main.py --load-env` in the project's directory. Run
  dependency commands such as `uv add` in that directory too.
- [agent-config](shared/src/agent_config/env.py) provides the shared settings
  loader and tracing configuration. Each project imports it as `agent_config`.
- [shared/format.py](shared/format.py) runs isort and Black using the tools
  installed in `shared/.venv`.

## Commands from the repository root

Replace `search-agent` with a folder name from `make list`.

| Task | GNU Make | uv fallback |
| --- | --- | --- |
| List projects | `make list` | `uv run cli.py list` |
| Run a project | `make run project=search-agent` | `uv run cli.py run search-agent` |
| Format a project | `make format project=search-agent` | `uv run cli.py format search-agent` |
| Check a project | `make format-check project=search-agent` | `uv run cli.py format-check search-agent` |
| Format everything | `make format-all` | `uv run cli.py format --all` |
| Check everything | `make format-check-all` | `uv run cli.py format-check --all` |

## Environment settings

Create a private `.env` outside the repository. Use
[Search Agent's example](projects/search-agent/.env.example) as a template.
Keep real credentials out of Git, terminal output, and trace examples.

| Platform | Shared settings file |
| --- | --- |
| Windows | `%LOCALAPPDATA%\langchain-agents\.env` |
| Linux and macOS | `~/.config/langchain-agents/.env` |

On Linux and macOS, `XDG_CONFIG_HOME` replaces `~/.config` when set.
The root run command loads the shared file. If it is missing, the loader
uses `.env` in the project's own directory. Values in the selected file
override matching terminal variables.

| Variable | Purpose |
| --- | --- |
| `OPENAI_API_KEY` | ChatOpenAI model calls |
| `TAVILY_API_KEY` | Web searches |
| `LANGSMITH_API_KEY` | Optional LangSmith authentication |
| `LANGSMITH_TRACING` | Set to `true` to enable tracing |

### Optional manual environment loading

To load settings with uv before Python starts, run one of these commands
from `projects/search-agent`. With this method, variables already set in
the terminal take precedence.

**Windows (PowerShell)**

Use forward slashes and escape spaces so uv reads the entire path as one filename.

```powershell
$configDir = $env:LOCALAPPDATA.Replace('\', '/').Replace(' ', '\ ')
uv run --env-file "$configDir/langchain-agents/.env" python main.py
```

**Windows (Git Bash)**

```bash
uv run --env-file "$(cygpath -m "$LOCALAPPDATA")/langchain-agents/.env" python main.py
```

**Linux and macOS**

```bash
uv run --env-file "${XDG_CONFIG_HOME:-$HOME/.config}/langchain-agents/.env" python main.py
```

For project-specific settings, copy `.env.example` to `.env.local` in the
project folder, fill in your values privately, and run
`uv run --env-file .env.local python main.py`.

## LangSmith tracing

To enable tracing, add `LANGSMITH_API_KEY` and `LANGSMITH_TRACING=true`
to your private settings. Traces can include prompts, answers, and tool
results. Use non-sensitive examples when testing.

Each project calls `configure_tracing(project_dir=project_dir)` from
`agent_config.env` after loading settings. By default, the project folder
name is the LangSmith agent ID. The helper selects the `local` environment,
uses `https://api.smith.langchain.com`, and clears conflicting legacy
project settings for this process.

If an existing agent's ID differs from its display name, create a private
`tracing.env` alongside the shared `.env`. Use the uppercase project folder
name with hyphens replaced by underscores, followed by `_LANGSMITH_AGENT_ID`.
For Search Agent, replace the placeholder below with the existing ID.

```dotenv
SEARCH_AGENT_LANGSMITH_AGENT_ID=<existing-agent-id>
```

The helper checks the project-specific variable in the process environment
first, then `tracing.env`, then the folder name. Keep this file for IDs only.
The helper sets `LANGSMITH_AGENT_ID` for the current process.

### Verify a live LangSmith trace

1. Enable tracing and run `make run project=search-agent` from the root.
2. Try the [example conversation](#run-search-agent).
3. In [LangSmith](https://smith.langchain.com/), open **search-agent → Tracing → Local**.
4. Compare the greeting with the Python release question. Expand the latter
   and look for a `search` call matching the query shown in the terminal.

## Development and testing

From `shared/`, run the following commands. On first use, uv creates the
virtual environment and installs the locked dependencies.

| Task | Command |
| --- | --- |
| Run configuration tests with dummy settings | `uv run --locked python -m unittest` |
| Enable automatic formatting once per clone | `uv run --locked python -m pre_commit install` |
| Sort imports and format Python | `uv run format.py` |
| Check formatting without editing files | `uv run format.py --check` |
| Format one project | `uv run format.py ../projects/search-agent` |

The default targets are `shared/`, `projects/`, and `cli.py`. The Git hook
runs on staged Python files. If it edits a file, review and stage the changes
before retrying the commit. GitHub Actions checks formatting on pull requests.

For format on save, open the repository root in VS Code and install the
recommended Black Formatter and isort extensions. Both use uv and the shared
environment. Save explicitly to organize imports.

## Acknowledgments

These projects are an extension of build on Eden Marco's [LangChain course](https://www.udemy.com/course/langchain/)
and [reference implementations](https://github.com/emarco177/langchain-course).
