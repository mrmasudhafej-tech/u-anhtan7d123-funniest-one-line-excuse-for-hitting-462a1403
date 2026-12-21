import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class TestEntry(unittest.TestCase):
    def test_length_gate(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 200)
        self.assertGreaterEqual(len(main.LINE), 120)
        self.assertLessEqual(len(main.LINE), 180)

    def test_single_line_single_sentence(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertTrue(main.LINE.endswith("."))
        self.assertEqual(main.LINE.count("."), 1)
        self.assertNotIn("!", main.LINE)
        self.assertNotIn("?", main.LINE)

    def test_content(self):
        lowered = main.LINE.lower()
        self.assertIn("five more minutes", lowered)
        self.assertIn("alarm", lowered)
        self.assertNotIn("http", lowered)
        self.assertNotIn("www.", lowered)

    def test_deterministic_temp_writes(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "a" / "entry.txt"
            second = Path(tmp) / "b" / "entry.txt"
            main.write_entry(first)
            main.write_entry(second)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertEqual(
                first.read_text(encoding="utf-8"), main.LINE + "\n"
            )

    def test_entry_output_override(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "custom.txt"
            with mock.patch.dict(
                os.environ, {"ENTRY_OUTPUT": str(target)}, clear=False
            ):
                self.assertEqual(main.resolve_output_path(), target)

    def test_makefun_output_dir_override(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {"MAKEFUN_OUTPUT_DIR": tmp}
            with mock.patch.dict(os.environ, env, clear=False):
                os.environ.pop("ENTRY_OUTPUT", None)
                self.assertEqual(
                    main.resolve_output_path(), Path(tmp) / "entry.txt"
                )


if __name__ == "__main__":
    unittest.main()
