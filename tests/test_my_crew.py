"""Offline tests: they never call an LLM or the network.

Run from the project root with:
    uv run python -m unittest discover -s tests -v
"""

import os
import unittest

# Default model so the crew can be constructed without a local .env file.
os.environ.setdefault("MODEL", "gemini/gemini-3.5-flash-lite")

from my_crew.crew import MyCrew  # noqa: E402
from my_crew.tools.custom_tool import check_ticket_status  # noqa: E402


class CheckTicketStatusTests(unittest.TestCase):
    def test_known_ticket_returns_status(self):
        result = check_ticket_status.func("INC-1042")
        self.assertIn("Pending Approval", result)

    def test_lookup_is_case_insensitive(self):
        result = check_ticket_status.func("inc-2088")
        self.assertIn("Resolved", result)

    def test_unknown_ticket_is_reported(self):
        result = check_ticket_status.func("INC-0000")
        self.assertIn("not found", result)


class CrewDefinitionTests(unittest.TestCase):
    def test_crew_builds_from_yaml_config(self):
        crew = MyCrew().crew()
        self.assertEqual(len(crew.agents), 1)
        self.assertEqual(len(crew.tasks), 1)
        self.assertEqual(crew.agents[0].role.strip(), "Helpful Research & Chat Assistant")


if __name__ == "__main__":
    unittest.main()
