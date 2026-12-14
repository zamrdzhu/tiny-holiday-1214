# SPDX-License-Identifier: MIT
"""Name a Tiny Holiday for Today — make.fun entry.

Writes one invented holiday (name + one-line celebration, <=140 chars)
to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Pocket Lint Parade Day: empty one pocket, crown its fluffiest "
    "treasure, and march it proudly across your desk. Tiny flags optional."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
