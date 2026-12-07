# Course workflow

- Follow the learner’s current lesson. When the instructor switches projects, work in the matching folder under `projects/`.
- Explain new Python concepts briefly when they first appear. Use a familiar JavaScript example when it helps.
- Run `uv` commands from the active project’s folder so each build has its own dependencies, lockfile, and virtual environment.

## Secrets

- Never read or print secrets, including API keys, tokens, and passwords. Do not open credential files or dump environment variables. Refer to secrets by variable name only. If a lesson needs a live key, have the learner run that step in their own terminal.
