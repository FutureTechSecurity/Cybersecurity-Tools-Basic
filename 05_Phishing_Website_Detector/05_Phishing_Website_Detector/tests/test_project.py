"""Run with python -m unittest discover -s tests -v."""

import json
from pathlib import Path
import tempfile
import unittest

from main import run, SAMPLE, TITLE, DESCRIPTION
from src import project as p
from src.report import render


class ProjectTests(unittest.TestCase):
    def test_project_behavior(self):
        result = run(SAMPLE)
        self.assertEqual(result["review"], 3)
        self.assertFalse(p.inspect_url("https://example.test")["review"])
        self.assertEqual(p.inspect_url("https://a.test@b.test")["host"], "b.test")

    def test_demo_is_serializable(self):
        result = run(SAMPLE)
        self.assertTrue(result)
        self.assertEqual(json.loads(json.dumps(result, allow_nan=False)), result)

    def test_report_escapes_external_text(self):
        html = render(TITLE, DESCRIPTION, "input.txt", {"rows": [{"value": "<demo>"}]})
        self.assertIn("&lt;demo&gt;", html)
        self.assertNotIn("<demo>", html)

    def test_missing_input(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                run(Path(folder) / "missing.json")


if __name__ == "__main__":
    unittest.main()
