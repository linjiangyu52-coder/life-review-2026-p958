#!/usr/bin/env python3
"""Entry for: Funniest One-Line Review of Your Own Life in 2026.

The deliverable is a single funny sentence that reads like a
critic reviewing the writer's own year: a January resolution
sets the expectation, and the June bakery breaks it. The
program validates the line against the competition gate
(UTF-8 text, 1 to 200 characters, one line) and writes it to
/output/entry.txt, falling back to ./entry.txt for local runs
where /output does not exist.
"""

import os
import sys

TITLE = "Autopay Athlete"

# The review itself. Setup: a man joins a gym in January to
# build discipline. Turn: five months later the only place
# that knows him is the bakery next door, while the gym's
# entire relationship with him is a monthly autopay charge.
LINE = (
    "★★☆☆☆ He joins a gym in January to build discipline; by June "
    "the bakery next door knows his order by heart, and the gym "
    "knows only his autopay."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies the gate rules."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if "2026" in line:
        raise ValueError("the year belongs in the title, not the review")
    if not line.startswith("★"):
        raise ValueError("a critic's review should open with its stars")
    for month in ("January", "June"):
        if month not in line:
            raise ValueError(f"the arc needs its {month} beat")
    line.encode("utf-8")  # must be encodable as UTF-8


def self_test() -> None:
    """Check the shipped line and a few lines that must fail."""
    validate(LINE)
    assert 100 <= len(LINE) <= MAX_CHARS, len(LINE)
    for bad in ("", "two\nlines", "x" * (MAX_CHARS + 1)):
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError(f"validate accepted a bad line: {bad!r}")


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    self_test()
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"{TITLE}: wrote {len(LINE)} characters to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
