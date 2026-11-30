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


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
