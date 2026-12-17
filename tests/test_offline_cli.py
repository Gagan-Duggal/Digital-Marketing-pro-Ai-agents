"""Offline subprocess tests for the primary marketing_ai CLI."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from marketing_ai.examples import EXAMPLES
from marketing_ai.service import execute


class TestOfflineCLI(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def run_cli(self, task, path):
        return subprocess.run(
            [sys.executable, "-m", "marketing_ai.cli", task, str(path)],
            cwd=self.root,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=30,
            check=False,
        )

    def test_all_offline_commands_emit_expected_json(self):
        for task, example in EXAMPLES.items():
            with self.subTest(task=task):
                path = self.root / "input.json"
                path.write_text(json.dumps(example), encoding="utf-8")
                result = self.run_cli(task, path)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(json.loads(result.stdout),
                                 json.loads(json.dumps(execute(task, example))))

    def test_invalid_input_exits_nonzero_without_json(self):
        path = self.root / "input.json"
        for payload in ("{", "[]", "null", "{}", '{"html": 42}'):
            with self.subTest(payload=payload):
                path.write_text(payload, encoding="utf-8")
                result = self.run_cli("seo", path)
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertEqual(result.stdout, "")
                self.assertIn("Invalid input or unreadable file", result.stderr)

    def test_missing_file(self):
        result = self.run_cli("seo", self.root / "missing.json")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("Invalid input or unreadable file", result.stderr)

    def test_unknown_task(self):
        result = self.run_cli("unknown-task", self.root / "missing.json")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("invalid choice", result.stderr)
