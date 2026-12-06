"""Test for the scripted demo runner: it replays the bundled
conversation and prints the full scored exchange (Claim 1 proof)."""

import os
import subprocess
import sys
import unittest

from zara_support.affirmations import AFFIRMATIONS


class TestDemoRunner(unittest.TestCase):
    def test_demo_runs_and_prints_the_full_exchange(self):
        repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        result = subprocess.run(
            [sys.executable, os.path.join(repo_dir, "demo", "run_demo.py")],
            capture_output=True, text=True, cwd=repo_dir, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        output = result.stdout
        self.assertIn("Hello, this is Zara", output)
        self.assertIn("988", output)
        self.assertIn("Self-reported feeling before: 3 out of 10", output)
        self.assertIn("Self-reported feeling after: 6 out of 10", output)
        self.assertIn(AFFIRMATIONS[-1], output)
        self.assertIn(AFFIRMATIONS[0], output)
        self.assertIn(AFFIRMATIONS[0.75], output)
        self.assertIn("Okay, goodbye. Thank you for talking to me.", output)
        self.assertIn("one scripted run, not a measured result", output)

    def test_demo_does_not_write_files(self):
        repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        demo_dir = os.path.join(repo_dir, "demo")
        before = set(os.listdir(demo_dir))
        result = subprocess.run(
            [sys.executable, os.path.join(demo_dir, "run_demo.py")],
            capture_output=True, text=True, cwd=repo_dir, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(set(os.listdir(demo_dir)), before)


if __name__ == "__main__":
    unittest.main()
