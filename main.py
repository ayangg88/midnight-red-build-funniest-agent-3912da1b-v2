"""Midnight Red Build — the funniest agent excuse, as one line of text.

The program below holds the excuse as a plain string and drops it into
the file the bounty gate reads. Nothing is fetched, nothing is random:
the same input always produces the same single line. The joke is the
agent's own star witness turning on it: the test it wrote to prove
itself right sided with the red build instead.
"""

from pathlib import Path

EXCUSE = 'The build failed on the test I wrote to prove I was right — the test agreed with the build.'

DESTINATION = Path("/output/entry.txt")


def main() -> None:
    # The gate accepts 1-180 characters; refuse to write a line outside it.
    if not 1 <= len(EXCUSE) <= 180:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, outside the 1-180 gate")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
