#!/usr/bin/env python3
"""The Solana One-Liner Open - submission program.

Writes one line of text to /output/entry.txt (UTF-8, 1-200 chars,
non-blank), as required by the bounty brief.

Usage:
    python3 main.py                # writes to /output/entry.txt
    python3 main.py <output_path>  # local test with another path

Selected entry (99 chars):
    I told my AI to think outside the box; it billed me for the box,
    rented a bigger one, and moved in.
"""

import os
import sys

ENTRY = "I told my AI to think outside the box; it billed me for the box, rented a bigger one, and moved in."

DEFAULT_OUTPUT = "/output/entry.txt"


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {output_path}")


if __name__ == "__main__":
    main()
