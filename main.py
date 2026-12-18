"""One excuse, delivered exactly as an employee might say it.

Everyone has bargained with a reminder: five more minutes, then I will
move. The joke takes that tiny, familiar negotiation and lets it escalate
into accidental time travel, so the apology confesses the real cause
while still landing as a punchline. It stays short enough to say out
loud in a doorway, which is where excuses like this actually happen.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I saw the reminder, said 'five more minutes,' and "
    "accidentally time-traveled past the meeting."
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
