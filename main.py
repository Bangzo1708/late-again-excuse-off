"""Late Again: The One-Line Excuse-Off entry.

Writes a single believable excuse for being late to /output/entry.txt.
The joke is built on two receipt numbers that do not add up: the floor
the man asked for, and the floor where he decided he was done.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 140

EXCUSE = (
    "Sorry I'm late — my elevator stopped on all 9 floors for a man "
    "who pressed 9, got out on 2, and said, \"this works too\"."
)


def validate(sentence: str) -> str:
    """Return the sentence unchanged, or raise if it breaks the gate."""
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("excuse must fit on one line")
    if not MIN_LENGTH <= len(sentence) <= MAX_LENGTH:
        raise ValueError(
            f"excuse must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(sentence)}"
        )
    if not sentence.endswith("."):
        raise ValueError("excuse must be one complete sentence")
    return sentence


def render() -> str:
    """Build the exact text that goes into the entry file."""
    return validate(EXCUSE)


def main() -> None:
    text = render()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
