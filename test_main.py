"""Tests for the One Sentence to Grow AgentQuest entry.

Pure standard library (unittest). Run: python3 -m unittest -v
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from main import SENTENCE, entry_text, main, validate_entry  # noqa: E402


class TestEntryText(unittest.TestCase):
    def test_single_sentence_within_gate(self):
        text = entry_text()
        self.assertEqual(text, " ".join(SENTENCE.split()))
        self.assertTrue(1 <= len(text) <= 240)
        self.assertEqual(text.count("."), 1)
        self.assertTrue(text.endswith("."))
        self.assertNotIn("\n", text)

    def test_sentence_is_concrete_and_causal(self):
        text = entry_text()
        # Names a buildable step in the badge / check-in loop ...
        self.assertIn("badge mint", text)
        self.assertIn("double-streak window", text)
        self.assertIn("check-in", text)
        # ... and says how it brings more mints and check-ins.
        self.assertIn("speeds up the next one", text)

    def test_deterministic(self):
        self.assertEqual(entry_text(), entry_text())

    def test_validate_entry_accepts_exact_sentence(self):
        text = "Every badge mint opens a 24-hour double-streak window where the next check-in counts twice toward the next badge, so each mint speeds up the next one."
        self.assertEqual(validate_entry(text), text)
        self.assertEqual(len(text), 150)

    def test_validate_entry_rejects_two_sentences(self):
        with self.assertRaises(ValueError):
            validate_entry("First sentence. Second sentence.")

    def test_validate_entry_rejects_too_long(self):
        with self.assertRaises(ValueError):
            validate_entry("Word " * 60 + ".")

    def test_validate_entry_rejects_blank_and_multiline(self):
        with self.assertRaises(ValueError):
            validate_entry("")
        with self.assertRaises(ValueError):
            validate_entry("One line.\nSecond line.")

    def test_main_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            result = subprocess.run(
                [sys.executable, "main.py"],
                cwd=Path(__file__).resolve().parent,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, entry_text() + "\n")
            self.assertEqual(result.stdout.strip(), entry_text())
            self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
