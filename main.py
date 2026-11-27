#!/usr/bin/env python3
"""Produce the competition entry: one short thank-you note.

The note is written to /output/entry.txt as UTF-8 text. The program
uses only the Python standard library and touches nothing on the
network.
"""

from __future__ import annotations

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

# A quiet thank-you, written for a reader who has spent the day
# working through words and still gave these a careful reading.
NOTE = "Thank you for staying with this one until the end. You have read so many words today that they must blur by now, and still you gave these a full, unhurried reading. That is a rare thing: attention, given freely, to something small. I hope the rest of your evening is quiet, and that some of the calm you gave these words stays with you when you put them down."


def validate_note(text: str) -> None:
    """Check the note fits the competition's limits, else fail loudly."""
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            f"entry text must be 1-1000 characters, got {len(text)}"
        )


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the note to *path*, creating its folder first."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(NOTE)


def main() -> int:
    try:
        validate_note(NOTE)
    except ValueError as error:
        print(f"invalid entry text: {error}", file=sys.stderr)
        return 1
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
