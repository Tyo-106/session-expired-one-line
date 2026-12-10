"""Verification tests for the make.fun expired-session one-line entry."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main

REPO_ROOT = Path(__file__).resolve().parent


class TestEntry(unittest.TestCase):
    def test_default_output_path_and_precedence(self) -> None:
        self.assertEqual(main.DEFAULT_OUTPUT_PATH, Path("/output/entry.txt"))
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(main.resolve_output_path(None), Path("/output/entry.txt"))
        with mock.patch.dict(os.environ, {"ENTRY_OUTPUT_PATH": "/tmp/from-env.txt"}, clear=True):
            self.assertEqual(main.resolve_output_path(None), Path("/tmp/from-env.txt"))
            self.assertEqual(
                main.resolve_output_path("/tmp/from-cli.txt"),
                Path("/tmp/from-cli.txt"),
            )

    def test_validate_entry_gate_boundaries(self) -> None:
        self.assertEqual(main.validate_entry("x"), "x")
        max_line = "a" * 199
        self.assertEqual(main.validate_entry(max_line), max_line)
        self.assertEqual(main.validate_entry(main.ENTRY), main.ENTRY)

        invalid_cases = [
            "",
            "   \t  ",
            "a" * 200,
            "first line\nsecond line",
            "trailing newline\n",
            "carriage\rreturn",
            "unicode\u2028separator",
        ]
        for bad in invalid_cases:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    main.validate_entry(bad)

    def test_cli_writes_valid_single_line_entry(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT, prefix=".tmp-test-") as tmp:
            out_file = Path(tmp) / "output" / "entry.txt"
            result = subprocess.run(
                [sys.executable, str(REPO_ROOT / "main.py"), "--output", str(out_file)],
                cwd=REPO_ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, msg=result.stderr)
            self.assertTrue(out_file.is_file(), "Expected output file to be created")

            raw_bytes = out_file.read_bytes()
            self.assertFalse(raw_bytes.startswith(b"\xef\xbb\xbf"), "Output must not include UTF-8 BOM")
            text = raw_bytes.decode("utf-8")

            self.assertNotIn("\r", text, "Output must not contain carriage returns")
            self.assertLessEqual(text.count("\n"), 1, "Output must contain at most one newline")
            lines = text.splitlines()
            self.assertEqual(len(lines), 1, f"Expected exactly 1 line, got {len(lines)}")

            line = lines[0]
            self.assertIn(text, (line, f"{line}\n"), "Output must not contain extra blank lines")
            self.assertTrue(line.strip(), "Entry must not be only whitespace")
            self.assertGreaterEqual(len(line), 1, "Entry must be at least 1 character")
            self.assertLessEqual(len(line), 199, f"Entry exceeds 199 characters ({len(line)})")
            self.assertEqual(line, main.ENTRY)

    def test_overwrites_existing_file_and_is_deterministic(self) -> None:
        with tempfile.TemporaryDirectory(dir=REPO_ROOT, prefix=".tmp-test-") as tmp:
            out_file = Path(tmp) / "nested" / "entry.txt"
            out_file.parent.mkdir(parents=True, exist_ok=True)
            out_file.write_text("stale\nmulti-line\ncontent\n", encoding="utf-8")

            env = {**os.environ, "ENTRY_OUTPUT_PATH": str(out_file)}
            first = subprocess.run(
                [sys.executable, str(REPO_ROOT / "main.py")],
                cwd=REPO_ROOT,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(first.returncode, 0, msg=first.stderr)
            first_bytes = out_file.read_bytes()
            self.assertEqual(first_bytes.decode("utf-8"), f"{main.ENTRY}\n")

            second = subprocess.run(
                [sys.executable, str(REPO_ROOT / "main.py")],
                cwd=REPO_ROOT,
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(second.returncode, 0, msg=second.stderr)
            second_bytes = out_file.read_bytes()

            self.assertEqual(first_bytes, second_bytes, "Output must be deterministic")

    def test_readme_omits_entry_line_and_links_bounty(self) -> None:
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(
            "https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e",
            readme,
        )
        self.assertNotIn(main.ENTRY, readme)


if __name__ == "__main__":
    unittest.main()
