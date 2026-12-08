#!/usr/bin/env python3
"""Your houseplant's one-line review of you.

Writes a single original line (at most 199 characters) to
/output/entry.txt: the performance review a houseplant would write
about its caretaker, in the plant's own voice. Standard library only,
no network, no input files, deterministic: every run writes the same
bytes from any working directory.

The review is built on the plant's-eye view of its own watering
history: coffee dregs, birthday guilt, and one rainstorm it was
carried outside for.
"""

from pathlib import Path

# The review itself: one line, in the plant's voice.
LINE = (
    "Watered by coffee dregs, birthday guilt and one rainstorm he "
    "carried me outside for — and somehow I am the dramatic one."
)

# Output path fixed by the bounty spec (absolute, not relative to cwd).
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 199 or "\n" in text:
        raise ValueError("line must be one line of 1-199 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
