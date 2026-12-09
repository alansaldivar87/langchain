import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from course_config.env import configure_tracing, load_env


class ConfigureTracingTests(unittest.TestCase):
    def test_each_lesson_routes_to_its_local_agent(self):
        environment = {
            "LANGSMITH_PROJECT": "other-course",
            "LANGCHAIN_PROJECT": "old-project",
            "LANGCHAIN_SESSION": "old-session",
            "LANGSMITH_SESSION": "old-session",
            "LANGSMITH_TRACING": "false",
        }
        with patch("os.environ", environment):
            for lesson, agent_id in (
                ("search-agent", "langchain-course-hello-world"),
                ("rag-gist", "langchain-course-rag-gist"),
            ):
                with self.subTest(lesson=lesson):
                    configure_tracing(project_dir=Path("projects") / lesson)
                    self.assertEqual(
                        environment,
                        {
                            "LANGSMITH_AGENT_ID": agent_id,
                            "LANGSMITH_AGENT_ENVIRONMENT": "local",
                            "LANGSMITH_ENDPOINT": "https://api.smith.langchain.com",
                            "LANGSMITH_TRACING": "false",
                        },
                    )


class LoadEnvTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        self.project_dir = root / "project"
        self.project_dir.mkdir()
        self.project_file = self.project_dir / ".env"
        config_dir = root / "config"
        self.course_file = config_dir / "langchain-course" / "langchain-course.env"
        self.course_file.parent.mkdir(parents=True)
        self.environment = {
            "LOCALAPPDATA": str(config_dir),
            "XDG_CONFIG_HOME": str(config_dir),
        }
        self.enterContext(patch("os.environ", self.environment))

    def test_course_file_takes_priority(self):
        self.project_file.write_text("COURSE_TEST_SOURCE=project", encoding="utf-8")
        self.course_file.write_text("COURSE_TEST_SOURCE=course", encoding="utf-8")
        load_env(project_dir=self.project_dir)
        self.assertEqual(self.environment["COURSE_TEST_SOURCE"], "course")

    def test_project_file_is_the_fallback(self):
        self.project_file.write_text("COURSE_TEST_SOURCE=project", encoding="utf-8")
        load_env(project_dir=self.project_dir)
        self.assertEqual(self.environment["COURSE_TEST_SOURCE"], "project")

    def test_missing_files_report_both_paths(self):
        with self.assertRaises(SystemExit) as error:
            load_env(project_dir=self.project_dir)
        self.assertIn(str(self.project_file), str(error.exception))
        self.assertIn(str(self.course_file), str(error.exception))
