import os
import subprocess
import sys
import tempfile
import unittest

from main import LINE, check

HERE = os.path.dirname(os.path.abspath(__file__))


def run_to(path):
    env = dict(os.environ, ENTRY_OUTPUT=path)
    subprocess.run([sys.executable, "main.py"], cwd=HERE, env=env, check=True,
                   stdout=subprocess.DEVNULL)
    with open(path, "rb") as fh:
        return fh.read()


class EntryTest(unittest.TestCase):
    def test_exact_text(self):
        self.assertEqual(
            LINE,
            "Sorry, Mum rang at 8:58 to make sure I didn't miss the 9 AM call. "
            "She hung up at 9:41.",
        )

    def test_gate(self):
        check(LINE)
        self.assertTrue(1 <= len(LINE) <= 120)
        self.assertNotIn("\n", LINE)

    def test_anchors_9am_call(self):
        self.assertIn("9 AM call", LINE)

    def test_check_rejects_bad_lines(self):
        for bad in ("", "x" * 121, "a\nb", " padded"):
            with self.assertRaises(ValueError):
                check(bad)

    def test_file_exact_and_deterministic(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "out", "entry.txt")
            first = run_to(p)
            second = run_to(p)
        self.assertEqual(first, LINE.encode("utf-8"))
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
