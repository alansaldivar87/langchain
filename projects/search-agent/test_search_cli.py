import unittest
from io import StringIO
from unittest.mock import patch

import main
import search_cli
from langchain.agents.structured_output import StructuredOutputValidationError
from langchain.messages import AIMessage, ToolMessage
from rich.console import Console
from schemas import AgentResponse, Source


class SearchCliTests(unittest.TestCase):
    def setUp(self):
        self.output = StringIO()
        self.console = Console(file=self.output, width=100, color_system=None)
        self.enterContext(patch.object(search_cli, "console", self.console))
        self.enterContext(patch.object(main, "console", self.console))
        self.first = Source(url="https://example.org/a", description="First")
        self.second = Source(url="https://example.org/b", description="Second")
        self.known = {self.first.url: "Page A", self.second.url: "Page B"}

    def test_only_cited_urls_are_numbered_in_order_of_use(self):
        unused = Source(url="https://example.org/c", description="Unused")
        self.known[unused.url] = "Page C"
        response = AgentResponse(
            answer="Read [[2]], then [[1]], then [[4]] again.",
            sources=[self.first, self.second, unused, self.second],
        )
        search_cli.print_answer(response, self.known, {})
        text = self.output.getvalue()
        self.assertIn("Read [1], then [2], then [1] again.", text)
        self.assertIn("[1] Second", text)
        self.assertIn("[2] First", text)
        self.assertEqual(text.count(self.second.url), 1)
        self.assertNotIn(unused.url, text)

    def test_code_and_unmatched_markers_remain_literal(self):
        response = AgentResponse(
            answer=(
                "Inline `[[1]]` and literal [[42]].\n\n"
                "```python\nmatrix = [[1]]\n```\n\n"
                "See **the result [[2]]**."
            ),
            sources=[self.first, self.second],
        )
        search_cli.print_answer(response, self.known, {})
        text = self.output.getvalue()
        self.assertIn("Inline [[1]] and literal [[42]].", text)
        self.assertIn("matrix = [[1]]", text)
        self.assertIn("the result [1]", text)
        self.assertNotIn(self.first.url, text)

    def test_unverified_citation_falls_back_to_current_results_only(self):
        unknown = Source(url="https://unknown.example", description="Unverified")
        response = AgentResponse(answer="See [[1]].", sources=[unknown, self.first])
        search_cli.print_answer(response, self.known, {self.second.url: "Page B"})
        text = self.output.getvalue()
        self.assertIn("Search results", text)
        self.assertIn(self.second.url, text)
        self.assertNotIn(self.first.url, text)
        self.assertNotIn(unknown.url, text)

    def test_failed_turn_does_not_pollute_history_or_sources(self):
        def stream(inputs, *, stream_mode):
            messages = inputs["messages"]
            query = messages[-1].content
            if query == "retry":
                self.assertEqual(
                    [m.content for m in messages if m.type == "human"],
                    ["first", "retry"],
                )
                yield {
                    "messages": messages,
                    "structured_response": AgentResponse(
                        answer="Earlier [[1]]. Failed [[2]].",
                        sources=[self.first, self.second],
                    ),
                }
                return

            source = self.first if query == "first" else self.second
            result = ToolMessage(
                content=f'[{{"url":"{source.url}"}}]',
                name="search",
                tool_call_id=query,
            )
            yield {"messages": messages + [result]}
            if query == "fail":
                raise StructuredOutputValidationError(
                    "AgentResponse", ValueError("invalid output"), AIMessage(content="")
                )
            yield {
                "messages": messages + [result, AIMessage(content="Done")],
                "structured_response": AgentResponse(answer="Done"),
            }

        with (
            patch.object(main, "ChatOpenAI"),
            patch.object(main, "create_agent") as create_agent,
            patch.object(
                self.console, "input", side_effect=["first", "fail", "retry", "quit"]
            ),
        ):
            create_agent.return_value.stream.side_effect = stream
            main.run_search_agent()
        text = self.output.getvalue()
        self.assertIn("Please try again", text)
        self.assertNotIn("invalid output", text)
        self.assertIn("Earlier [1]. Failed [[2]].", text)
        self.assertNotIn(self.second.url, text)
