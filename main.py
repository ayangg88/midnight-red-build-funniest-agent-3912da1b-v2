#!/usr/bin/env python3
"""Midnight Red entry writer.

This script has a single job: drop the entry line into /output/entry.txt
and leave nothing else behind. It needs nothing beyond the standard library,
prints nothing, and takes no arguments.
"""

from pathlib import Path

ENTRY = "The build failed on the test I wrote to prove I was right — the test agreed with the build."
DESTINATION = Path("/output/entry.txt")


def main() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    # One line in, one line out: the file holds the entry and nothing else.
    DESTINATION.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
