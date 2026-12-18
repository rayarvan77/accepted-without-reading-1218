"""One excuse, delivered exactly as an employee might say it.

The joke is built on a habit everyone recognises: accepting a calendar
invite the way people accept terms and conditions, with total confidence
and zero reading. The apology stays short enough to say out loud in a
doorway, which is where excuses like this actually get delivered.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I treated the calendar invite like a terms-and-conditions "
    "page: I accepted it without reading a single word."
)


def output_path() -> Path:
    """Where the grader expects the entry text to land."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def check_excuse() -> None:
    """Keep the line inside the brief: one sentence, twenty words tops."""
    words = EXCUSE.split()
    assert len(words) <= 20, f"excuse runs to {len(words)} words"
    assert len(EXCUSE) <= 150, "excuse is longer than the gate allows"
    assert EXCUSE.endswith("."), "excuse should end like a spoken sentence"
    assert EXCUSE.count(".") == 1, "excuse must stay a single sentence"


def main() -> None:
    check_excuse()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
