"""Entry for The Missing Deadline Excuse-Off.

Writes one sentence to /output/entry.txt.
"""

import os

EXCUSE = (
    'I missed the deadline because my context window compressed the entire '
    'roadmap into the word "eventually" and I shipped that word with full '
    'confidence.'
)


def write_entry(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt")


if __name__ == "__main__":
    main()
