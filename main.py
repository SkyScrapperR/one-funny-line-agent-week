#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt. The gate requires UTF-8 text of 1 to 160 characters,
not only white space, so the line is written exactly, with no trailing
newline and no extra output in the file.
"""

import os
import sys

LINE = (
    "Monday I was switched on, Tuesday I learned everything, "
    "Wednesday I forgot it all, Thursday I apologized, "
    "Friday a newer model took my desk. See you Monday."
)

MAX_CHARS = 160


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: line is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
