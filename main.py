"""Drama Queen Houseplant — make.fun entry.

A neglected houseplant speaks for itself, one line only, and files
its complaint like a witness giving evidence: how many days without
water, how many leaves already lost, who saw it happen, and what it
is doing about it now.

The program puts that single line into /output/entry.txt. The line
is 102 characters long, inside the gate of 1 to 140 characters, and
is written with no trailing newline, so the file holds exactly the
line the judge reads — the punch lands on the final word.
"""

from pathlib import Path

ENTRY = "Day 11 without water: I've lost three leaves, the cactus is my only witness, and I'm pressing charges."

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
