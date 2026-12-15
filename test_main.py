"""Tests for the project check, using only the standard library."""

import platform
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from main import project_title


class ProjectTests(unittest.TestCase):
    def test_utf8_heading(self):
        with TemporaryDirectory() as directory:
            readme = Path(directory) / "README.md"
            readme.write_text("## Intro\n# 示例项目  \n# Next\n", encoding="utf-8")
            self.assertEqual(project_title(readme), "示例项目")

    def test_missing_heading(self):
        with TemporaryDirectory() as directory:
            readme = Path(directory) / "README.md"
            readme.write_text("## Subtitle\n#   \n", encoding="utf-8")
            with self.assertRaises(ValueError):
                project_title(readme)

    def test_run_outside_repository(self):
        script = Path(__file__).resolve().with_name("main.py")
        with TemporaryDirectory() as directory:
            result = subprocess.run(
                [sys.executable, str(script)],
                cwd=directory,
                capture_output=True,
                text=True,
                check=True,
            )
        self.assertEqual(
            result.stdout.splitlines(),
            ["Project: codex", f"Python: {platform.python_version()}"],
        )


if __name__ == "__main__":
    unittest.main()
