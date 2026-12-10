import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from agent_config.env import configure_tracing, load_env


class ConfigureTracingTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        self.routing_file = root / "langchain-agents" / "tracing.env"
        self.routing_file.parent.mkdir()
        self.environment = {"LOCALAPPDATA": str(root), "XDG_CONFIG_HOME": str(root)}
        self.enterContext(patch("os.environ", self.environment))

    def test_each_project_routes_to_its_local_agent(self):
        environment = {
            **self.environment,
            "LANGSMITH_PROJECT": "other-project",
            "LANGCHAIN_PROJECT": "old-project",
            "LANGCHAIN_SESSION": "old-session",
            "LANGSMITH_SESSION": "old-session",
            "LANGSMITH_TRACING": "false",
        }
        with patch("os.environ", environment):
            for project in ("search-agent", "rag-gist"):
                with self.subTest(project=project):
                    configure_tracing(project_dir=Path("projects") / project)
                    self.assertEqual(
                        environment,
                        {
                            **self.environment,
                            "LANGSMITH_AGENT_ID": project,
                            "LANGSMITH_AGENT_ENVIRONMENT": "local",
                            "LANGSMITH_ENDPOINT": "https://api.smith.langchain.com",
                            "LANGSMITH_TRACING": "false",
                        },
                    )

    def test_private_routing_only_applies_to_the_matching_project(self):
        self.routing_file.write_text(
            "SEARCH_AGENT_LANGSMITH_AGENT_ID=existing-agent\nUNRELATED=value",
            encoding="utf-8",
        )
        configure_tracing(project_dir=Path("search-agent"))
        self.assertEqual(self.environment["LANGSMITH_AGENT_ID"], "existing-agent")
        self.assertNotIn("UNRELATED", self.environment)
        configure_tracing(project_dir=Path("rag-gist"))
        self.assertEqual(self.environment["LANGSMITH_AGENT_ID"], "rag-gist")

    def test_project_variable_overrides_private_routing(self):
        self.routing_file.write_text(
            "SEARCH_AGENT_LANGSMITH_AGENT_ID=existing-agent", encoding="utf-8"
        )
        self.environment["SEARCH_AGENT_LANGSMITH_AGENT_ID"] = "custom-agent"
        configure_tracing(project_dir=Path("search-agent"))
        self.assertEqual(self.environment["LANGSMITH_AGENT_ID"], "custom-agent")


class LoadEnvTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        self.project_dir = root / "project"
        self.project_dir.mkdir()
        self.project_file = self.project_dir / ".env"
        config_dir = root / "config"
        self.settings_file = config_dir / "langchain-agents" / ".env"
        self.settings_file.parent.mkdir(parents=True)
        self.environment = {
            "LOCALAPPDATA": str(config_dir),
            "XDG_CONFIG_HOME": str(config_dir),
        }
        self.enterContext(patch("os.environ", self.environment))

    def test_shared_file_takes_priority(self):
        self.project_file.write_text("TEST_SOURCE=project", encoding="utf-8")
        self.settings_file.write_text("TEST_SOURCE=shared", encoding="utf-8")
        load_env(project_dir=self.project_dir)
        self.assertEqual(self.environment["TEST_SOURCE"], "shared")

    def test_project_file_is_the_fallback(self):
        self.project_file.write_text("TEST_SOURCE=project", encoding="utf-8")
        load_env(project_dir=self.project_dir)
        self.assertEqual(self.environment["TEST_SOURCE"], "project")

    def test_missing_files_report_both_paths(self):
        with self.assertRaises(SystemExit) as error:
            load_env(project_dir=self.project_dir)
        self.assertIn(str(self.project_file), str(error.exception))
        self.assertIn(str(self.settings_file), str(error.exception))
