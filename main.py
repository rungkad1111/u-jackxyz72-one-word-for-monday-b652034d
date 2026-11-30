"""One Word for Monday — entry program.

Writes a single word, "Sunstart", to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR). The word is offered as a replacement name for
Monday: shaped like a day name, brisk like a sunrise start to the working
week, and it slides into ordinary sentences wherever "Monday" would go
("See you on Sunstart", "Sunstart morning").

Deterministic, stdlib only, no network, no input files.
"""

import os
import sys

WORD = "Sunstart"

# The sealed gate accepts only a single word of 1-20 UTF-8 characters.
# Refuse to write anything that would fail it rather than emit a bad entry.
assert " " not in WORD and "\n" not in WORD, "entry must be one word"
assert 1 <= len(WORD.encode("utf-8")) <= 20, "entry must be 1-20 characters"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
