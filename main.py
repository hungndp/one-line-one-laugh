#!/usr/bin/env python3
"""One Line, One Laugh — entry for make.fun.

Writes a single funny line to /output/entry.txt (or $ENTRY_OUTPUT).
The line is one deadpan joke: a dog that takes "fetch" too literally.
"""

import os

# The joke, split so the landing word stays last.
SETUP = (
    "I taught my dog to fetch my slippers. Now he brings me the "
    "neighbor's slippers, the mailman's slippers, and once, "
)
PUNCH = "a lawyer."


def build_line() -> str:
    """Assemble the single entry line from its two parts."""
    return SETUP + PUNCH


def write_entry(path: str) -> str:
    """Write the line to ``path`` with no trailing newline and return it."""
    line = build_line()
    # The gate counts every character: the entry must be 1-140 chars.
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry line is {len(line)} chars, must be 1-140")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return line


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    line = write_entry(output)
    print(line)


if __name__ == "__main__":
    main()
