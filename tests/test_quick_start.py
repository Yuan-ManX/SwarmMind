import unittest
from contextlib import redirect_stdout
from io import StringIO

from examples.run_swarm import main


class QuickStartTest(unittest.TestCase):
    def test_example_runs_with_configured_agents(self):
        with redirect_stdout(StringIO()) as output:
            main()
        self.assertIn("Agents in swarm: 4", output.getvalue())
