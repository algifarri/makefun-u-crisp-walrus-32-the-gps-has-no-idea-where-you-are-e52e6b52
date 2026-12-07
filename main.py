#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — a single original one-line joke.

Writes the joke to /output/entry.txt (UTF-8, one line, well under the
200-character cap). Deterministic, standard library only, no network, no
input files: the line is a constant, so both grader runs produce identical
bytes.
"""

import os

JOKE = (
    "In 200 metres, turn left into the field. "
    "I have decided this is a road now."
)


def main() -> None:
    # The grader mounts /output; create it defensively for local runs too.
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(JOKE)


if __name__ == "__main__":
    main()
