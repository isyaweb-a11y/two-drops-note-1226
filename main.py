"""Two Drops Left: a passive-aggressive coffee machine note.

Writes the one-line note to /output/entry.txt for the make.fun
judged-artifact harness (program/v1). Revised wording: the polite
compliment lands first, then the sting — everyone else came for coffee.
"""

import os

NOTE = (
    "To the artist who left two drops in the pot: stunning minimalism. "
    "The rest of us came for coffee, though — a fresh pot next time, please."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(NOTE)


if __name__ == "__main__":
    main()
