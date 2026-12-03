#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting
to /output/entry.txt (1-199 characters, one sentence).
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my satnav rerouted me through a wedding, "
    "a flash mob, and one very confident goose who refused to negotiate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the file holds exactly the one sentence.
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
