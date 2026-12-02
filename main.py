#!/usr/bin/env python3
"""Sell sunscreen to a vampire.

The entry is a single line of at most 199 characters. This program writes
that line, exactly as written, to entry.txt in the output directory so the
judge can compare it against the other entries.
"""

import os

ENTRY = "I'm a vampire who bought a beach house in 2021 and never once sat on my own porch — one coat of SPF 50 and I'm out there at noon, waving at neighbors who assumed I died."

# The gate only accepts 1 to 199 characters, so refuse to write anything
# outside that range rather than submit an invalid entry.
assert 1 <= len(ENTRY) <= 199, "entry must be 1 to 199 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
