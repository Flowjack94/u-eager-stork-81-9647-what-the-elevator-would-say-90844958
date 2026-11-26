#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun one-line entry.

The elevator speaks for itself: fourteen thousand passengers, three pianos,
one intern who pressed every button, and a ticket number that became its
only friend. The program assembles the line from named fragments, guards it
against the competition gate (1-120 characters, a single line, UTF-8, no
control characters), and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt only.
It never writes into the repository itself.
"""

import os

ENTRY_PARTS = [
    "I carried 14,000 people and 3 pianos;",
    " 'out of order' since March,",
    " and ticket #4821 is my only friend.",
]

MAX_CHARS = 120


def build_line() -> str:
    """Assemble the elevator's one line from its named parts."""
    return "".join(ENTRY_PARTS)


def guard_line(line: str) -> str:
    """Enforce the gate: 1-120 chars, one line, UTF-8, no control chars."""
    if not line:
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} gate")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    # Invisible characters that would silently change the judged bytes.
    for ch in line:
        if ord(ch) in (0x200B, 0xFEFF, 0x00AD, 0x2060):
            raise ValueError(f"invisible character U+{ord(ch):04X} in entry")
    for ch in line:
        if ord(ch) < 0x20 and ch != "\t":
            raise ValueError(f"control character U+{ord(ch):04X} in entry")
    line.encode("utf-8")
    return line


def publish(line: str) -> str:
    """Write the guarded line to $MAKEFUN_OUTPUT_DIR/entry.txt only."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    with open(path, "rb") as fh:
        back = fh.read().decode("utf-8")
    if back != line:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    return path


def main() -> None:
    line = guard_line(build_line())
    path = publish(line)
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
