#!/usr/bin/env python3
"""Write one line - who earns more by 2027, AI agents or humans - to
/output/entry.txt.

The line is "8,760 Hours": by 2027 AI agents earn more than humans -
one agent bills 8,760 hours a year, it never sleeps, never strikes,
never asks for a raise, while humans cap out at 2,080. 165 characters,
inside the competition gate of 1-280 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """By 2027, AI agents earn more than humans: one agent bills 8,760 hours a year — it never sleeps, never strikes, never asks for a raise, while humans cap out at 2,080."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
