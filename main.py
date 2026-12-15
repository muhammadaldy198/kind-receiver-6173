"""make.fun entry: best one-line excuse for missing the 9 AM call.

The line anchors the rubric nouns (9 AM call) in the first clause,
gives two concrete clock times a real call log would show, and puts
the punch in the last three words: the call meant to stop the miss
caused it. One image, no second joke, no alarm or traffic stock.
"""
import os
from pathlib import Path

LINE = "Sorry, Mum rang at 8:58 to make sure I didn't miss the 9 AM call. She hung up at 9:41."


def check(line: str) -> None:
    """Enforce the sealed gate: UTF-8, 1-120 chars, one trimmed line."""
    line.encode("utf-8").decode("utf-8")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(line)}")
    if "\n" in line or "\r" in line or line != line.strip() or not line.strip():
        raise ValueError("entry must be a single trimmed line, not only white space")


def write_entry(path=None) -> Path:
    check(LINE)
    target = Path(path or os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(LINE.encode("utf-8"))  # exact text, no trailing newline
    return target


if __name__ == "__main__":
    write_entry()
    print(LINE)
