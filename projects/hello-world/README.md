# Hello World

The first course project will use a prompt template and a chat model to generate a short summary. The lesson follows the input from the template through the model to the final text.

Start in this folder for the **Your First LangChain App** section. The [instructor's Hello World branch](https://github.com/emarco177/langchain-course/tree/project/hello-world) is the reference for this build.

Run `uv run python main.py --course-env` from this folder and enter the text you want to summarize. The [shared loader](../../shared/src/course_config/env.py) looks for the external `langchain-course.env` first, then falls back to this project's `.env`. You can also supply settings with the [`uv run --env-file` command for your terminal](../../README.md#course-environment-settings).
