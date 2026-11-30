# One Word for Monday

Entry for the make.fun bounty
[u-jackxyz72-one-word-for-monday-b652034d](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d)
("One Word for Monday").

The program writes a single word to `/output/entry.txt`: **Sunstart**.

Sunstart is offered as a replacement name for Monday. It is shaped like a day
name (the Sun- prefix of Sunday, the start of the working week), it is brisk
rather than gloomy — sunrise energy for the first day of the working week —
and it slides into ordinary sentences wherever "Monday" would go: "See you on
Sunstart", "Sunstart morning".

## Run

```sh
python3 main.py
```

Writes `entry.txt` containing `Sunstart` plus a trailing newline (9 bytes) to
the directory named by `MAKEFUN_OUTPUT_DIR`, or `/output` by default.
Deterministic: repeated runs write byte-identical output.
