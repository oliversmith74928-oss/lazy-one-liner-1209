#!/usr/bin/env python3
"""Write one funny lazy one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only.
"""

import os

ENTRY = "I put 'get motivated' on my to-do list in 2022 — it's still there, and honestly, we've both made peace with it."


def main() -> None:
    # Gate: the entry must be a single line of 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
